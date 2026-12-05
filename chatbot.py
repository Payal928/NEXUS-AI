import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()
MODEL = os.getenv('GEMINI_MODEL', 'gemini-3.8-flash')


def prepare_history(history):
    contents = []
    for message in history:
        role = 'model' if message['role'] == 'assistant' else 'user'
        contents.append(types.Content(
            role=role,
            parts=[types.Part.from_text(text=message['content'])]
        ))
    return contents


def generate_response(prompt, history, instructions='You are a helpful AI assistant.',
                      temperature=0.5, top_p=0.9, max_tokens=1024,
                      turns=5, mode='Text'):
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise ValueError('Configure GEMINI_API_KEY first.')

    messages = history[-2 * turns:] + [{'role': 'user', 'content': prompt}]
    contents = prepare_history(messages)
    config = dict(system_instruction=instructions, temperature=temperature,
                  top_p=top_p, max_output_tokens=max_tokens)
    if mode == 'JSON':
        config.update(response_mime_type='application/json', response_schema={
            'type': 'OBJECT', 'properties': {'answer': {'type': 'STRING'}},
            'required': ['answer']
        })

    try:
        with genai.Client(api_key=api_key) as client:
            response = client.models.generate_content(
                model=MODEL, contents=contents,
                config=types.GenerateContentConfig(**config)
            )
    except errors.APIError as exc:
        messages = {400: 'Invalid request or configuration.',
                    401: 'Invalid API credentials.', 403: 'API access denied.',
                    404: 'Model unavailable. Check GEMINI_MODEL.',
                    429: 'Quota or rate limit reached.', 503: 'Model unavailable temporarily.'}
        raise RuntimeError(messages.get(exc.code, 'Gemini API request failed.')) from exc

    metadata = response.usage_metadata
    usage = {
        'input': (metadata.prompt_token_count or 0) if metadata else 0,
        'output': ((metadata.candidates_token_count or 0) +
                   (metadata.thoughts_token_count or 0)) if metadata else 0,
        'total': (metadata.total_token_count or 0) if metadata else 0
    }
    answer = response.text or ''
    if mode == 'JSON' and answer:
        try:
            parsed = json.loads(answer)
            if not isinstance(parsed, dict) or not isinstance(parsed.get('answer'), str):
                answer = ''
            else:
                answer = json.dumps(parsed, indent=2, ensure_ascii=False)
        except ValueError:
            answer = ''
    return answer, usage


if __name__ == '__main__':
    history = []
    while True:
        prompt = input('You: ').strip()
        if prompt.lower() == 'exit':
            break
        if not prompt:
            continue
        try:
            answer, usage = generate_response(prompt, history)
            if not answer:
                print('Empty or invalid response.')
                continue
            history.extend([{'role': 'user', 'content': prompt},
                            {'role': 'assistant', 'content': answer}])
            print('AI:', answer)
            print('Tokens:', usage)
        except (ValueError, RuntimeError) as exc:
            print(exc)
        except Exception:
            print('Connection or unexpected error.')

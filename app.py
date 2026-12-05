# import os
# import json
# import streamlit as st
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types, errors

# load_dotenv()
# st.set_page_config(page_title='Gemini AI Chat', page_icon='💬')
# st.title('Gemini AI Chat')
# st.caption('Conversation history • Custom instructions • Token monitoring')

# api_key = os.getenv('GEMINI_API_KEY')
# model = os.getenv('GEMINI_MODEL', 'gemini-3.8-flash')
# if not api_key:
#     st.error('Configure GEMINI_API_KEY in your environment or Streamlit secrets.')
#     st.stop()

# client = genai.Client(api_key=api_key)
# if 'messages' not in st.session_state:
#     st.session_state.messages = []
#     st.session_state.usage = {'input': 0, 'output': 0, 'total': 0}
#     st.session_state.calls = 0

# with st.sidebar:
#     st.header('Model settings')
#     st.caption(model)
#     instructions = st.text_area('System instructions', 'You are a helpful AI assistant.', max_chars=2000)
#     temperature = st.slider('Temperature', 0.0, 1.0, 0.5)
#     top_p = st.slider('Top-P', 0.1, 1.0, 0.9)
#     max_tokens = st.slider('Max output tokens', 256, 2048, 1024, 256)
#     turns = st.slider('Previous turns to send', 1, 10, 5)
#     mode = st.radio('Response format', ['Text', 'JSON'])
#     st.caption('Usage includes repeated conversation context.')
#     st.metric('Total tokens', st.session_state.usage['total'])
#     st.write(st.session_state.usage)
#     st.caption('Free-tier requests cost $0 when eligible; quota still applies.')
#     if st.button('Clear conversation'):
#         st.session_state.messages = []
#         st.rerun()

# for message in st.session_state.messages:
#     with st.chat_message(message['role']):
#         st.markdown(message['content'])

# prompt = st.chat_input('Ask anything...', max_chars=4000)
# if prompt:
#     if st.session_state.calls >= 20:
#         st.warning('Demo session request limit reached.')
#         st.stop()
#     recent = st.session_state.messages[-2 * turns:]
#     contents = [types.Content(role='model' if m['role'] == 'assistant' else 'user', parts=[types.Part.from_text(text=m['content'])]) for m in recent]
#     contents.append(types.Content(role='user', parts=[types.Part.from_text(text=prompt)]))
#     config = dict(system_instruction=instructions, temperature=temperature, top_p=top_p, max_output_tokens=max_tokens)
#     if mode == 'JSON':
#         config.update(response_mime_type='application/json', response_schema={'type': 'OBJECT', 'properties': {'answer': {'type': 'STRING'}}, 'required': ['answer']})
#     with st.chat_message('user'):
#         st.write(prompt)
#     try:
#         st.session_state.calls += 1
#         with st.spinner('Generating response...'):
#             response = client.models.generate_content(model=model, contents=contents, config=types.GenerateContentConfig(**config))
#         usage = response.usage_metadata
#         if usage:
#             st.session_state.usage['input'] += usage.prompt_token_count or 0
#             st.session_state.usage['output'] += (usage.candidates_token_count or 0) + (usage.thoughts_token_count or 0)
#             st.session_state.usage['total'] += usage.total_token_count or 0
#         answer = response.text
#         if not answer:
#             raise ValueError('Empty response')
#         if mode == 'JSON':
#             parsed = json.loads(answer)
#             if not isinstance(parsed, dict) or not isinstance(parsed.get('answer'), str):
#                 raise ValueError('Invalid JSON schema')
#             answer = '```json\n' + json.dumps(parsed, indent=2, ensure_ascii=False) + '\n```'
#         st.session_state.messages.extend([{'role': 'user', 'content': prompt}, {'role': 'assistant', 'content': answer}])
#         st.rerun()
#     except errors.APIError as exc:
#         messages = {400: 'Invalid request or model configuration.', 401: 'Invalid API credentials.', 403: 'API access denied. Check key and free-tier eligibility.', 404: 'Model unavailable. Check GEMINI_MODEL.', 429: 'Quota or rate limit reached. Try later.', 503: 'Model temporarily unavailable.'}
#         st.error(messages.get(exc.code, 'Gemini API request failed. Try again later.'))
#     except (ValueError, TypeError):
#         st.error('Response was empty or invalid. Try a shorter prompt or larger output limit.')
#     except Exception:
#         st.error('Connection or unexpected error. Please try again.')





import streamlit as st
from chatbot import generate_response, MODEL

st.set_page_config(page_title="Nexus AI", page_icon="✦", layout="wide")

st.markdown("""
<style>
.stApp {background: #0b1020; color: #f1f5ff;}
[data-testid="stSidebar"] {background: #151d30; border-right: 1px solid #303b52;}
[data-testid="stHeader"] {background: #0b1020;}
.block-container {max-width: 1100px; padding-top: 3rem; padding-bottom: 6rem;}
.stApp p, .stApp li {font-size: 19px; line-height: 1.65;}
[data-testid="stSidebar"] p, [data-testid="stWidgetLabel"] p {font-size: 16px;}
[data-testid="stSidebar"] h2 {font-size: 25px;}
.stApp textarea, .stApp input {font-size: 18px !important;}
[data-testid="stChatMessage"] {background: #151d30; border: 1px solid #303b52; border-radius: 16px; padding: 18px; margin-bottom: 14px;}
[data-testid="stChatMessage"] pre {font-size: 16px;}
[data-testid="stChatInput"] {border: 1px solid #8174d9; border-radius: 14px;}
[data-testid="stBottom"] {background: #0b1020;}
.stButton button {border-radius: 10px; border: 1px solid #8174d9; font-weight: 600;}
.hero {background: linear-gradient(120deg,#242044,#182b4d); border: 1px solid #50477b; border-radius: 20px; padding: 28px 32px; margin-bottom: 24px;}
.hero h1 {font-size: clamp(36px,5vw,56px); letter-spacing: -1px; color: #f5f3ff; margin: 0; padding: 0;}
.hero p {color: #d1c4ff; margin: 6px 0; font-size: 20px;}
.hero small {color: #b5c2dc; font-size: 15px;}

/* High contrast even if browser is using Streamlit light theme */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background: #0b1020 !important; color: #f1f5ff !important;}
.stApp p, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp label, [data-testid="stMarkdownContainer"], [data-testid="stMetricValue"], [data-testid="stMetricLabel"], [data-testid="stRadio"] span {color: #f1f5ff !important;}
[data-testid="stSidebar"] {color: #f1f5ff !important;}
[data-testid="stCaptionContainer"] p {color: #cbd5e1 !important; font-size: 15px !important;}
[data-testid="stWidgetLabel"] p {font-size: 18px !important; font-weight: 600;}
[data-testid="stChatMessage"] p {font-size: 21px !important; color: #f1f5ff !important;}
[data-testid="stMetricValue"] {font-size: 32px !important;}
.stApp textarea, .stApp input {background: #222b40 !important; color: #ffffff !important; caret-color: #ffffff; font-size: 19px !important;}
.stApp textarea::placeholder, .stApp input::placeholder {color: #cbd5e1 !important; opacity: 1;}
[data-baseweb="textarea"], [data-baseweb="base-input"], [data-testid="stChatInput"], [data-testid="stChatInput"] > div {background: #222b40 !important; color: #ffffff !important;}
[data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] {background: #0b1020 !important;}
.stButton button, [data-testid="stChatInput"] button {background: #4338ca !important; color: #ffffff !important;}
[data-testid="stSlider"] [role="slider"] {background: #a78bfa !important;}
.hero h1 {font-size: clamp(42px, 5vw, 60px) !important;}
.hero p {color: #ddd6fe !important; font-size: 23px !important;}
</style>
<div class="hero">
<h1>✦ NEXUS AI</h1>
<p>Your Intelligent AI Companion</p>
<small>Powered by Google Gemini · Context-aware conversations</small>
</div>
""", unsafe_allow_html=True)

if 'messages' not in st.session_state:
    st.session_state.messages = []
    st.session_state.usage = {'input': 0, 'output': 0, 'total': 0}
    st.session_state.calls = 0

with st.sidebar:
    st.header('AI Settings')
    st.caption(MODEL)
    instructions = st.text_area('System instructions', 'You are a helpful AI assistant.', max_chars=2000)
    temperature = st.slider('Temperature', 0.0, 1.0, 0.5)
    top_p = st.slider('Top-P', 0.1, 1.0, 0.9)
    max_tokens = st.slider('Max output tokens', 256, 2048, 1024, 256)
    turns = st.slider('Previous turns to send', 1, 10, 5)
    mode = st.radio('Response format', ['Text', 'JSON'])
    st.divider()
    st.subheader('Token Analytics')
    st.metric('Total tokens', st.session_state.usage['total'])
    left, right = st.columns(2)
    left.metric('Input', st.session_state.usage['input'])
    right.metric('Output', st.session_state.usage['output'])
    st.caption('Session usage includes repeated context and reported thinking tokens.')
    st.caption('Free-tier requests cost $0 when eligible; quota still applies.')
    if st.button('＋ New Conversation', use_container_width=True):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        if message.get('format') == 'JSON':
            st.code(message['content'], language='json')
        else:
            st.markdown(message['content'])

if not st.session_state.messages:
    st.markdown('### How can I help you today?')
    st.markdown('Ask a question, explore an idea, write code or learn something new.')

prompt = st.chat_input('Ask Nexus AI anything...', max_chars=4000)
if prompt:
    if st.session_state.calls >= 20:
        st.warning('Demo session request limit reached.')
        st.stop()
    with st.chat_message('user'):
        st.write(prompt)
    try:
        st.session_state.calls += 1
        with st.spinner('Generating response...'):
            answer, usage = generate_response(
                prompt, st.session_state.messages, instructions,
                temperature, top_p, max_tokens, turns, mode
            )
        for key in usage:
            st.session_state.usage[key] += usage[key]
        if not answer:
            st.error('Empty or invalid response. Try a larger output limit.')
        else:
            st.session_state.messages.extend([
                {'role': 'user', 'content': prompt},
                {'role': 'assistant', 'content': answer, 'format': mode}
            ])
            st.rerun()
    except (ValueError, RuntimeError) as exc:
        st.error(str(exc))
    except Exception:
        st.error('Connection or unexpected error. Please try again.')
import json 
from pathlib import Path
import streamlit as st

LOCALES_DIR = Path(__file__).parent / 'locales'
LANGS = {'en': 'EN', 'zh': '中文'}


@st.cache_data
def _load(lang: str) -> dict:
    with open(LOCALES_DIR / f'{lang}.json', encoding='utf-8') as f:
        return json.load(f)
    
    
def init_lang():
    if 'lang' not in st.session_state:
        url_lang = st.query_params.get('lang', 'en')
        st.session_state.lang = url_lang if url_lang in LANGS else 'en'


def t(key: str, **kwargs) -> str:
    lang = st.session_state.get('lang', 'en')
    text = _load(lang).get(key) or _load('en').get(key, key)
    return text.format(**kwargs) if kwargs else text


def language_toggle():
    '''renders en/zh switch'''
    st.radio('Language', options=list(LANGS), format_func=LANGS.get, key='lang', horizontal=True, label_visibility='collapsed')
    st.query_params['lang'] = st.session_state.lang
    
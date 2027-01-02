import streamlit
import streamlit as st 
import random
from google import genai
from config import LANGUAGES,LEVELS
from gemini_client import extract_notes,get_client,make_flashcards
from helpers import yt_id

DEFAULTS={
    "link":None,
    "notes":None,
    "cards":None,
    "card_pos":0,
    "flipped":False,
    "quiz":None,
    "quiz_problems":[],
    "quiz_submitted":False,
    "log":[],
}

def init_state():
    for key,value in DEFAULTS.items():
        if key not in st.session_state:
            if isinstance(value,list):
                value= value.copy()
            st.session_state[key] = value

def reset_state():
    for key,value in DEFAULTS.items():
        if isinstance(value,list):
            value = value.copy()
        st.session_state[key]=value
    st.rerun()

def show_input_screen(client,level,language):
    link=st.text_input("Enter Youtube Lecture Link")
    if st.button("Build Study Kit"):
        if client is None:
            print("API Key is Missing.Add GEMINI_API_KEY to your .env file.")
            st.stop()
        video_id = yt_id(link)
        if video_id is None:
            print("That doesn't look like a YouTube Video link")
            st.stop()
        st.session_state.link = "https://www.youtube.com/watch?v="+video_id
        with st.spinner("Watching the lecture ..."):
            st.session_state.notes = extract_notes(
                client,
                st.session_state.link,
                level,
                language,
                st.session_state.log
            )
        st.rerun()

def flip_card():
    st.session_state.flipped = not  st.session_state.flipped

def next_card():
    st.session_state.card_pos = st.session_state.card_pos + 1 
    st.session_state.flipped = False

def show_flashcards_tab(client,count,language):
    if st.session_state.cards is None:
        if st.button("Generate Flashcards"):
            st.session_state.cards = make_flashcards(
                client,
                st.session_state.notes,
                count,
                language,
                st.session_state.log
            )
            st.rerun()
            return
    cards = st.session_state.cards
    pos = st.session_state.card_pos % len(cards)
    card = cards[pos]
    st.caption(f"Card{pos+1} of {len(cards)}")
    with st.container(border=True):
        if st.session_state.flipped:
            st.markdown("ANSWER")
            st.write(card["back"])
        else:
            st.markdown("QUESTION")
            st.write(card["front"])

    col1,col2 = st.columns(2)
    col1.button("Flip",on_click=flip_card)
    col2.button("Next",on_click=next_card)
    
#Main APP Code

st.set_page_config(
    page_title="LECTURE LAB",
    page_icon="🎓",
    layout="wide",
)
init_state()
client = get_client()
with st.sidebar:
    st.title("🎓LECTURE LAB")
    language = st.selectbox("Language",LANGUAGES)
    level= st.selectbox("Level",LEVELS)
    flashcard_count = st.slider("Flash Cards",min_value=5,max_value=20,value=10)
    quiz_count = st.slider("Quiz Questions",min_value=3,max_value=15,value=5)
    if st.button("New Video"):
        reset_state()

    if st.session_state.notes is None:
        show_input_screen(client,level,language)
    else:
        left,right = st.columns([1,1])
        with left:
            st.video(st.session_state.link)
        with right:
            st.header(st.session_state.notes["title"])
            st.header(st.session_state.notes["summary"])
        tab1,tab2,tab3 = st.tabs(["Flashcards","Quiz","Usage"])
        with tab1:
            show_flashcards_tab(client,flashcard_count,language)

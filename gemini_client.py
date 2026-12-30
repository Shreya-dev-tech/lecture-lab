import os
from dotenv import load_dotenv
from google import genai
def get_client():
    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    return genai.Client(api_key=key)

def video_part(youtube_link):
    return{
        "type":"video",
        "uri":youtube_link,
    }


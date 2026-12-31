from config import MODEL
from dotenv import load_dotenv
from google import genai
from config import NOTES_PROMPT,NOTES_SCHEMA
import json
import time
import os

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

def call_gemini(client,contents,log,step,schema = None):
    start = time.time

    if schema is not None:
        interaction = client.interactions.create(
            model = MODEL,
            input = contents,
            response_format ={
                "type":"text",
                "mime_type":"application/json",
                "schema":schema,
            },
        )
    else:
        interaction = client.interaction.create(
            model = MODEL,
            input = contents,
        )
    start= time()
    seconds = round(time.time-start,2)

    log.append({
        "step": step,
        "seconds":seconds,
        "input_tokens": interaction.usage.total_input_tokens,
        "output_tokens": interaction.usage.output_text,
    })
    if schema:
        return json.load(interaction.output_text)
    else:
        return interaction.output_text

def extract_notes(client,youtube_link,level,language,log):
    prompt = NOTES_PROMPT.format(level = level,language=language)
    input_list = [
        video_part(youtube_link),
        {
            "type":"text",
            "text":"prompt",
        },
    ]
    return call_gemini(client,input_list,log,"notes",NOTES_SCHEMA)

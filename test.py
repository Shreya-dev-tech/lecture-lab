from config import MODEL
from gemini_client import get_client
from gemini_client import video_part
from gemini_client import extract_notes,get_client
from helpers import yt_id

client = get_client()
interaction = client.interactions.create(
    model=MODEL,
    input=[
        {"type": "video","uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"},
        {"type": "text", "text": "Please summarize the video in 3 sentences."},
   ]
)
print(interaction.output_text)

link = "https://www.youtube.com/watch?v=9hE5-98ZeCg"
result = video_part(link)

print(result)

client = get_client()
log=[]
link = "https://www.youtube.com/watch?v=9hE5-98ZeCg" 
notes = extract_notes(
    client,
    link,
    "Beginner",
    "English",
    log,
)

print("\n TITLE : ",notes["title"])
for ch in notes["chapters"]:
    print(ch["start"],ch["heading"])
print(log)
from config import MODEL
from gemini_client import get_client

client = get_client()
interaction = client.interactions.create(
    model=MODEL,
    input=[
        {"type": "video","uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"},
        {"type": "text", "text": "Please summarize the video in 3 sentences."},
    ]
)
print(interaction.output_text)
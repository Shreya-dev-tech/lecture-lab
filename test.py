from config import MODEL
from gemini_client import get_client
client = get_client()
interaction = client.interactions.create(
    model ="gemini-3.8-flash",
    input =[
        {"type": "text","text":"please summarize the video in 3 sentences "},
        {"type": "video","uri":"https://www.youtube.com/watch?v=8FrHAIZptK4"},
    ]
)
print(interaction.output_text)
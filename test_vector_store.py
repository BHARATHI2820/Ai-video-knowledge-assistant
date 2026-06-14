from src.youtube_processor import get_transcript
from src.vector_store import create_vector_store


youtube_url = input("Enter YouTube URL: ")

data = get_transcript(youtube_url)

create_vector_store(data["transcript"])

print("Vector Store Created Successfully!")
print("SCRIPT STARTED")

from src.youtube_processor import get_transcript

youtube_url = input("Enter YouTube URL: ")

data = get_transcript(youtube_url)

print("\nVideo ID:")
print(data["video_id"])

print("\nTranscript Preview:")
print(data["transcript"][:1000])
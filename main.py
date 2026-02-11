import os
import sys
import asyncio
import requests
from dotenv import load_dotenv

import google.generativeai as genai
import edge_tts

from moviepy import ImageClip, AudioFileClip, concatenate_videoclips


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

SCRIPT_FILE = "script.txt"
VOICE_FILE = "voice.mp3"
IMAGE_DIR = "images"
FINAL_VIDEO = "final.mp4"


# -----------------------------
# STEP 1 : Script generation
# -----------------------------
def generate_script(topic):
    genai.configure(api_key=GEMINI_API_KEY)

    model = genai.GenerativeModel("models/gemini-flash-latest")



    prompt = f"""
Write a short YouTube video script (about 120 words)
on this topic:

{topic}

Simple language.
No headings.
Only spoken style.
"""

    response = model.generate_content(prompt)

    script = response.text.strip()

    with open(SCRIPT_FILE, "w", encoding="utf-8") as f:
        f.write(script)

    print("Script created")
    return script


# -----------------------------
# STEP 2 : Voice generation
# -----------------------------
async def generate_voice(script_text):
    communicate = edge_tts.Communicate(
        text=script_text,
        voice="en-US-JennyNeural"
    )

    await communicate.save(VOICE_FILE)
    print("Voice created")


# -----------------------------
# STEP 3 : Download images
# -----------------------------
def download_images(query, total_images=6):

    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)

    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": total_images
    }

    r = requests.get(url, headers=headers, params=params)
    data = r.json()

    photos = data.get("photos", [])

    saved = 0

    for i, photo in enumerate(photos):
        img_url = photo["src"]["landscape"]
        img_data = requests.get(img_url).content

        file_path = os.path.join(IMAGE_DIR, f"img_{i}.jpg")

        with open(file_path, "wb") as f:
            f.write(img_data)

        saved += 1

    print(f"{saved} images downloaded")


# -----------------------------
# STEP 4 : Make video
# -----------------------------
def make_video():

    audio = AudioFileClip(VOICE_FILE)
    duration = audio.duration

    images = sorted([
        os.path.join(IMAGE_DIR, f)
        for f in os.listdir(IMAGE_DIR)
        if f.endswith(".jpg")
    ])

    per_image_duration = duration / len(images)

    clips = []

    for img in images:
        clip = ImageClip(img).with_duration(per_image_duration)

        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    video = video.with_audio(audio)


    video.write_videofile(
        FINAL_VIDEO,
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    print("Final video created")


# -----------------------------
# MAIN PIPELINE
# -----------------------------
def main():

    if len(sys.argv) < 2:
        print("Usage: python main.py \"your topic\"")
        return

    topic = sys.argv[1]

    print("Topic:", topic)

    script = generate_script(topic)

    asyncio.run(generate_voice(script))

    download_images(topic)

    make_video()


if __name__ == "__main__":
    main()

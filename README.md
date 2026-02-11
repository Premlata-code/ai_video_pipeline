# AI Video Pipeline (Python)

This project automatically creates a short video from a text topic using:

* Google Gemini (script generation)
* Pexels (images)
* Text‑to‑speech (voice)
* MoviePy (video creation)

It was built as a small end‑to‑end automation project for assessment / internship purposes.

---

## Features

* Generate a short script using Gemini API
* Download related images automatically from Pexels
* Generate voice narration
* Combine images + voice into a video
* One command to generate a full video

---

## Project Structure


ai_video_pipeline/
│
├── main.py
├── .env
├── requirements.txt
├── images/
├── audio/
├── output/
└── venv/


---

## Requirements

* macOS
* Python 3.10+
* Internet connection

---

## Step 1 – Create Virtual Environment


python3 -m venv venv


Activate:


source venv/bin/activate


---

## Step 2 – Install dependencies


pip install -r requirements.txt

---

## Step 3 – Create .env file

Create a file named .env in the project root folder.

Example:


GEMINI_API_KEY=YOUR_GEMINI_API_KEY
PEXELS_API_KEY=YOUR_PEXELS_API_KEY


---

## Step 4 – How to get API keys

### Gemini API key

Get it from:
[https://aistudio.google.com/app/apikey]

### Pexels API key

Get it from:
[https://www.pexels.com/api/]

---

## Step 5 – Run the project


python3 main.py "How AI can automate real‑world tasks for small businesses"


---

## Output

After successful run:

* Images are saved inside `images/`
* Voice file is saved inside `audio/`
* Final video is saved inside `output/`

---

## Important Note (MoviePy change)

New versions of MoviePy use:

* with_duration() instead of set_duration()
* with_audio() instead of set_audio()

This project already uses the new method names.

---

## Example Command


python3 main.py "Artificial Intelligence in daily life"


---

## Technologies Used

* Python
* Google Gemini API
* Pexels API
* MoviePy
* dotenv

---

## Purpose of this project

This project demonstrates:

* API integration
* automation pipeline
* AI based content generation
* Python based media processing

It was created as a technical assessment project.

---

## Author

Premlata
GitHub: [https://github.com/Premlata-code]
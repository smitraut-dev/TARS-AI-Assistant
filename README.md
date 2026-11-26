# T.A.R.S. – Tactical Assistance and Response System

A modular Python-based desktop AI voice assistant designed to provide voice interaction, AI-powered responses, weather information, browser interaction and customizable personality settings.

## Features

- **Voice Interaction:** Speech recognition and text-to-speech.
- **AI Responses:** Gemini-powered conversational responses.
- **Weather Integration:** Fetches weather information using location coordinates.
- **Browser Interaction:** Opens web searches and Spotify playlists.
- **Customizable Personality:** Adjustable personality and response filters.
- **Modular Structure:** Separate Python modules for different functionalities.

## Tech Stack

- Python
- Google Gemini API
- SpeechRecognition
- pyttsx3
- Requests
- python-dotenv

## Project Structure

- `BRAIN/brain.py` – Main application.
- `BRAIN/llm_brain.py` – AI response handling.
- `BRAIN/api_handler.py` – Weather API integration.
- `BRAIN/personality.py` – Personality customization.
- `BRAIN/config.py` – Playlist and location configuration.

## Setup and Installation

1. Clone or download this repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Open the `BRAIN` folder.
4. Create a `.env` file inside `BRAIN` and add your own Gemini API key:

   `GOOGLE_API_KEY=YOUR_API_KEY_HERE`

5. Open `config.py` and enter your preferred location coordinates and Spotify playlist URL.
6. Run the application from the `BRAIN` folder:

   `python brain.py`

## Configuration

Users must provide their own Gemini API key, location coordinates and Spotify playlist URL.

Do not share your API key publicly.

## Note

This project is an ongoing personal development project. Features and functionality may evolve over time.

## Author

Smit Raut
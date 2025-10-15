# Spotify Playlist Downloader 🎵

[![Python](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org/)

A Python script to download Spotify playlist songs as MP3s from YouTube.  
This is a **personal-use tool only** ⚠️ and should not be used to redistribute copyrighted music.

---

## ✅ Features

- 🎵 Fetch tracks from Spotify playlists (public or private)  
- 💾 Save playlist metadata to CSV (`spotify_playlist.csv`)  
- 🎶 Automatically download songs from YouTube as MP3  
- 📂 Saves all downloads to a dedicated folder (`Downloaded_Songs/`)  

---

## 🛠️ Requirements

- Python 3.10+  
- [Spotify Developer Account](https://developer.spotify.com/dashboard/) (Client ID & Secret)  
- [FFmpeg](https://ffmpeg.org/download.html) installed and added to PATH  
- Python packages:
  ```bash
  pip install -r requirements.txt

---

## ⚙️ Setup Spotify Credentials

- Create a Spotify app at Spotify Developer Dashboard
- Copy your Client ID, Client Secret, and set a Redirect URI (e.g., http://127.0.0.1:8888/callback).
- Create a .env file in the project folder

---

## 🚀 Usage

- Run the script:
   ```bash   
   python download.py

- Paste your Spotify playlist URL when prompted.
- The script will fetch and save all tracks

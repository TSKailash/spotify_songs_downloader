import spotipy
from spotipy.oauth2 import SpotifyOAuth
import csv
from dotenv import load_dotenv
import os
import subprocess
import sys

SCOPE = "playlist-read-private playlist-read-collaborative"
load_dotenv()

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
SPOTIFY_REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI")

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET,
    redirect_uri=SPOTIFY_REDIRECT_URI,
    scope=SCOPE
))

playlist_url = input("Enter Spotify playlist URL: ").strip()
playlist_id = playlist_url.split("playlist/")[1].split("?")[0]

results = sp.playlist_items(playlist_id, additional_types=['track'])
tracks = []
for item in results['items']:
    t = item['track']
    if t is None: 
        continue
    tracks.append({
        'name': t['name'],
        'artists': ", ".join([a['name'] for a in t['artists']]),
        'album': t['album']['name'],
        'spotify_uri': t['uri'],
        'track_id': t['id']
    })

csv_file = 'spotify_playlist.csv'
with open(csv_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['name','artists','album','spotify_uri','track_id'])
    writer.writeheader()
    writer.writerows(tracks)

print(f"Exported {len(tracks)} tracks to {csv_file}")

output_dir = "Downloaded_Songs"
os.makedirs(output_dir, exist_ok=True)

for row in tracks:
    song_name = row["name"].strip()
    artist = row["artists"].strip()
    search_query = f"{song_name} {artist} official audio"
    print(f"🎵 Downloading: {search_query}")

    subprocess.run([
        sys.executable, "-m", "yt_dlp",
        "-x", "--audio-format", "mp3",
        "-o", f"{output_dir}/%(title)s.%(ext)s",
        f"ytsearch1:{search_query}"
    ])

print("✅ All songs downloaded!")

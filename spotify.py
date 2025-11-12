from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd 
import matplotlib.pyplot as plt 
import re 
import os
from dotenv import load_dotenv
import requests


# Load environment variables from .env file
load_dotenv()

CLIENT_ID = os.getenv("Client_ID")
CLIENT_SECRET = os.getenv("Client_secret")

client_credentials_manager = SpotifyClientCredentials(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)

sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)


# Full track URL (example: Shape of You by Ed Sheeran)
track_url = "https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp"

# Extract track ID directly from URL using regex
track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

# Fetch track details
track=sp.track(track_id)
print(track)

## Extract metadata
track_data= {
    'Track Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['popularity'],
    'Duration (minutes)': track['duration_ms']/60000
}
"""Core functionality for spotipy_extractor."""

import logging
import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd

load_dotenv()

logger = logging.getLogger(__name__)


def extract_spotify_data():
    """Extract data from Spotify API.
    
    Returns:
        dict: Extracted Spotify data
    """
    logger.info("Extracting Spotify data...")
    # TODO: Implement Spotify API extraction

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:3000"),
        scope="playlist-read-private"
    ))

    tracks = []
    track_ids = []
    results = sp.playlist_tracks("https://open.spotify.com/playlist/71w2wSNsGOKHHpCjMd0TuY?si=fa29f2d5784f4bf1")

    for index, r in enumerate(results["items"]):
        item = r["item"]
        track_id = item["id"]
        track_name = item["name"]
        track_artists = [artist['name'] for artist in item['artists']]
        print(track_name, " by ", track_artists)
        tracks.append((index, track_name, track_artists))
        track_ids.append(track_id)

    df = pd.DataFrame(tracks, columns=["index", "track_name", "track_artists"])
    print(df.head())
    # features = []
    # for id in track_ids:
    #     print(id)
    #     feature = sp.audio_features(id)
    #     print(feature)
    #     features.append(feature[0])

    # df = pd.DataFrame(features)[["id", "tempo", "key", "mode", "energy", "danceability"]]
    # print(df.head())
    return {}
# df.to_csv("playlist.csv", index=False)
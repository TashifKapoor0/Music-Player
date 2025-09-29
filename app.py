import os
import threading
import time
import random
from pygame import mixer
from mutagen.mp3 import MP3
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
MUSIC_DIR = os.getenv("MUSIC_DIR", "music")
DEFAULT_VOLUME = int(os.getenv("DEFAULT_VOLUME", "70"))

# Initialize mixer
mixer.init()

# -------------------- SESSION STATE INIT -------------------- #
if "playlist" not in st.session_state:
    st.session_state.playlist = []
if "song_names" not in st.session_state:
    st.session_state.song_names = []
if "current_index" not in st.session_state:
    st.session_state.current_index = -1
if "is_paused" not in st.session_state:
    st.session_state.is_paused = False
if "stop_thread" not in st.session_state:
    st.session_state.stop_thread = False
if "progress_placeholder" not in st.session_state:
    st.session_state.progress_placeholder = None
if "time_placeholder" not in st.session_state:
    st.session_state.time_placeholder = None
if "song_length" not in st.session_state:
    st.session_state.song_length = 0
if "volume_slider" not in st.session_state:
    st.session_state.volume_slider = DEFAULT_VOLUME
if "shuffle_mode" not in st.session_state:
    st.session_state.shuffle_mode = False

# -------------------- FUNCTIONS -------------------- #
def load_playlist():
    files = [f for f in os.listdir(MUSIC_DIR) if f.endswith(".mp3")]
    st.session_state.playlist = [os.path.join(MUSIC_DIR, f) for f in files]
    st.session_state.song_names = [os.path.basename(f) for f in st.session_state.playlist]

def play_song(index):
    if 0 <= index < len(st.session_state.playlist):
        st.session_state.stop_thread = True
        time.sleep(0.1)
        st.session_state.stop_thread = False

        st.session_state.current_index = index
        mixer.music.load(st.session_state.playlist[index])
        mixer.music.play()
        mixer.music.set_volume(st.session_state.volume_slider / 100)
        st.session_state.is_paused = False

        audio = MP3(st.session_state.playlist[index])
        st.session_state.song_length = int(audio.info.length)

        # Initialize placeholders for progress bar and time
        st.session_state.progress_placeholder = st.empty()
        st.session_state.time_placeholder = st.empty()

        threading.Thread(target=update_progress, daemon=True).start()

def stop_song():
    mixer.music.stop()
    st.session_state.stop_thread = True
    st.session_state.is_paused = False

def pause_song():
    if mixer.music.get_busy():
        mixer.music.pause()
        st.session_state.is_paused = True

def resume_song():
    if st.session_state.is_paused:
        mixer.music.unpause()
        st.session_state.is_paused = False

def next_song():
    if st.session_state.shuffle_mode:
        next_index = random.randint(0, len(st.session_state.playlist)-1)
    else:
        next_index = st.session_state.current_index + 1
        if next_index >= len(st.session_state.playlist):
            next_index = 0
    play_song(next_index)

def prev_song():
    prev_index = st.session_state.current_index - 1
    if prev_index < 0:
        prev_index = len(st.session_state.playlist) - 1
    play_song(prev_index)

def set_volume(vol_percent):
    mixer.music.set_volume(vol_percent / 100)

def update_progress():
    while mixer.music.get_busy() and not st.session_state.stop_thread:
        pos = mixer.music.get_pos() // 1000
        progress = min(pos / st.session_state.song_length, 1.0)
        # Update progress bar
        st.session_state.progress_placeholder.progress(progress)
        # Update time label
        st.session_state.time_placeholder.text(
            f"⏱ {pos//60:02}:{pos%60:02} / {st.session_state.song_length//60:02}:{st.session_state.song_length%60:02}"
        )
        time.sleep(1)
    # Reset progress bar when song ends
    st.session_state.progress_placeholder.progress(0)
    st.session_state.time_placeholder.text("⏱ 00:00 / 00:00")

# -------------------- STREAMLIT UI -------------------- #
st.title("🎵 Streamlit Music Player")
st.write("Upload your MP3 files in the 'music' folder and control playback here.")

# Load playlist
if not os.path.exists(MUSIC_DIR):
    st.error(f"No '{MUSIC_DIR}' folder found in the project directory!")
    st.stop()

load_playlist()

if not st.session_state.playlist:
    st.warning("No MP3 files found in the music folder.")
    st.stop()

# Volume slider
st.session_state.volume_slider = st.slider("Volume", 0, 100, st.session_state.volume_slider)
set_volume(st.session_state.volume_slider)

# Shuffle checkbox
st.session_state.shuffle_mode = st.checkbox("Shuffle", value=st.session_state.shuffle_mode)

# Song selection
song_choice = st.selectbox("Select Song", st.session_state.song_names)
selected_index = st.session_state.song_names.index(song_choice)

# Playback controls
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    if st.button("⏮ Previous"):
        prev_song()
with col2:
    if st.button("▶ Play"):
        play_song(selected_index)
with col3:
    if st.button("⏸ Pause"):
        pause_song()
with col4:
    if st.button("▶ Resume"):
        resume_song()
with col5:
    if st.button("⏹ Stop"):
        stop_song()

# Display currently playing
if 0 <= st.session_state.current_index < len(st.session_state.playlist):
    st.info(f"🎧 Now Playing: {st.session_state.song_names[st.session_state.current_index]}")

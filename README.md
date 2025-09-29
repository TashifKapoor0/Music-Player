1. 🎵 Streamlit Music Player

An **interactive, lightweight, and user-friendly music player** built entirely in Python using **Streamlit, Pygame, and Mutagen**. This project allows users to play MP3 files directly from a local folder, control playback, adjust volume, and visualize song progress in real-time—all from a web interface.

2. 🚀 Project Overview

Traditional desktop music players are often heavy and complex. This **Streamlit Music Player** is designed to be:

- **Lightweight** – No heavy GUI frameworks needed.  
- **Accessible** – Runs in a web browser.  
- **Interactive** – Real-time playback controls with progress visualization.  
- **Customizable** – Supports shuffle, volume control, and dynamic song selection.  

It is perfect for **learning Python GUI/web app integration**, experimenting with audio manipulation, or just listening to your favorite songs quickly.

3. 🌟 Key Features

| Feature | Description |
|---------|-------------|
| **Play / Pause / Resume / Stop** | Control music playback seamlessly. |
| **Next / Previous Song** | Navigate through your playlist effortlessly. |
| **Shuffle Mode** | Randomize song playback for a dynamic listening experience. |
| **Volume Control** | Adjust the volume from 0 to 100%. |
| **Progress Bar & Time Display** | See real-time song progress and elapsed/remaining time. |
| **Web-based Interface** | Streamlit provides a lightweight, browser-accessible UI. |

4. 🎨 User Interface

- **Song Selection Dropdown** – Choose the song you want to play.  
- **Playback Controls** – Buttons for `Previous`, `Play`, `Pause`, `Resume`, `Stop`.  
- **Shuffle Checkbox** – Enable or disable shuffle mode.  
- **Volume Slider** – Control volume dynamically.  
- **Progress Bar with Timer** – Visualize the current playback progress and remaining time.  
- **Now Playing Indicator** – Displays the currently playing song in real-time.  


5. 🛠️ Tech Stack & Dependencies

- **Python 3.13+**  
- **Streamlit** – Web interface  
- **Pygame** – Audio playback  
- **Mutagen** – MP3 metadata handling  
- **Python-dotenv** – Environment variable management  

6. ⚙️ Setup & Installation:

1. Clone the repository:
git clone https://github.com/username/music-player.git
cd music-player

2. Create a virtual environment:
python -m venv venv

3. Activate the virtual environment:
# Windows
.\venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

4. Install dependencies:
pip install -r requirements.txt

5. Add MP3 files:
Place your MP3 files in the music/ folder. The app will detect all .mp3 files automatically.

6. Run the Streamlit app:
streamlit run app.py

7. Open in browser:
Streamlit automatically opens your default browser at http://localhost:8501.

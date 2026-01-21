import streamlit as st
import re, os, yt_dlp
from tempfile import NamedTemporaryFile

GROQ_API_KEY = ""

st.set_page_config(page_title="AI YouTube Summarizer", page_icon="🎥", layout="centered")

def extract_video_id(url: str) -> str:
    m = re.search(r"(?:youtu\.be\/|watch\?v=|\/embed\/)([^&?\/]+)", url)
    return m.group(1) if m else None

def is_valid_youtube_url(url: str) -> bool:
    pattern = r"^https://(?:www\.)?(?:youtube\.com/watch\?v=[\w-]+|youtube\.com/shorts/[\w-]+|youtu\.be/[\w-]+)(?:[&?].*)?$"
    return bool(re.match(pattern, url))

def get_video_info(url):
    ydl_opts = {'quiet': True, 'no_warnings': True, 'extract_flat': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            if not info:
                return None
            vid = info.get("id") or extract_video_id(url)
            return {
                "id": vid,
                "title": info.get("title", "Unknown Title"),
                "thumbnail": info.get("thumbnail") or f"https://img.youtube.com/vi/{vid}/maxresdefault.jpg"
            }
        except Exception as e:
            st.error(f"yt_dlp video info error: {e}")
            return None

def download_and_parse_subtitles(video_url, lang="en"):
    
    tmp = NamedTemporaryFile(delete=False, suffix=".vtt")
    tmp.close()
    sub_path = tmp.name

    ydl_opts = {
        "skip_download": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": [lang],
        "subtitlesformat": "vtt",
        "outtmpl": sub_path.replace(".vtt","")  
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            
            ydl.download([video_url])

        
        vtt_file = None
        for file in os.listdir(os.path.dirname(sub_path)):
            if file.startswith(os.path.basename(sub_path).replace(".vtt","")) and file.endswith(".vtt"):
                vtt_file = os.path.join(os.path.dirname(sub_path), file)
                break

        if not vtt_file or not os.path.exists(vtt_file):
            return None

        
        lines = []
        with open(vtt_file, "r", encoding="utf-8") as f:
            for line in f:
                
                if re.match(r"^\d\d:\d\d:\d\d\.\d\d\d -->", line) or line.strip().isdigit() or line.startswith("WEBVTT"):
                    continue
                text = line.strip()
                if text:
                    lines.append(text)

        
        os.remove(vtt_file)

        return " ".join(lines)

    except Exception as e:
        return None

def summarize_with_groq(text):
    import requests
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }
    prompt = f"""
Provide a structured summary of this transcript:

{text[:35000]}
"""
    body = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role":"system","content":"You summarize transcripts."},
            {"role":"user","content":prompt},
        ],
        "temperature": 0.3,
        "max_tokens": 1024
    }
    try:
        res = requests.post(url, headers=headers, json=body, timeout=30)
        res.raise_for_status()
        return res.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"

st.title("AI YouTube Video Summarizer")
st.text("An AI tool that turns any YouTube video into a clear, concise summary in seconds by extracting and summarizing its subtitles.")
video_url = st.text_input("YouTube URL")

if st.button("Generate Summary"):
    if not video_url:
        st.warning("You need to enter a YouTube URL.")
    elif not is_valid_youtube_url(video_url):
        st.error("Please enter a valid YouTube URL (watch, shorts, or youtu.be format).")
    else:
        info = get_video_info(video_url)
        if not info:
            st.error("Could not fetch video info")
        else:
            st.write("Downloading subtitles...")
            transcript = download_and_parse_subtitles(video_url)
            if not transcript:
                st.error("No subtitles found (auto/manual).")
            else:
                st.write("Summarizing...")
                summary = summarize_with_groq(transcript)
                st.image(info["thumbnail"])
                st.subheader(info["title"])
                st.markdown(summary)
                st.download_button("Download Summary", summary, file_name="summary.md")

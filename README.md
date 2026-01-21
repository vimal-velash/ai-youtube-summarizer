# 🎥 AI YouTube Summarizer

An intelligent tool that transforms long YouTube videos into clear, structured, and concise summaries. By leveraging `yt-dlp` for subtitle extraction and Groq's high-performance Llama-3 models, this application provides instant insights without requiring you to watch the entire video.

## ✨ Features

* **Multi-Format Support**: Works with standard YouTube URLs, Shorts, and shortened `youtu.be` links.
* **Smart Subtitle Extraction**: Automatically detects and downloads manual or auto-generated subtitles in English.
* **AI-Powered Summarization**: Utilizes the `llama-3.3-70b-versatile` model via Groq API for lightning-fast, high-quality summaries.
* **Visual Context**: Displays video thumbnails and titles alongside the summary.
* **Exportable Results**: Download your generated summary as a Markdown file with a single click.
* **Streamlit Interface**: A clean, responsive web-based UI for effortless interaction.

## 🛠️ Tech Stack

* **Frontend**: [Streamlit](https://streamlit.io/)
* **Subtitle Extraction**: [yt-dlp](https://github.com/yt-dlp/yt-dlp)
* **LLM Provider**: [Groq Cloud API](https://console.groq.com/)
* **Model**: Llama 3.3 70B Versatile
* **Language**: Python 3.9+

## 🚀 Getting Started

### Prerequisites

1. **Python 3.9+** installed on your system.
2. **Groq API Key**: Obtain a free API key from [Groq Console](https://console.groq.com/).

### Installation

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/vimal-velash/ai-youtube-summarizer.git](https://github.com/vimal-velash/ai-youtube-summarizer.git)
   cd ai-youtube-summarizer

```

2. **Install dependencies**:
```bash
pip install streamlit yt-dlp requests

```


3. **Configure API Key**:
Open the Python file and replace the `GROQ_API_KEY` placeholder with your actual key:
```python
GROQ_API_KEY = "your_api_key_here"

```



### Running the App

```bash
streamlit run app.py

```

## 📖 How It Works

1. **URL Validation**: The app uses Regex to ensure the provided link is a valid YouTube URL.
2. **Metadata Fetching**: `yt-dlp` extracts the video title and high-resolution thumbnail.
3. **Transcript Processing**:
* The app attempts to download English subtitles (manual or auto-generated).
* Subtitles are converted from `.vtt` format into a clean, timestamp-free text string.


4. **AI Generation**: The cleaned transcript is sent to Groq's Llama-3 model with a custom system prompt to generate a structured summary.

## ⚠️ Important Notes

* **Subtitles Required**: This tool relies on the presence of subtitles (captions). If a video has captions disabled or is very new (processing), the tool will not be able to generate a summary.
* **Token Limits**: The current implementation sends up to the first 35,000 characters of a transcript to fit within model context windows.

## 📄 License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
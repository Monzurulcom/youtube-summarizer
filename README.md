# YouTube Video Summarizer 🎥

A simple Streamlit app that summarizes YouTube videos using OpenAI's GPT and Whisper APIs.

## Features

### Core Functionality
- ✅ Uses YouTube's built-in transcripts when available
- ✅ Falls back to audio download + Whisper transcription when no transcript exists
- ✅ Generates structured, actionable summaries using GPT-3.5
- ✅ Shows both summary and full transcript

### Enhanced UI/UX
- 🎨 Modern, animated gradient design
- 📹 Video thumbnail and metadata display (title, channel, duration, views)
- 📋 One-click copy summary to clipboard
- 📥 Download summary as Markdown file
- 🎯 Beautiful card-based layout
- ⚡ Smooth animations and transitions
- 📱 Fully responsive mobile design
- 🔄 Real-time status updates with loading indicators

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (with available credits)
- FFmpeg (required for audio processing)

### Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

## Setup

1. **Clone or download this project**

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up your OpenAI API key:**
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

## Usage

1. **Run the app:**
```bash
streamlit run app.py
```

2. **Open your browser** (usually opens automatically at `http://localhost:8501`)

3. **Paste a YouTube URL** and click "Summarize"

4. **Wait for the magic** ✨
   - App checks for existing transcript
   - If none found, downloads audio and transcribes
   - Generates AI summary

## How It Works

1. **Extract Video ID** from YouTube URL
2. **Fetch Video Metadata** - Get title, thumbnail, channel, and duration
3. **Try YouTube Transcript API** - Fast if transcript exists
4. **Fallback to Whisper** - Downloads audio and transcribes if no transcript
5. **Summarize with GPT-3.5** - Generates structured, actionable summary
6. **Display & Export** - View, copy, or download your summary

## Cost Estimate (OpenAI API)

- **Whisper API**: ~$0.006 per minute of audio
- **GPT-3.5-turbo**: ~$0.0005-0.002 per summary
- **Example**: 10-minute video = ~$0.06-0.07 total

Very affordable for personal use!

## Troubleshooting

**"OpenAI API key not found"**
- Make sure `.env` file exists with `OPENAI_API_KEY=your-key`
- Restart the Streamlit app after adding the key

**"Error downloading audio"**
- Install FFmpeg (see Prerequisites)
- Check if YouTube video is restricted or private

**"Invalid YouTube URL"**
- Supported formats:
  - `https://www.youtube.com/watch?v=VIDEO_ID`
  - `https://youtu.be/VIDEO_ID`
  - `https://www.youtube.com/embed/VIDEO_ID`

## Project Structure

```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment file
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## License

MIT - Feel free to use and modify for personal use.

## Support

For issues with:
- **OpenAI API**: Check [OpenAI documentation](https://platform.openai.com/docs)
- **YouTube downloads**: Check [yt-dlp documentation](https://github.com/yt-dlp/yt-dlp)
- **Streamlit**: Check [Streamlit documentation](https://docs.streamlit.io)

---

Made for personal use. Enjoy summarizing! 🚀

# YouTube Video Summarizer 🎥

A modern, AI-powered Streamlit application that summarizes YouTube videos using OpenAI's GPT and Whisper APIs. Features a beautiful, animated UI with video metadata display, one-click copy/download functionality, and comprehensive export options.

## ✨ Features

### Core Functionality
- ✅ **Smart Transcript Handling**: Uses YouTube's built-in transcripts when available, falls back to audio download + Whisper transcription
- ✅ **AI-Powered Summaries**: Generates structured, actionable summaries using GPT-3.5-turbo
- ✅ **Full Transcript Access**: View complete transcripts alongside summaries
- ✅ **Multiple Export Options**: Copy to clipboard or download as Markdown files

### Enhanced UI/UX
- 🎨 **Modern Design**: Animated gradient backgrounds, smooth transitions, and professional styling
- 📹 **Video Metadata Display**: Shows thumbnail, title, channel, duration, and view count
- 📋 **One-Click Copy**: Instant clipboard integration with visual feedback
- 📥 **Download Summaries**: Export as formatted Markdown files with metadata
- 🎯 **Card-Based Layout**: Beautiful, organized interface with proper visual hierarchy
- ⚡ **Smooth Animations**: Fade-in effects, slide transitions, and hover states
- 📱 **Fully Responsive**: Optimized for desktop, tablet, and mobile devices
- 🔄 **Real-Time Updates**: Clear progress indicators and status messages

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key (with available credits)
- FFmpeg (required for audio processing)

### Installation

1. **Clone the repository:**
```bash
git clone git@github.com:Monzurulcom/youtube-summarizer.git
cd youtube-summarizer
```

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Install FFmpeg:**

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

4. **Set up your OpenAI API key:**
```bash
echo "OPENAI_API_KEY=your-actual-api-key-here" > .env
```

Replace `your-actual-api-key-here` with your OpenAI API key from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

### Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🎬 How to Use

### Step 1: Enter YouTube URL
- Copy any YouTube video URL
- Paste it in the input field
- Or click the **📋 Paste** button to auto-paste from clipboard

### Step 2: Summarize
- Click the **✨ Summarize Video** button
- Watch the progress:
  - 📹 Fetching video information...
  - 🔍 Checking for transcript...
  - 🤖 Generating summary...

### Step 3: View Results
You'll see:
- **Video Card**: Thumbnail, title, channel, duration, views
- **Success Banner**: Confirmation message
- **Summary**: Structured, actionable summary with:
  - 📋 Executive Summary
  - 💡 Key Takeaways
  - ✅ Actions
  - 📊 Claims & Numbers
  - ⚠️ Risks/What's Missing
  - ⭐ Best Segment

### Step 4: Export (Optional)
- **📋 Copy Summary**: Click to copy to clipboard
- **📥 Download Summary**: Click to save as Markdown file
- **📄 View Full Transcript**: Expand to see complete transcript

## 🔧 How It Works

1. **Extract Video ID** from YouTube URL
2. **Fetch Video Metadata** - Get title, thumbnail, channel, and duration
3. **Try YouTube Transcript API** - Fast if transcript exists
4. **Fallback to Whisper** - Downloads audio and transcribes if no transcript
5. **Summarize with GPT-3.5** - Generates structured, actionable summary
6. **Display & Export** - View, copy, or download your summary

## 💰 Cost Estimate (OpenAI API)

- **Whisper API**: ~$0.006 per minute of audio
- **GPT-3.5-turbo**: ~$0.0005-0.002 per summary
- **Example**: 10-minute video = ~$0.06-0.07 total

Very affordable for personal use!

## 🎨 UI Features & Design

### Visual Enhancements
- **Modern Color Scheme**: Purple/blue gradients with professional palette
- **Enhanced Typography**: Larger headers, better spacing, improved readability
- **Card-Based Layout**: Video information and summary cards with shadows
- **Smooth Animations**: Fade-in effects, slide transitions, hover states
- **Responsive Design**: Works perfectly on all screen sizes

### New Features (v2.0)
- **Video Metadata Display**: Shows video thumbnail, title, channel, duration, and view count
- **Copy to Clipboard**: One-click button with instant feedback
- **Download Summary**: Export as Markdown files with metadata and timestamps
- **Animated UI**: Smooth transitions and professional animations
- **Session State Management**: Remembers current summary and video title

## 🔧 Troubleshooting

### Common Issues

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

**"Could not copy to clipboard"**
- Click the download button instead
- Or manually select and copy the summary text

**Slow Performance**
- First run may take longer (model loading)
- Long videos (>30 min) take more time
- Check your internet connection

## 📁 Project Structure

```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment file
├── .gitignore         # Git ignore file
└── README.md          # This comprehensive guide
```

## 🎯 Best Practices

### Choose the Right Videos
- Educational content works best
- Interviews and talks are excellent
- Avoid music videos or vlogs without much speech

### Review the Summary
- AI is powerful but not perfect
- Use the transcript for fact-checking
- Combine with your own notes

### Organize Your Summaries
- Download summaries with descriptive names
- Create folders by topic
- Build a searchable knowledge base

## 📊 Performance

- **With Transcript**: ~10-15 seconds total
- **Without Transcript**: ~30-60 seconds (downloads & transcribes audio)
- **Cost per Video**: $0.06-0.08 on average
- **Metadata Fetching**: <1 second typically

## 🔄 Version History

### [2.0.0] - 2025-10-09 - Major UI Overhaul

#### ✨ New Features
- Video metadata display with thumbnail and details
- Copy to clipboard functionality
- Download summary as Markdown files
- Animated UI with smooth transitions
- Enhanced session state management

#### 🎨 Visual Improvements
- Modern gradient design system
- Card-based layout with shadows
- Enhanced typography and spacing
- Smooth animations and hover effects
- Better mobile responsiveness
- Professional color palette

#### 🔧 Technical Enhancements
- New `get_video_metadata()` function
- New `create_download_link()` function
- Enhanced CSS with 500+ lines of styling
- Added `pyperclip` dependency
- Improved error handling

### [1.0.0] - Initial Release
- YouTube transcript extraction
- Whisper API fallback
- GPT-3.5 summarization
- Basic Streamlit UI
- Clipboard paste functionality

## 🚀 Future Enhancements

Potential features for v3.0:
- 🌙 Dark mode toggle
- 📚 Summary history and favorites
- 🎯 Custom summary templates
- 🔄 Batch processing
- 📊 Analytics dashboard
- 🔗 Shareable summary links
- 📱 Mobile app version

## 📚 Example URLs to Try

Try these popular content types:
- **Tech Talks**: Conference presentations, developer talks
- **Educational**: Khan Academy, CrashCourse, TED-Ed
- **Podcasts**: Clips from Joe Rogan, Lex Fridman, Tim Ferriss
- **How-to Videos**: Tutorials, cooking shows, DIY guides
- **Interviews**: Long-form conversations and Q&A sessions

## 💡 Pro Tips

### Quick Workflow
1. Use the Paste button for faster URL input
2. Download summaries to build a personal knowledge base
3. Copy summaries to share insights with colleagues
4. Use on mobile for on-the-go summarization

### Content Selection
- Educational videos work best for detailed summaries
- Interviews provide rich, actionable insights
- Avoid content with minimal speech or heavy music

## 📞 Support & Resources

### Documentation
- **OpenAI API**: [platform.openai.com/docs](https://platform.openai.com/docs)
- **YouTube Downloads**: [yt-dlp documentation](https://github.com/yt-dlp/yt-dlp)
- **Streamlit**: [docs.streamlit.io](https://docs.streamlit.io)

### Getting Help
- Check the troubleshooting section above
- Review error messages for specific guidance
- Ensure all prerequisites are properly installed

## 📄 License

MIT License - Feel free to use and modify for personal use.

## 🤝 Contributing

This project is designed for personal use, but contributions are welcome! Areas for improvement:
- Additional export formats
- Enhanced error handling
- Performance optimizations
- New UI features

---

## 🎉 Ready to Start?

1. **Run the app**: `streamlit run app.py`
2. **Try your first video**: Paste a URL and click Summarize
3. **Explore the features**: Copy, download, view transcript
4. **Build your knowledge base**: Download summaries for future reference

**Happy Summarizing! 🚀**

*Made with ❤️ for efficient learning and content consumption*
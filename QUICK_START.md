# Quick Start Guide 🚀

Get started with the enhanced YouTube Summarizer in under 2 minutes!

## 🎯 Setup (One-time)

### 1. Install Dependencies
```bash
cd "YouTube Summarizer"
pip install -r requirements.txt
```

### 2. Set Up API Key
Create a `.env` file in the project directory:
```bash
echo "OPENAI_API_KEY=your-key-here" > .env
```

Replace `your-key-here` with your actual OpenAI API key from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

### 3. Install FFmpeg (if not already installed)
**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt install ffmpeg
```

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🎬 Using the App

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

---

## 💡 Pro Tips

### Quick Paste
Use the Paste button instead of manually pasting URLs for faster workflow

### Download & Archive
Download summaries to build a personal knowledge base of video insights

### Share Summaries
Copy summaries to share key insights with colleagues or friends

### Mobile Usage
The app works great on mobile devices - same features, responsive design

---

## 🎨 What Makes This Different

### Rich Context
See the video details before processing - know what you're summarizing

### Actionable Summaries
Not just "what was said" - get insights, actions, and analysis

### Multiple Formats
View on screen, copy to clipboard, or download as a file

### Beautiful Design
Enjoy a modern, animated interface that's pleasant to use

---

## ⚡ Performance

- **With Transcript**: ~10-15 seconds total
- **Without Transcript**: ~30-60 seconds (downloads & transcribes audio)
- **Cost per Video**: $0.06-0.08 on average

---

## 🔧 Troubleshooting

### "API key not found"
- Make sure `.env` file exists
- Check that `OPENAI_API_KEY` is set correctly
- Restart the Streamlit app

### "Error downloading audio"
- Install FFmpeg (see setup above)
- Check if video is private or restricted
- Try a different video

### "Could not copy to clipboard"
- Click the download button instead
- Or manually select and copy the summary text

### Slow Performance
- First run may take longer (model loading)
- Long videos (>30 min) take more time
- Check your internet connection

---

## 📚 Example URLs to Try

Try these popular channels:
- Tech talks: YouTube search "tech conference"
- Educational: Khan Academy, CrashCourse
- Podcasts: Clips from Joe Rogan, Lex Fridman
- How-to: Any tutorial video

---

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

---

## 🚀 Next Steps

1. **Run the app**: `streamlit run app.py`
2. **Try your first video**: Paste a URL and click Summarize
3. **Explore the features**: Copy, download, view transcript
4. **Share your experience**: Tell others about it!

---

## 💬 Need Help?

- Check `README.md` for detailed documentation
- Review `UI_IMPROVEMENTS.md` for feature details
- See `CHANGELOG.md` for recent updates

---

**Enjoy summarizing! 🎉**





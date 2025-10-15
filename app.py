import streamlit as st
import os
import tempfile
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import yt_dlp
from openai import OpenAI
from dotenv import load_dotenv
import re
import pyperclip
from datetime import datetime
import base64

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_video_id(url):
    """Extract YouTube video ID from URL"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu.be\/)([^&\n?#]+)',
        r'youtube\.com\/embed\/([^&\n?#]+)',
        r'youtube\.com\/v\/([^&\n?#]+)'
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def get_video_metadata(video_url):
    """Get video metadata including title, thumbnail, duration, and channel"""
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            
            # Format duration
            duration = info.get('duration', 0)
            minutes = duration // 60
            seconds = duration % 60
            duration_str = f"{minutes}:{seconds:02d}"
            
            return {
                'title': info.get('title', 'Unknown Title'),
                'thumbnail': info.get('thumbnail', ''),
                'duration': duration_str,
                'channel': info.get('uploader', 'Unknown Channel'),
                'view_count': info.get('view_count', 0),
                'upload_date': info.get('upload_date', '')
            }
    except Exception as e:
        return None

def create_download_link(summary, video_title):
    """Create a download link for the summary"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"summary_{timestamp}.md"
    
    # Create markdown content
    content = f"# YouTube Video Summary\n\n"
    content += f"**Video:** {video_title}\n"
    content += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    content += "---\n\n"
    content += summary
    
    b64 = base64.b64encode(content.encode()).decode()
    return f'<a href="data:file/txt;base64,{b64}" download="{filename}" style="text-decoration: none;"><button style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); color: white; border: none; border-radius: 8px; padding: 0.5rem 1rem; font-weight: 600; cursor: pointer; width: 100%;">📥 Download Summary</button></a>'

def get_youtube_transcript(video_id):
    """Try to get YouTube transcript"""
    try:
        api = YouTubeTranscriptApi()
        result = api.fetch(video_id)
        transcript = " ".join([snippet.text for snippet in result.snippets])
        return transcript, "transcript"
    except Exception as e:
        return None, None

def download_audio(video_url):
    """Download audio from YouTube video"""
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            audio_file = os.path.join(temp_dir, "audio.mp3")

            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': os.path.join(temp_dir, 'audio'),
                'quiet': True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_url])

            return audio_file
    except Exception as e:
        st.error(f"Error downloading audio: {str(e)}")
        return None

def transcribe_audio(audio_file):
    """Transcribe audio using OpenAI Whisper"""
    try:
        with open(audio_file, "rb") as f:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=f
            )
        return transcript.text
    except Exception as e:
        st.error(f"Error transcribing audio: {str(e)}")
        return None

def summarize_text(text, video_url=""):
    """Summarize text using OpenAI GPT with structured format"""
    try:
        # Estimate video length based on transcript word count
        # Average speaking rate: ~150 words per minute
        word_count = len(text.split())
        estimated_minutes = word_count / 150

        # Adjust detail level and token limit based on video length
        if estimated_minutes < 10:
            detail_instruction = "Keep each section concise with 2-3 points."
            max_tokens = 800
        elif estimated_minutes < 30:
            detail_instruction = "Provide moderate detail with 3-4 points per section."
            max_tokens = 1200
        else:
            detail_instruction = "Provide comprehensive detail with 4-5 points per section. Include more examples and context."
            max_tokens = 1500

        system_prompt = f"""You are an expert at analyzing YouTube video transcripts and creating actionable summaries.
This video is approximately {int(estimated_minutes)} minutes long. {detail_instruction}

Follow this EXACT format with emojis for better readability:

📋 **Executive Summary**
• [Main point 1]
• [Main point 2]
• [Main point 3]
{f"• [Main point 4]" if estimated_minutes >= 30 else ""}

💡 **Key Takeaways**
• [Insight 1] → why it matters
• [Insight 2] → why it matters
• [Insight 3] → why it matters
{f"• [Insight 4] → why it matters" if estimated_minutes >= 30 else ""}

✅ **Actions**
• **Today:** [Immediate action you can take right now]
• **Habit:** [Long-term practice to develop]

📊 **Claims & Numbers**
• [Important statistic or claim with context]
• [Another key data point]
{f"• [Additional data point]" if estimated_minutes >= 30 else ""}

⚠️ **Risks/What's Missing**
• [Potential blind spot or limitation]
• [What wasn't addressed]

⭐ **Best Segment**
• [Most valuable part of the video] — [reason why it's valuable]

Keep it actionable and well-formatted with clear sections."""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Analyze and summarize this video transcript:\n\n{text}"}
            ],
            temperature=0.7,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Error generating summary: {str(e)}")
        return None

# Modern UI Configuration
st.set_page_config(
    page_title="YouTube Summarizer",
    page_icon="▶️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern design
st.markdown("""
<style>
    /* Hide sidebar and deploy button */
    [data-testid="stSidebar"] {
        display: none !important;
    }

    [data-testid="stToolbar"] {
        display: none !important;
    }

    /* Remove default streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .main {
        padding-top: 2rem;
        background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
        min-height: 100vh;
    }

    .block-container {
        max-width: 900px;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    /* Header styling with animation */
    .app-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.6s ease-out;
    }

    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .subtitle {
        text-align: center;
        color: #64748b;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
        animation: fadeIn 0.8s ease-out;
    }

    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }

    /* Video metadata card */
    .video-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        margin: 1.5rem 0;
        border: 1px solid #e2e8f0;
        animation: slideUp 0.5s ease-out;
    }

    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .video-thumbnail {
        width: 100%;
        border-radius: 12px;
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .video-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 0.75rem;
        line-height: 1.4;
    }

    .video-meta {
        display: flex;
        gap: 1.5rem;
        flex-wrap: wrap;
        color: #64748b;
        font-size: 0.9rem;
        margin-top: 0.75rem;
    }

    .video-meta-item {
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }

    /* Column fixes - prevent overflow */
    [data-testid="column"] {
        width: 100% !important;
        min-width: 0 !important;
        max-width: 100% !important;
        overflow: hidden !important;
        flex-shrink: 1 !important;
    }

    .row-widget {
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: hidden !important;
    }

    /* Button styling */
    .stButton {
        width: 100% !important;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.875rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(102, 126, 234, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px rgba(102, 126, 234, 0.4);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    /* Text input styling */
    .stTextInput {
        width: 100% !important;
        max-width: 100% !important;
    }

    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e2e8f0;
        padding: 0.875rem;
        font-size: 1rem;
        width: 100%;
        max-width: 100%;
        box-sizing: border-box;
        transition: all 0.2s ease;
    }

    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }

    /* Status messages */
    .stAlert {
        border-radius: 12px;
        word-wrap: break-word;
        overflow-wrap: break-word;
        max-width: 100%;
        animation: slideIn 0.3s ease-out;
    }

    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateX(-10px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    /* Loading spinner enhancement */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }

    /* Summary section styling */
    .summary-section {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        margin: 2rem 0;
        word-wrap: break-word;
        overflow-wrap: break-word;
        width: 100%;
        max-width: 100%;
        box-sizing: border-box;
        border: 1px solid #e2e8f0;
        animation: slideUp 0.5s ease-out;
    }

    .summary-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 1.5rem;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid #e2e8f0;
    }

    .summary-content {
        font-size: 1rem;
        line-height: 1.8;
        color: #334155;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }

    /* Action buttons container */
    .action-buttons {
        display: flex;
        gap: 1rem;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }

    .copy-button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        cursor: pointer;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(59, 130, 246, 0.3);
    }

    .copy-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(59, 130, 246, 0.4);
    }

    /* Expander fixes */
    [data-testid="stExpander"] {
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: hidden !important;
        background: white;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    .streamlit-expanderHeader {
        border-radius: 12px;
        font-weight: 600;
        color: #475569;
    }

    /* Textarea fixes */
    .stTextArea {
        width: 100% !important;
        max-width: 100% !important;
    }

    .stTextArea textarea {
        width: 100% !important;
        max-width: 100% !important;
        box-sizing: border-box;
        border-radius: 8px;
        border: 1px solid #e2e8f0;
    }

    /* Success message styling */
    .success-banner {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 1rem;
        border-radius: 12px;
        text-align: center;
        font-weight: 600;
        margin: 1rem 0;
        animation: slideIn 0.3s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="app-header">▶️ YouTube Summarizer</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Get AI-powered summaries of any YouTube video instantly</p>', unsafe_allow_html=True)

# Check for API key
if not os.getenv("OPENAI_API_KEY"):
    st.error("⚠️ OpenAI API key not found. Please set OPENAI_API_KEY in your .env file")
    st.stop()

# Session state initialization
if 'video_url' not in st.session_state:
    st.session_state.video_url = ""
if 'paste_clicked' not in st.session_state:
    st.session_state.paste_clicked = False
if 'current_summary' not in st.session_state:
    st.session_state.current_summary = None
if 'current_video_title' not in st.session_state:
    st.session_state.current_video_title = None

# Input section with columns for paste button
col_input, col_paste = st.columns([5, 1])

with col_input:
    video_url = st.text_input(
        "YouTube URL",
        value=st.session_state.video_url,
        placeholder="Paste YouTube URL here...",
        label_visibility="collapsed",
        key="url_input"
    )

with col_paste:
    if st.button("📋 Paste", help="Paste from clipboard"):
        try:
            clipboard_content = pyperclip.paste()
            st.session_state.video_url = clipboard_content
            st.session_state.paste_clicked = True
            st.rerun()
        except Exception as e:
            st.error("Could not access clipboard. Please paste manually.")

# Summarize button
summarize_clicked = st.button("✨ Summarize Video", type="primary", use_container_width=True)

# Process video
if summarize_clicked or st.session_state.paste_clicked:
    st.session_state.paste_clicked = False  # Reset paste flag

    current_url = video_url if video_url else st.session_state.video_url

    if not current_url:
        st.warning("📌 Please enter a YouTube URL")
    else:
        video_id = extract_video_id(current_url)

        if not video_id:
            st.error("❌ Invalid YouTube URL. Please check the URL and try again.")
        else:
            # Create a placeholder for status updates
            status_placeholder = st.empty()

            # Step 0: Get video metadata
            with status_placeholder.container():
                st.info("📹 Fetching video information...")
            
            video_metadata = get_video_metadata(current_url)
            
            # Display video metadata card if available
            if video_metadata:
                status_placeholder.empty()
                
                st.markdown('<div class="video-card">', unsafe_allow_html=True)
                
                # Display thumbnail
                if video_metadata.get('thumbnail'):
                    st.markdown(f'<img src="{video_metadata["thumbnail"]}" class="video-thumbnail" />', unsafe_allow_html=True)
                
                # Display title
                st.markdown(f'<div class="video-title">{video_metadata["title"]}</div>', unsafe_allow_html=True)
                
                # Display metadata
                meta_html = '<div class="video-meta">'
                meta_html += f'<div class="video-meta-item">📺 {video_metadata["channel"]}</div>'
                meta_html += f'<div class="video-meta-item">⏱️ {video_metadata["duration"]}</div>'
                
                if video_metadata.get('view_count'):
                    views = video_metadata['view_count']
                    if views >= 1000000:
                        views_str = f"{views/1000000:.1f}M"
                    elif views >= 1000:
                        views_str = f"{views/1000:.1f}K"
                    else:
                        views_str = str(views)
                    meta_html += f'<div class="video-meta-item">👁️ {views_str} views</div>'
                
                meta_html += '</div>'
                st.markdown(meta_html, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            # Step 1: Try to get transcript
            with status_placeholder.container():
                st.info("🔍 Checking for existing transcript...")

            transcript, method = get_youtube_transcript(video_id)

            # Step 2: If no transcript, download and transcribe
            if not transcript:
                with status_placeholder.container():
                    st.info("❌ No transcript found. Downloading audio...")

                audio_file = download_audio(current_url)

                if audio_file and os.path.exists(audio_file):
                    with status_placeholder.container():
                        st.info("🎤 Transcribing audio with Whisper...")

                    transcript = transcribe_audio(audio_file)
                    method = "whisper"
                else:
                    status_placeholder.empty()
                    st.error("Failed to download audio. Please make sure FFmpeg is installed.")
                    st.stop()

            # Step 3: Summarize
            if transcript:
                with status_placeholder.container():
                    st.info("🤖 Generating summary...")

                summary = summarize_text(transcript)

                if summary:
                    # Clear status messages
                    status_placeholder.empty()
                    
                    # Store in session state
                    st.session_state.current_summary = summary
                    st.session_state.current_video_title = video_metadata['title'] if video_metadata else "YouTube Video"

                    # Display success message
                    st.markdown('<div class="success-banner">✅ Summary generated successfully!</div>', unsafe_allow_html=True)

                    # Display results - Summary is always visible
                    st.markdown("---")

                    # Summary section (always visible, no expander)
                    st.markdown('<div class="summary-section">', unsafe_allow_html=True)
                    st.markdown('<div class="summary-title">📝 Summary</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="summary-content">{summary}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)

                    # Action buttons
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if st.button("📋 Copy Summary", key="copy_summary", use_container_width=True):
                            try:
                                pyperclip.copy(summary)
                                st.success("✅ Copied to clipboard!")
                            except Exception as e:
                                st.error("Could not copy to clipboard. Please copy manually.")
                    
                    with col2:
                        video_title = video_metadata['title'] if video_metadata else "YouTube Video"
                        download_link = create_download_link(summary, video_title)
                        st.markdown(download_link, unsafe_allow_html=True)

                    # Transcript in expander (collapsed by default)
                    with st.expander("📄 View Full Transcript"):
                        st.text_area("Transcript", transcript, height=300, label_visibility="collapsed", disabled=True)
                else:
                    status_placeholder.empty()
                    st.error("Failed to generate summary")
            else:
                status_placeholder.empty()
                st.error("Failed to obtain transcript")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #94a3b8; font-size: 0.9rem; padding: 2rem 0 1rem 0;">
    <p style="margin-bottom: 0.5rem;">Made with ❤️ using Streamlit & OpenAI</p>
    <p style="font-size: 0.8rem; color: #cbd5e1;">
        Fast • Accurate • Privacy-friendly
    </p>
</div>
""", unsafe_allow_html=True)

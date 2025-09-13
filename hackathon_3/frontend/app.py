import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="StudyMate Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="auto"
)

# --- Color Palette & CSS ---
PRIMARY = "#4F8EF7"
ACCENT = "#FFD600"
DARK = "#23272F"
LIGHT = "#F7F9FB"

CUSTOM_CSS = f"""
<style>
body {{ background: {LIGHT}; }}
[data-testid="stAppViewContainer"] {{ background: {LIGHT}; }}
[data-testid="stHeader"] {{ background: {PRIMARY}; color: white; }}
[data-testid="stSidebar"] {{ background: {DARK}; color: white; }}
.stButton>button {{ border-radius: 2em; font-size: 1.1em; padding: 0.7em 2em; transition: 0.2s; }}
.stButton>button:hover {{ background: {ACCENT}; color: {DARK}; transform: scale(1.05); }}
.extras-btn {{ background: linear-gradient(90deg, {PRIMARY}, {ACCENT}); color: {DARK}; border-radius: 2em; font-weight: bold; font-size: 1.2em; box-shadow: 0 2px 12px #0001; transition: 0.2s; }}
.extras-btn:hover {{ background: linear-gradient(90deg, {ACCENT}, {PRIMARY}); color: {PRIMARY}; transform: scale(1.07); }}
.extras-panel {{ background: white; border-radius: 1.5em; box-shadow: 0 4px 32px #0002; padding: 2em; margin-top: 1em; animation: fadeIn 0.5s; }}
@keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(30px); }} to {{ opacity: 1; transform: none; }} }}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --- Tabs ---
tabs = [
    "Home", "Ask PDFs", "Camera OCR", "Flashcards", "Quizzes", "Summaries", "Notes", "References", "Podcast", "Mentor", "✨ Extra Features"
]

selected = option_menu(
    menu_title=None,
    options=tabs,
    icons=["house", "file-earmark-text", "camera", "card-text", "patch-question", "file-earmark-richtext", "journal-text", "bookmark-check", "mic", "person-badge", "stars"],
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": LIGHT},
        "icon": {"color": PRIMARY, "font-size": "1.2em"},
        "nav-link": {"font-size": "1.1em", "margin": "0 0.5em", "border-radius": "1.5em"},
        "nav-link-selected": {"background-color": PRIMARY, "color": "white"},
    }
)

# --- Main Content ---
if selected == "Home":
    st.title("🎓 StudyMate Hub")
    st.write("AI-powered student assistant for smarter, fun, and adaptive learning.")
    st.info("Try the tabs above to explore features!")

elif selected == "Ask PDFs":
    st.header("📄 Ask Questions from PDFs")
    st.write("Upload a PDF and ask any question. (Coming soon)")

elif selected == "Camera OCR":
    st.header("📷 Camera OCR")
    st.write("Capture text from your webcam and ask questions. (Coming soon)")

elif selected == "Flashcards":
    st.header("🃏 Flashcards")
    st.write("Generate and review flashcards from your study material. (Coming soon)")

elif selected == "Quizzes":
    st.header("❓ Quizzes")
    st.write("Take AI-generated quizzes to test your knowledge. (Coming soon)")

elif selected == "Summaries":
    st.header("📝 Summaries")
    st.write("Get concise AI summaries of your chapters. (Coming soon)")

elif selected == "Notes":
    st.header("🗒️ Notes")
    st.write("Take notes with AI auto-complete. (Coming soon)")

elif selected == "References":
    st.header("🔖 References")
    st.write("Generate citations and references. (Coming soon)")

elif selected == "Podcast":
    st.header("🎧 Podcast Story Mode")
    st.write("Turn content into an engaging story and listen in your language. (Coming soon)")

elif selected == "Mentor":
    st.header("👩‍🏫 AI Mentor Personas")
    st.write("Get help from Math Teacher, Science Guru, Coding Mentor, and more. (Coming soon)")

elif selected == "✨ Extra Features":
    st.header("✨ Extra Features")
    if 'show_extras' not in st.session_state:
        st.session_state['show_extras'] = False
    if st.button("✨ Show Advanced & Wow Features", key="extras_btn", help="See all advanced features!", use_container_width=True):
        st.session_state['show_extras'] = not st.session_state['show_extras']
    if st.session_state['show_extras']:
        with stylable_container("extras-panel", css_styles="padding:0;"):
            st.markdown("""
            <div class="extras-panel">
            <ul style="font-size:1.1em;">
                <li>🧑‍🏫 <b>AI Mentor Personas</b> (Math, Science, Coding...)</li>
                <li>🧠 <b>ELI5 Mode</b> (Explain Like I'm 5)</li>
                <li>🏆 <b>Gamified Learning</b> (Points, Badges, Streaks)</li>
                <li>🗺️ <b>Mind-Map Generator</b></li>
                <li>📝 <b>Exam-Prep Mode</b> (Sample Papers)</li>
                <li>⏰ <b>Smart Revision Scheduler</b></li>
                <li>🤝 <b>Real-Time Collaborative Notes</b></li>
                <li>🛤️ <b>Adaptive Learning Path</b></li>
                <li>🔗 <b>Contextual Q&A Link-Back</b></li>
                <li>📊 <b>Concept Visualizer / Diagram Generator</b></li>
                <li>🔥 <b>Daily Challenge & Peer Leaderboard</b></li>
                <li>📴 <b>Offline Mode</b></li>
                <li>🔌 <b>Plug-in System</b></li>
                <li>☁️ <b>One-Click Cloud Deploy</b></li>
            </ul>
            </div>
            """, unsafe_allow_html=True)

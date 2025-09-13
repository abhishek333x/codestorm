import streamlit as st
from streamlit_option_menu import option_menu
import requests
from io import BytesIO

st.set_page_config(page_title="StudyMate Hub", page_icon="📚", layout="wide")

# Custom CSS for modern look and extra features button
st.markdown("""
    <style>
    .main { background-color: #f7f9fa; }
    .stButton>button {
        border-radius: 2em;
        font-size: 1.1em;
        padding: 0.6em 2em;
        background: linear-gradient(90deg, #6a82fb 0%, #fc5c7d 100%);
        color: white; border: none; transition: 0.2s;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #fc5c7d 0%, #6a82fb 100%);
        color: #fff; box-shadow: 0 2px 8px #fc5c7d33;
    }
    .extra-features-btn {
        background: linear-gradient(90deg,#fc5c7d,#6a82fb);
        color: #fff; border-radius: 2em; font-size: 1.2em;
        padding: 0.7em 2.5em; border: none; cursor: pointer;
        transition: box-shadow 0.2s, transform 0.2s;
        box-shadow: 0 2px 8px #6a82fb33;
        margin-bottom: 1em;
    }
    .extra-features-btn:hover {
        box-shadow: 0 4px 16px #fc5c7d55;
        transform: scale(1.04);
    }
    .extra-panel {
        background: linear-gradient(90deg,#fc5c7d11,#6a82fb11);
        border-radius: 2em; padding: 2em; margin-bottom: 2em;
        animation: fadeIn 0.5s;
    }
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    selected = option_menu(
        "StudyMate Hub",
        ["Home", "Ask Content", "Camera OCR", "Flashcards", "Quizzes", "Summaries", "Notes", "References", "Podcast", "Mentor"],
        icons=["house", "file-earmark-text", "camera", "card-text", "patch-question", "file-earmark-richtext", "journal-text", "bookmark-check", "mic", "person-badge"],
        menu_icon="mortarboard", default_index=1,
        styles={
            "container": {"padding": "0!important", "background-color": "#f7f9fa"},
            "icon": {"color": "#fc5c7d", "font-size": "1.2em"},
            "nav-link": {"font-size": "1.1em", "text-align": "left", "margin":"0.2em", "border-radius": "1em"},
            "nav-link-selected": {"background": "linear-gradient(90deg, #6a82fb 0%, #fc5c7d 100%)", "color": "white"},
        }
    )

# --- Extra Features Button & Panel ---
def show_extra_features():
    if "show_extra" not in st.session_state:
        st.session_state.show_extra = False
    if st.button("✨ Extra Features", key="extra-btn", help="Show advanced features", use_container_width=True):
        st.session_state.show_extra = not st.session_state.show_extra
    if st.session_state.show_extra:
        resp = requests.get("http://127.0.0.1:8000/api/extra-features/")
        features = resp.json().get("features", [])
        st.markdown("<div class='extra-panel'>", unsafe_allow_html=True)
        st.markdown("### 🚀 Advanced & Wow Features")
        for f in features:
            st.markdown(f"- {f}")
        st.markdown("</div>", unsafe_allow_html=True)

# --- Main Tabs ---
if selected == "Home":
    st.title("📚 StudyMate Hub")
    st.markdown("""
    Welcome to **StudyMate Hub**! Your all-in-one AI-powered student assistant.  
    Use the sidebar to explore features like PDF Q&A, Flashcards, Quizzes, Summaries, and more.
    """)
    show_extra_features()

elif selected == "Ask Content":
    st.title("📝 Ask Any Content (PDF/Image/Text/Word)")
    with st.form("content_qa_form"):
        file = st.file_uploader("Upload PDF, Image, Text, or Word file", type=["pdf", "jpg", "jpeg", "png", "txt", "docx"])
        question = st.text_input("Type your question")
        submit = st.form_submit_button("Ask")
    if submit and file and question:
        with st.spinner("Processing and getting your answer..."):
            files = {"file": (file.name, file, file.type)}
            data = {"question": question}
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/api/qa/",
                    files=files,
                    data=data,
                    timeout=120
                )
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer returned.")
                    st.success("**Answer:**\n" + answer)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please upload a file and enter a question.")
    show_extra_features()

elif selected == "Camera OCR":
    st.title("📷 Camera OCR")
    img = st.camera_input("Take a picture")
    if img:
        with st.spinner("Extracting text..."):
            files = {"image": ("camera.jpg", img.getvalue(), "image/jpeg")}
            try:
                response = requests.post("http://127.0.0.1:8000/api/ocr/", files=files)
                if response.status_code == 200:
                    text = response.json().get("text", "")
                    st.success("**Extracted Text:**\n" + text)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    show_extra_features()

elif selected == "Flashcards":
    st.title("🃏 Flashcard Generator")
    with st.form("flashcard_form"):
        file = st.file_uploader("Upload file for flashcards", type=["pdf", "jpg", "jpeg", "png", "txt", "docx"])
        text = st.text_area("Or paste text here")
        submit = st.form_submit_button("Generate Flashcards")
    if submit and (file or text):
        with st.spinner("Generating flashcards..."):
            files = {"file": (file.name, file, file.type)} if file else None
            data = {"text": text} if text else {}
            try:
                response = requests.post("http://127.0.0.1:8000/api/flashcards/", files=files, data=data)
                if response.status_code == 200:
                    cards = response.json().get("flashcards", [])
                    for i, card in enumerate(cards, 1):
                        st.info(f"**Flashcard {i}:** {card}")
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please upload a file or enter text.")
    show_extra_features()

elif selected == "Quizzes":
    st.title("❓ Quiz Generator")
    with st.form("quiz_form"):
        file = st.file_uploader("Upload file for quiz", type=["pdf", "jpg", "jpeg", "png", "txt", "docx"])
        text = st.text_area("Or paste text here")
        submit = st.form_submit_button("Generate Quiz")
    if submit and (file or text):
        with st.spinner("Generating quiz..."):
            files = {"file": (file.name, file, file.type)} if file else None
            data = {"text": text} if text else {}
            try:
                response = requests.post("http://127.0.0.1:8000/api/quiz/", files=files, data=data)
                if response.status_code == 200:
                    quiz = response.json().get("quiz", [])
                    for q in quiz:
                        st.info(f"**Q:** {q['question']}\nOptions: {', '.join(q['options'])}\nAnswer: {q['answer']}")
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please upload a file or enter text.")
    show_extra_features()

elif selected == "Summaries":
    st.title("📝 Summarizer")
    with st.form("summary_form"):
        file = st.file_uploader("Upload file for summary", type=["pdf", "jpg", "jpeg", "png", "txt", "docx"])
        text = st.text_area("Or paste text here")
        submit = st.form_submit_button("Summarize")
    if submit and (file or text):
        with st.spinner("Summarizing..."):
            files = {"file": (file.name, file, file.type)} if file else None
            data = {"text": text} if text else {}
            try:
                response = requests.post("http://127.0.0.1:8000/api/summary/", files=files, data=data)
                if response.status_code == 200:
                    summary = response.json().get("summary", "")
                    st.success("**Summary:**\n" + summary)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please upload a file or enter text.")
    show_extra_features()

elif selected == "Notes":
    st.title("📝 Notes")
    with st.form("notes_form"):
        note = st.text_area("Write your note here")
        submit = st.form_submit_button("Save Note")
    if submit and note:
        with st.spinner("Saving note..."):
            try:
                response = requests.post("http://127.0.0.1:8000/api/notes/", data={"note": note})
                if response.status_code == 200:
                    st.success("Note saved!")
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    st.markdown("#### Your Notes")
    try:
        response = requests.get("http://127.0.0.1:8000/api/notes/")
        if response.status_code == 200:
            notes = response.json().get("notes", [])
            for n in notes:
                st.info(n["note"])
    except Exception:
        pass
    show_extra_features()

elif selected == "References":
    st.title("🔗 Reference Generator")
    with st.form("ref_form"):
        file = st.file_uploader("Upload file for references", type=["pdf", "jpg", "jpeg", "png", "txt", "docx"])
        text = st.text_area("Or paste text here")
        submit = st.form_submit_button("Generate References")
    if submit and (file or text):
        with st.spinner("Generating references..."):
            files = {"file": (file.name, file, file.type)} if file else None
            data = {"text": text} if text else {}
            try:
                response = requests.post("http://127.0.0.1:8000/api/references/", files=files, data=data)
                if response.status_code == 200:
                    refs = response.json().get("references", [])
                    for r in refs:
                        st.info(r)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please upload a file or enter text.")
    show_extra_features()

elif selected == "Podcast":
    st.title("🎙️ Podcast Story Mode")
    with st.form("podcast_form"):
        text = st.text_area("Paste content to turn into a story")
        language = st.selectbox("Language", ["en", "hi", "te", "ta"], format_func=lambda x: {"en":"English","hi":"Hindi","te":"Telugu","ta":"Tamil"}[x])
        submit = st.form_submit_button("Generate Podcast")
    if submit and text:
        with st.spinner("Generating podcast..."):
            try:
                response = requests.post("http://127.0.0.1:8000/api/podcast/", data={"text": text, "language": language})
                if response.status_code == 200:
                    audio_url = response.json().get("audio_url", "")
                    st.audio(audio_url)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please enter text.")
    show_extra_features()

elif selected == "Mentor":
    st.title("🧑‍🏫 AI Mentor Personas")
    with st.form("mentor_form"):
        persona = st.selectbox("Choose Mentor Persona", ["Math Teacher", "Science Guru", "Coding Mentor", "default"])
        question = st.text_input("Ask your question")
        submit = st.form_submit_button("Ask Mentor")
    if submit and question:
        with st.spinner("Getting mentor answer..."):
            try:
                response = requests.post("http://127.0.0.1:8000/api/mentor/", data={"question": question, "persona": persona})
                if response.status_code == 200:
                    answer = response.json().get("answer", "")
                    st.success(answer)
                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
    elif submit:
        st.warning("Please enter a question.")
    show_extra_features()

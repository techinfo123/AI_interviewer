import streamlit as st
from streamlit_webrtc import webrtc_streamer

from camera import CameraProcessor
from mic import record_audio
from whisper_transcribe import transcribe
from interviewer import start_interview, continue_after_intro, next_question
from tts import speak

from code_editor import coding_panel
from problems import get_problem
from code_runner import run_code
from evaluator import evaluate


# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Interview Room", layout="wide")
st.title("🎯 AI Interview Room")
st.caption("Real-Time AI Technical Interview Simulator")

# ---------------- CAMERA ----------------
st.subheader("🎥 Live Camera")
webrtc_streamer(
    key="camera",
    video_processor_factory=CameraProcessor,
    media_stream_constraints={"video": True, "audio": False},
)

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = ""

if "ai_question" not in st.session_state:
    st.session_state.ai_question = ""

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

if "stage" not in st.session_state:
    st.session_state.stage = "INTRO"

if "problem" not in st.session_state:
    st.session_state.problem = get_problem()


# ---------------- START INTERVIEW ----------------
candidate_name = st.text_input("Enter your name")

if st.button("🎤 Start Interview") and not st.session_state.interview_started:
    st.session_state.interview_started = True

    question = start_interview(candidate_name)

    st.write("DEBUG AI:", question)   # 🔥 debug

    st.session_state.ai_question = question
    st.session_state.history += f"\nInterviewer: {question}"

    speak(question)   # ✅ FIXED


# ---------------- SHOW AI QUESTION ----------------
if st.session_state.ai_question:
    st.subheader("🧑‍💼 Interviewer")
    st.info(st.session_state.ai_question)


# ---------------- MIC BUTTON ----------------
if st.session_state.interview_started:

    if st.button("🎤 Speak"):
        with st.spinner("Listening..."):
            audio_file = record_audio(duration=6)
            user_text = transcribe(audio_file)

        st.subheader("👤 You said")
        st.success(user_text)

        st.session_state.history += f"\nCandidate: {user_text}"

        with st.spinner("AI is thinking..."):

            if st.session_state.stage == "INTRO":
                ai_reply = continue_after_intro(st.session_state.history)
                st.session_state.stage = "CODING"
            else:
                ai_reply = next_question(st.session_state.history)

        st.write("DEBUG AI:", ai_reply)   # 🔥 debug

        st.session_state.ai_question = ai_reply
        st.session_state.history += f"\nInterviewer: {ai_reply}"

        speak(ai_reply)   # ✅ FIXED


# ---------------- TRANSCRIPT ----------------
if st.session_state.history:
    st.subheader("📝 Interview Transcript")
    st.text_area("Conversation", st.session_state.history, height=250)


# ---------------- CODING ROUND ----------------
st.divider()
st.header("💻 Coding Interview Round")

code, run, submit = coding_panel(st.session_state.problem)

if run:
    output, error = run_code(code)
    if error:
        st.error(error)
    else:
        st.success("Program Output:")
        st.code(output)

if submit:
    output, error = run_code(code)
    feedback = evaluate(st.session_state.problem, code, output)

    st.subheader("🧠 AI Interviewer Feedback")
    st.write(feedback)
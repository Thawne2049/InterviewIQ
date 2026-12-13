
import streamlit as st
import plotly.graph_objects as go

from body_language import analyze_posture
from answer_evaluator import evaluate_answer
from speech_analyzer import transcribe_audio, analyze_speech


# PAGE CONFIGURATION
st.set_page_config(
    page_title="InterviewIQ",
    page_icon="🎯",
    layout="wide"
)


# SESSION STATE
if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "answer_evaluation" not in st.session_state:
    st.session_state.answer_evaluation = None

if "evaluation_question" not in st.session_state:
    st.session_state.evaluation_question = ""


# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: #F8FAFC;
}
[data-testid="stSidebar"] {
    background-color: #161B22;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #A78BFA;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:
    st.title("🎯 InterviewIQ")
    st.caption("AI-Powered Interview Coach")
    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Mock Interview",
            "Speech Analysis",
            "Body Language",
            "Performance Report"
        ]
    )


# DASHBOARD
if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to InterviewIQ</div>',
        unsafe_allow_html=True
    )

    st.write("Your personal AI interview preparation platform.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Interviews Completed", "0")
    col2.metric("Average Score", "0%")
    col3.metric("Practice Hours", "0")

    st.subheader("Your Interview Journey")

    st.info("Start a mock interview to begin analyzing your performance.")


# MOCK INTERVIEW
elif page == "Mock Interview":

    st.title("🎤 Mock Interview")

    role = st.selectbox(
        "Select your interview role",
        [
            "Software Developer",
            "IT Support Executive",
            "General"
        ]
    )

    questions = {
        "Software Developer": [
            "Tell me about yourself.",
            "Explain the difference between Python and Java.",
            "What is Object-Oriented Programming?"
        ],
        "IT Support Executive": [
            "Tell me about yourself.",
            "What is a firewall?",
            "How would you troubleshoot a network connectivity issue?"
        ],
        "General": [
            "Tell me about yourself.",
            "What are your strengths?",
            "Where do you see yourself in five years?"
        ]
    }

    question = st.selectbox(
        "Choose an interview question",
        questions[role]
    )

    st.subheader("Your Question")
    st.info(question)

    st.write("Record your answer below:")

    audio = st.audio_input("Record your interview answer")

    if audio is not None:

        st.audio(audio)

        if st.button("Analyze My Answer", type="primary"):

            with st.spinner("Analyzing your answer..."):

                try:

                    transcript, duration = transcribe_audio(
                        audio.getvalue()
                    )

                    results = analyze_speech(
                        transcript,
                        duration
                    )

                    evaluation = evaluate_answer(
                        question,
                        transcript
                    )

                    st.session_state.transcript = transcript
                    st.session_state.analysis = results
                    st.session_state.answer_evaluation = evaluation
                    st.session_state.evaluation_question = question

                    st.success("Speech and answer analysis completed!")

                except Exception as error:
                    st.error(f"Analysis failed: {error}")


    # SPEECH ANALYSIS RESULTS
    if st.session_state.analysis is not None:

        st.divider()
        st.subheader("🗣️ Your Speech Analysis")

        st.write(st.session_state.transcript)

        results = st.session_state.analysis

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Words", results["word_count"])
        col2.metric("Filler Words", results["filler_count"])

        col3.metric(
            "Speaking Speed",
            f'{results["speaking_speed"]} WPM'
        )

        st.info(results["feedback"])


    # ANSWER QUALITY EVALUATION
    if (
        st.session_state.answer_evaluation is not None
        and st.session_state.evaluation_question == question
    ):

        evaluation = st.session_state.answer_evaluation

        st.divider()
        st.subheader("🤖 AI Answer Evaluation")

        col1, col2 = st.columns(2)

        col1.metric(
            "Answer Quality Score",
            f'{evaluation["score"]}/100'
        )

        col2.metric(
            "Concept Coverage",
            f'{evaluation["coverage"]}%'
        )

        st.subheader("Concepts Identified")

        if evaluation["matched_keywords"]:

            for concept in evaluation["matched_keywords"]:
                st.success(f"✓ {concept.title()}")

        else:
            st.warning("No expected concepts identified.")

        st.subheader("Areas to Improve")

        if evaluation["missing_keywords"]:

            for concept in evaluation["missing_keywords"]:
                st.warning(f"• {concept.title()}")

        else:
            st.success("All expected concepts were identified!")

        st.subheader("AI Feedback")
        st.info(evaluation["feedback"])


# SPEECH ANALYSIS
elif page == "Speech Analysis":

    st.title("🗣️ Speech Analysis")

    st.write(
        "Record your answer in the Mock Interview section "
        "to see its analysis."
    )

    if st.session_state.analysis is not None:

        results = st.session_state.analysis

        st.subheader("Latest Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Words", results["word_count"])
        col2.metric("Fillers", results["filler_count"])
        col3.metric("WPM", results["speaking_speed"])

        st.write("**Transcript:**")
        st.write(st.session_state.transcript)

        st.write("**Speech Feedback:**")
        st.info(results["feedback"])

        if st.session_state.answer_evaluation is not None:

            evaluation = st.session_state.answer_evaluation

            st.divider()
            st.subheader("🤖 Answer Evaluation")

            col1, col2 = st.columns(2)

            col1.metric(
                "Answer Quality Score",
                f'{evaluation["score"]}/100'
            )

            col2.metric(
                "Concept Coverage",
                f'{evaluation["coverage"]}%'
            )

            st.write("**Identified Concepts:**")

            for concept in evaluation["matched_keywords"]:
                st.success(concept.title())

            st.write("**Areas to Improve:**")

            for concept in evaluation["missing_keywords"]:
                st.warning(concept.title())

            st.write("**Evaluation Feedback:**")
            st.info(evaluation["feedback"])

    else:
        st.info("No speech analysis available yet.")


# BODY LANGUAGE
elif page == "Body Language":

    st.title("Face Detection")

    st.write("Capture an image to detect your face.")

    camera_image = st.camera_input("Capture your face")

    if camera_image is not None:

        if st.button("Analyze My Face", type="primary"):

            with st.spinner("Detecting your face..."):

                try:

                    annotated_image, feedback = analyze_posture(
                        camera_image.getvalue()
                    )

                    st.success("Face analysis completed!")

                    st.subheader("Face Detection Result")

                    st.image(
                        annotated_image,
                        caption="Detected Face",
                        use_container_width=True
                    )

                    st.subheader("Detection Feedback")

                    for message in feedback:
                        st.info(message)

                except Exception as error:
                    st.error(f"Face detection failed: {error}")


# PERFORMANCE REPORT
elif page == "Performance Report":

    st.title("📊 Performance Report")

    st.info(
        "Detailed interview reports will be implemented later."
    )

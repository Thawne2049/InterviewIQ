
import streamlit as st
import plotly.graph_objects as go
import random

from body_language import analyze_posture
from answer_evaluator import evaluate_answer
from speech_analyzer import transcribe_audio, analyze_speech
from report_generator import generate_report

# PAGE CONFIGURATION
st.set_page_config(
    page_title="InterviewIQ",
    page_icon="🎯",
    layout="wide"
)


# SESSION STATE
defaults = {
    "analysis": None,
    "transcript": "",
    "answer_evaluation": None,
    "evaluation_question": "",
    "interview_active": False,
    "interview_completed": False,
    "interview_role": "",
    "interview_questions": [],
    "question_index": 0,
    "session_results": [],
    "current_result": None,
    "session_id": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# QUESTION BANK
QUESTION_BANK = {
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

    completed_answers = st.session_state.session_results

    average_score = (
        round(sum(r["score"] for r in completed_answers) /
              len(completed_answers))
        if completed_answers else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Answers Completed", len(completed_answers))
    col2.metric("Average Answer Score", f"{average_score}%")
    col3.metric(
        "Questions Remaining",
        max(
            0,
            len(st.session_state.interview_questions)
            - st.session_state.question_index
        ) if st.session_state.interview_active else 0
    )

    st.subheader("Your Interview Journey")

    if completed_answers:
        st.success("You have started building your interview performance history!")
    else:
        st.info("Start a mock interview to begin analyzing your performance.")

    st.subheader("Features")

    col1, col2 = st.columns(2)

    with col1:
        st.write("🎤 Speech Analysis")
        st.write("🤖 AI Answer Evaluation")

    with col2:
        st.write("📷 Face Detection")
        st.write("📊 Performance Tracking")


# MOCK INTERVIEW
elif page == "Mock Interview":

    st.title("🎤 Mock Interview")

    # START INTERVIEW
    if not st.session_state.interview_active and not st.session_state.interview_completed:

        st.subheader("Configure Your Interview")

        role = st.selectbox(
            "Select your interview role",
            list(QUESTION_BANK.keys())
        )

        number_of_questions = st.slider(
            "Number of questions",
            min_value=1,
            max_value=len(QUESTION_BANK[role]),
            value=len(QUESTION_BANK[role])
        )

        if st.button("Start Interview", type="primary"):

            st.session_state.interview_role = role

            st.session_state.interview_questions = random.sample(
                QUESTION_BANK[role],
                number_of_questions
            )

            st.session_state.question_index = 0
            st.session_state.session_results = []
            st.session_state.current_result = None
            st.session_state.interview_active = True
            st.session_state.interview_completed = False
            st.session_state.session_id += 1

            st.session_state.analysis = None
            st.session_state.transcript = ""
            st.session_state.answer_evaluation = None

            st.rerun()


    # ACTIVE INTERVIEW
    if st.session_state.interview_active:

        questions = st.session_state.interview_questions
        index = st.session_state.question_index

        total_questions = len(questions)

        st.subheader(st.session_state.interview_role)

        st.progress(
            (index + 1) / total_questions,
            text=f"Question {index + 1} of {total_questions}"
        )

        question = questions[index]

        st.subheader("Your Interview Question")
        st.info(question)

        if st.session_state.current_result is None:

            audio = st.audio_input(
                "Record your answer",
                key=f"audio_{st.session_state.session_id}_{index}"
            )

            if audio is not None:

                if st.button("Analyze My Answer", type="primary"):

                    with st.spinner("Analyzing your answer..."):

                        try:

                            transcript, duration = transcribe_audio(
                                audio.getvalue()
                            )

                            speech = analyze_speech(
                                transcript,
                                duration
                            )

                            evaluation = evaluate_answer(
                                question,
                                transcript
                            )

                            result = {
                                "question": question,
                                "transcript": transcript,
                                "score": evaluation["score"],
                                "coverage": evaluation["coverage"],
                                "word_count": speech["word_count"],
                                "filler_count": speech["filler_count"],
                                "speaking_speed": speech["speaking_speed"],
                                "speech_feedback": speech["feedback"],
                                "evaluation_feedback": evaluation["feedback"],
                                "matched_keywords": evaluation["matched_keywords"],
                                "missing_keywords": evaluation["missing_keywords"]
                            }

                            st.session_state.current_result = result
                            st.session_state.analysis = speech
                            st.session_state.transcript = transcript
                            st.session_state.answer_evaluation = evaluation
                            st.session_state.evaluation_question = question

                            st.rerun()

                        except Exception as error:
                            st.error(f"Analysis failed: {error}")


        # CURRENT ANSWER RESULTS
        else:

            result = st.session_state.current_result

            st.success("Answer analyzed successfully!")

            st.subheader("Speech Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric("Words", result["word_count"])
            col2.metric("Filler Words", result["filler_count"])
            col3.metric("Speaking Speed", f'{result["speaking_speed"]} WPM')

            st.write("**Your Transcript:**")
            st.write(result["transcript"])

            st.subheader("AI Answer Evaluation")

            col1, col2 = st.columns(2)

            col1.metric("Answer Score", f'{result["score"]}/100')
            col2.metric("Concept Coverage", f'{result["coverage"]}%')

            st.write("**Identified Concepts**")

            for concept in result["matched_keywords"]:
                st.success(concept.title())

            st.write("**Areas to Improve**")

            for concept in result["missing_keywords"]:
                st.warning(concept.title())

            st.info(result["evaluation_feedback"])
            st.caption(result["speech_feedback"])

            if st.button("Next Question", type="primary"):

                st.session_state.session_results.append(result)

                st.session_state.current_result = None
                st.session_state.question_index += 1

                if st.session_state.question_index >= total_questions:
                    st.session_state.interview_active = False
                    st.session_state.interview_completed = True

                st.rerun()

        if st.button("End Interview"):

            if st.session_state.current_result is not None:
                st.session_state.session_results.append(
                    st.session_state.current_result
                )

            st.session_state.current_result = None
            st.session_state.interview_active = False
            st.session_state.interview_completed = True

            st.rerun()


    # COMPLETED INTERVIEW
    if st.session_state.interview_completed:

        st.divider()
        st.subheader("🏆 Interview Completed!")

        results = st.session_state.session_results

        if results:

            average_score = round(
                sum(r["score"] for r in results) / len(results)
            )

            average_speed = round(
                sum(r["speaking_speed"] for r in results) / len(results)
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Questions Answered", len(results))
            col2.metric("Average Score", f"{average_score}/100")
            col3.metric("Average Speaking Speed", f"{average_speed} WPM")

            st.subheader("Your Answer Results")

            for i, result in enumerate(results):

                with st.expander(
                    f"Question {i + 1}: {result['question']}"
                ):

                    st.write("**Your Answer:**")
                    st.write(result["transcript"])

                    st.metric(
                        "Answer Score",
                        f"{result['score']}/100"
                    )

                    st.write(result["evaluation_feedback"])

        else:
            st.warning("No answers were recorded in this interview.")

        if st.button("Start New Interview", type="primary"):

            st.session_state.interview_completed = False
            st.session_state.interview_active = False
            st.session_state.interview_questions = []
            st.session_state.session_results = []
            st.session_state.question_index = 0
            st.session_state.current_result = None

            st.rerun()


# SPEECH ANALYSIS
elif page == "Speech Analysis":

    st.title("🗣️ Speech Analysis")

    if st.session_state.analysis is not None:

        results = st.session_state.analysis

        col1, col2, col3 = st.columns(3)

        col1.metric("Words", results["word_count"])
        col2.metric("Fillers", results["filler_count"])
        col3.metric("Speaking Speed", f'{results["speaking_speed"]} WPM')

        st.subheader("Transcript")
        st.write(st.session_state.transcript)

        st.info(results["feedback"])

    else:
        st.info("Complete an interview answer to see speech analysis.")


# FACE DETECTION
elif page == "Body Language":

    st.title("📷 Face Detection")

    st.write("Capture an image to detect your face.")

    camera_image = st.camera_input("Capture your face")

    if camera_image is not None:

        if st.button("Analyze My Face", type="primary"):

            with st.spinner("Detecting your face..."):

                try:

                    annotated_image, feedback = analyze_posture(
                        camera_image.getvalue()
                    )

                    st.success("Face detection completed!")

                    st.image(
                        annotated_image,
                        caption="Face Detection Result",
                        use_container_width=True
                    )

                    for message in feedback:
                        st.info(message)

                except Exception as error:
                    st.error(f"Face detection failed: {error}")



# PERFORMANCE REPORT
elif page == "Performance Report":

    st.title("📊 Performance Report")

    results = st.session_state.session_results

    if results:

        scores = [r["score"] for r in results]
        average_score = round(sum(scores) / len(scores))

        st.metric("Average Answer Score", f"{average_score}/100")

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=[f"Question {i + 1}" for i in range(len(scores))],
                y=scores,
                name="Answer Score"
            )
        )

        fig.update_layout(
            title="Interview Answer Performance",
            yaxis_title="Score",
            yaxis_range=[0, 100],
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

        # PDF REPORT DOWNLOAD
        st.divider()
        st.subheader("Download Your Interview Report")

        pdf_data = generate_report(
            results,
            st.session_state.interview_role
        )

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_data,
            file_name="InterviewIQ_Performance_Report.pdf",
            mime="application/pdf",
            type="primary"
        )

    else:
        st.info("Complete an interview to generate your performance report.")

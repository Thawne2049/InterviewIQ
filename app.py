
import streamlit as st
import plotly.graph_objects as go

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="InterviewIQ | AI Mock Interviewer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM STYLING ----------------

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

.subtitle {
    color: #94A3B8;
    font-size: 16px;
}

.metric-card {
    background: #161B22;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #30363D;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🎯 InterviewIQ")
    st.caption("AI-Powered Interview Coach")

    st.divider()

    page = st.radio(
        "Navigation",
        ["Dashboard", "Mock Interview", "Speech Analysis",
         "Body Language", "Performance Report"]
    )

    st.divider()

    st.caption("Version 1.0.0")
    st.caption("Built with Python & AI")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to InterviewIQ</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your personal AI-powered interview preparation platform.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Interviews Completed", "0")

    with col2:
        st.metric("Average Score", "0%")

    with col3:
        st.metric("Practice Hours", "0")

    st.write("")
    st.subheader("Getting Started")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "🎤 **Speech Analysis**\n\n"
            "Analyze your speaking speed, filler words and answers."
        )

    with col2:
        st.info(
            "🧍 **Body Language Analysis**\n\n"
            "Evaluate observable posture and body alignment."
        )

    st.write("")
    st.subheader("Interview Performance")

    chart = go.Figure(
        data=[
            go.Bar(
                x=["Speech", "Posture", "Answer Quality"],
                y=[0, 0, 0]
            )
        ]
    )

    chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0E1117",
        plot_bgcolor="#161B22",
        font_color="#FFFFFF",
        yaxis_range=[0, 100],
        height=350
    )

    st.plotly_chart(chart, use_container_width=True)

# ---------------- OTHER PAGES ----------------

elif page == "Mock Interview":
    st.title("🎤 Mock Interview")
    st.write("Your interview workspace will be developed here.")

elif page == "Speech Analysis":
    st.title("🗣️ Speech Analysis")
    st.write("Speech recognition and speaking metrics will appear here.")

elif page == "Body Language":
    st.title("🧍 Body Language Analysis")
    st.write("Camera-based posture analysis will appear here.")

elif page == "Performance Report":
    st.title("📊 Performance Report")
    st.write("Your interview reports will appear here.")

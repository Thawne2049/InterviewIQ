# InterviewIQ – AI Mock Interviewer

**InterviewIQ** is a Python-based AI mock interview application that helps users practise job interviews, analyse their spoken answers, receive feedback, and review their performance through a dashboard and downloadable PDF report.

## Features

- **Mock Interviews:** Practise role-based interviews for Software Developer, IT Support Executive, and General roles.
- **Speech-to-Text:** Convert recorded interview answers into text using Faster-Whisper.
- **Speech Analysis:** Analyse word count, filler words, speaking speed, and provide speaking feedback.
- **Answer Evaluation:** Evaluate answers against question-specific keyword rubrics and generate improvement suggestions.
- **Face Detection:** Detect faces using OpenCV and MediaPipe.
- **Performance Dashboard:** View interview scores and performance charts.
- **PDF Reports:** Download a report containing interview performance results.

## Technology Stack

- Python 3.11
- Streamlit
- Faster-Whisper
- OpenCV
- MediaPipe
- NumPy
- Pandas
- Plotly
- Pillow
- ReportLab

## Project Structure

```text
InterviewIQ/
│
├── app.py
├── speech_analyzer.py
├── body_language.py
├── answer_evaluator.py
├── report_generator.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Thawne2049/InterviewIQ.git
cd InterviewIQ
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. Select an interview category.
2. Start a mock interview.
3. Record your answers using your microphone.
4. Let the application transcribe and analyse your responses.
5. Review your scores and feedback.
6. Complete the interview and view your performance dashboard.
7. Download your PDF performance report.

## Evaluation Approach

InterviewIQ uses question-specific keyword rubrics to estimate answer relevance and concept coverage. Speech analysis measures speaking speed and filler words. These are rule-based evaluation methods, not a full semantic AI assessment.

Face detection identifies faces in captured images; it does not determine emotions or reliably measure interview confidence.

## Future Enhancements

- Semantic AI-based answer evaluation.
- Expanded interview question bank.
- Persistent interview history.
- Advanced facial and behavioural analysis.

## Author

**Ali Sayyed**

MCA Student | Computer Science Graduate

GitHub: https://github.com/Thawne2049/InterviewIQ

---

*InterviewIQ – Practise smarter. Communicate better. Interview confidently.*
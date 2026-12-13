
import re


# Question-specific evaluation rubrics
QUESTION_RUBRICS = {
    "Tell me about yourself.": {
        "background": ["education", "degree", "graduate", "student"],
        "skills": ["skills", "programming", "technical", "communication"],
        "experience": ["experience", "internship", "work", "job"],
        "projects": ["project", "developed", "built", "created"],
        "career goals": ["career", "goal", "aspire", "future"],
    },

    "Explain the difference between Python and Java.": {
        "typing": ["dynamic", "static", "typing"],
        "syntax": ["syntax", "indentation", "brackets"],
        "execution": ["interpreted", "compiled", "virtual machine", "bytecode"],
        "performance": ["performance", "speed", "faster"],
        "usage": ["automation", "web development", "enterprise", "applications"],
    },

    "What is Object-Oriented Programming?": {
        "classes and objects": ["class", "object"],
        "encapsulation": ["encapsulation", "data hiding"],
        "inheritance": ["inheritance", "parent class", "child class"],
        "polymorphism": ["polymorphism", "multiple forms", "overriding"],
        "abstraction": ["abstraction", "abstract"],
    },

    "What is a firewall?": {
        "network security": ["network security", "security"],
        "traffic monitoring": ["traffic", "monitor", "filter"],
        "rules": ["rules", "policy", "policies"],
        "access control": ["access", "block", "allow", "unauthorized"],
        "protection": ["protect", "threat", "attack", "malicious"],
    },

    "How would you troubleshoot a network connectivity issue?": {
        "check connection": ["cable", "wifi", "physical connection"],
        "check configuration": ["ip address", "ipconfig", "configuration"],
        "test connectivity": ["ping", "gateway", "connectivity"],
        "check network equipment": ["router", "switch", "modem"],
        "identify the cause": ["troubleshoot", "diagnose", "isolate", "identify"],
    },

    "What are your strengths?": {
        "strengths": ["strength", "strengths", "ability"],
        "communication": ["communication", "teamwork"],
        "problem solving": ["problem solving", "analytical"],
        "adaptability": ["adaptable", "adaptability", "learning"],
        "examples": ["example", "demonstrated", "experience"],
    },

    "Where do you see yourself in five years?": {
        "career growth": ["career", "growth", "progress"],
        "skills development": ["skills", "learning", "knowledge"],
        "professional goals": ["goals", "responsibility", "leadership"],
        "company contribution": ["company", "organization", "contribute"],
        "long term vision": ["future", "long term", "five years"],
    },
}


def evaluate_answer(question, transcript):

    if not transcript or not transcript.strip():
        return {
            "score": 0,
            "relevance": 0,
            "coverage": 0,
            "word_count": 0,
            "matched_keywords": [],
            "missing_keywords": [],
            "feedback": "No answer was detected. Please record your answer."
        }

    answer = transcript.lower()
    words = re.findall(r"\b[\w']+\b", answer)
    word_count = len(words)

    rubric = QUESTION_RUBRICS.get(question)

    if rubric is None:
        return {
            "score": 0,
            "relevance": 0,
            "coverage": 0,
            "word_count": word_count,
            "matched_keywords": [],
            "missing_keywords": [],
            "feedback": "A question-specific evaluation rubric is not available yet."
        }

    matched_keywords = []
    missing_keywords = []

    for concept, keywords in rubric.items():

        found = any(
            re.search(
                r"\b" + re.escape(keyword) + r"\b",
                answer
            )
            for keyword in keywords
        )

        if found:
            matched_keywords.append(concept)
        else:
            missing_keywords.append(concept)

    total_concepts = len(rubric)

    coverage = round(
        (len(matched_keywords) / total_concepts) * 100
    )

    # Estimate answer depth based on word count
    target_words = 60

    depth_score = min(
        word_count / target_words,
        1
    ) * 30

    # Overall score: 70% concept coverage, 30% answer depth
    score = round(
        (coverage * 0.70) + depth_score
    )

    feedback = []

    if score >= 80:
        feedback.append(
            "Good answer! You covered several important concepts."
        )
    elif score >= 60:
        feedback.append(
            "Decent answer. Add more relevant details to improve it."
        )
    elif score >= 40:
        feedback.append(
            "Your answer needs improvement. Cover more important concepts."
        )
    else:
        feedback.append(
            "Your answer needs more relevant information and explanation."
        )

    if word_count < 30:
        feedback.append(
            "Your answer is quite short. Try explaining your points further."
        )

    if missing_keywords:
        feedback.append(
            "Consider discussing: " + ", ".join(missing_keywords) + "."
        )

    if not matched_keywords:
        feedback.append(
            "Very few expected concepts were detected. Review the question."
        )

    return {
        "score": score,
        "relevance": coverage,
        "coverage": coverage,
        "word_count": word_count,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "feedback": " ".join(feedback)
    }

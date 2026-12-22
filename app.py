
%%writefile app.py

import streamlit as st

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Study Assistant")
st.write("Your personal AI-powered learning companion!")

menu = st.sidebar.selectbox(
    "Choose a Feature",
    [
        "Home",
        "AI Chatbot",
        "Notes Generator",
        "Quiz Generator",
        "Topic Summarizer",
        "Study Planner"
    ]
)

# HOME
if menu == "Home":

    st.header("Welcome to AI Study Assistant")
    st.write("Learn smarter and improve your knowledge.")

    st.info("Select a feature from the sidebar.")

# AI CHATBOT
elif menu == "AI Chatbot":

    st.header("AI Study Chatbot")

    question = st.text_input("Ask your study question")

    if st.button("Get Answer"):
        if question:
            st.info(
                "Your question: " + question
            )
            st.warning(
                "Connect Gemini API to generate live AI answers."
            )

# NOTES GENERATOR
elif menu == "Notes Generator":

    st.header("AI Notes Generator")

    topic = st.text_input("Enter your topic")

    if st.button("Generate Notes"):
        if topic:
            st.write("Study Notes: " + topic)
            st.write(
                "Write an introduction, definition, "
                "important concepts, examples and conclusion."
            )

# QUIZ GENERATOR
elif menu == "Quiz Generator":

    st.header("AI Quiz Generator")

    topic = st.text_input("Enter quiz topic")

    if st.button("Create Quiz"):
        st.write("Quiz Topic:", topic)
        st.write("1. What is the meaning of AI?")
        st.write("A. Artificial Intelligence")
        st.write("B. Automatic Internet")
        st.write("C. Applied Information")

# TOPIC SUMMARIZER
elif menu == "Topic Summarizer":

    st.header("AI Topic Summarizer")

    text = st.text_area("Enter your study material")

    if st.button("Summarize"):
        sentences = text.split(".")
        summary = ". ".join(sentences[:3])
        st.success(summary)

# STUDY PLANNER
elif menu == "Study Planner":

    st.header("AI Study Planner")

    subjects = st.text_area(
        "Enter subjects separated by commas"
    )

    hours = st.number_input(
        "Available study hours",
        min_value=1,
        max_value=24,
        value=4
    )

    if st.button("Create Timetable"):

        subject_list = [
            s.strip() for s in subjects.split(",")
            if s.strip()
        ]

        if subject_list:

            time = hours / len(subject_list)

            for subject in subject_list:
                st.write(
                    f"📚 {subject}: {time:.1f} hours"
                )

            st.success("Study timetable created!")

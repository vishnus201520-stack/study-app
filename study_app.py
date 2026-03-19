import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="Free AI Study Assistant", layout="wide")

st.title("🤖 Free AI Study Assistant")
st.write("No API needed 🚀 Works offline")

# -------- EXTRACT TEXT --------
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# -------- SMART SUMMARY --------
def smart_summary(text):
    sentences = text.split(".")
    important = sentences[:7]  # take first important lines
    return ". ".join(important)

# -------- QUESTION ANSWER --------
def answer_question(text, question):
    text = text.lower()
    question = question.lower()

    if question in text:
        return "✅ Answer found in document!"
    
    # simple keyword search
    for line in text.split("."):
        if any(word in line for word in question.split()):
            return "📌 " + line.strip()
    
    return "❌ Answer not found clearly, try another question."

# -------- UI --------
uploaded_file = st.file_uploader("📄 Upload PDF", type="pdf")

if uploaded_file:
    text = extract_text(uploaded_file)

    st.subheader("✨ Summary")
    if st.button("Generate Summary"):
        st.success(smart_summary(text))

    st.subheader("💬 Ask Questions")
    question = st.text_input("Type your question")

    if question:
        st.info(answer_question(text, question))
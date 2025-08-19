from urllib import response
import streamlit as st
from PIL import Image
import google.generativeai as genai
import base64
import io
import os
from dotenv import load_dotenv


# --- Gemini Setup ---
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


# --- Streamlit UI ---
st.set_page_config(page_title="MCQ Evaluator", layout="centered")
st.title("🧠 MCQ Answer Sheet Evaluator (Gemini Vision)")

# --- Subject Selection ---
subject = st.selectbox("📚 Select Subject", ["Science", "Math", "English", "Social Studies", "General Knowledge"])

# --- Image Upload ---
uploaded_file = st.file_uploader("📤 Upload your MCQ answer sheet image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="🖼️ Uploaded Sheet", use_column_width=True)

    if st.button("🔍 Evaluate Sheet"):
        with st.spinner(f"Analyzing {subject} sheet with Gemini..."):
            # --- Dynamic Prompt ---

            prompt = f"""You are a knowledgeable teacher evaluating a student's multiple-choice answer sheet in the subject of **{subject}**. Each question has four options (A, B, C, D), and the student selects their answer by placing a tick mark (✓), check, or circle directly on or near the chosen option.
Your task is to:
1. Detect which option is selected for each question based on the tick mark or circle placement.
2. Compare the selected option with the correct answer provided.
3. Summarize the result with:
   - Question number
   - Question text
   - Selected option
   - Correct answer
   - Whether the answer is correct or incorrect
4. At the end, provide:
   - Total number of questions
   - Number of correct answers
   - Number of incorrect answers
   - Final score and percentage
Assume each question carries 1 mark. Ignore any answer keys printed below the questions—only evaluate based on the student's markings.
If markings are ambiguous, note them clearly in the summary."""

            # model = genai.GenerativeModel('gemini-pro-vision')

            try:
               
                model = genai.GenerativeModel('gemini-2.5-pro')
                response = model.generate_content([prompt, image], stream=False)
                print(response)
                print(response.text)

                if response is None or not hasattr(response, "text") or not response.text:
                    st.error("❌ No response received from Gemini. Please try again.")
                else:
                    # --- Visual Table ---
                    st.subheader("📝 Evaluation Summary")
                    st.markdown(response.text)

            except Exception as e:
                st.error("❌ Failed to parse Gemini response. Please check the image or try again.")
                st.text(getattr(response, "text", str(response)))   



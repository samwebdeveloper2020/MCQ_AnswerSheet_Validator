🧠 MCQ Answer Sheet Evaluator (LLM + Vision)
This project is a Streamlit-based web application that uses a vision-enabled Large Language Model (LLM) to automatically evaluate multiple-choice question (MCQ) answer sheets. Designed for educators, edtech platforms, and assessment automation, the app allows users to upload scanned or photographed answer sheets and receive instant scoring, feedback, and visual breakdowns—without relying on traditional OCR or manual correction.

✨ Key Features
Subject-Aware Evaluation: Select from subjects like Science, Math, English, etc. The LLM adapts its reasoning based on domain knowledge.

Vision-Based Understanding: Uses Gemini Pro Vision to read and interpret the entire sheet—including questions, options, and selected answers.

LLM-Powered Correction: Automatically determines the correct answers using its own knowledge, compares them with student responses, and assigns marks.

Interactive UI: Upload images, select subjects, and view results with color-coded feedback and score summaries.

No Answer Key Required: The model evaluates based on its understanding of the subject matter—ideal for dynamic or unsupervised assessments.

🛠️ Tech Stack
Frontend: Streamlit

Backend Logic: Python

LLM Integration: Gemini 1.5 Pro Vision (via Google Generative AI SDK)

Image Handling: Pillow

Visualization: Streamlit components with dynamic styling

🚀 Use Cases
Automated exam correction for schools and coaching centers

Rapid evaluation of mock tests and practice sheets

Edtech platforms offering instant feedback to learners

Teacher-assist tools for reducing manual grading workload

📦 How to Run
Clone the repo

Install dependencies: pip install -r requirements.txt

Set your Gemini API key: export GOOGLE_API_KEY=your-key

Run the app: streamlit run app.py

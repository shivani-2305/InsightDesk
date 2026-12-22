import streamlit as st
import google.generativeai as genai
import PyPDF2
import pandas as pd
import os
from dotenv import load_dotenv
load_dotenv()

# Page Setup
st.set_page_config(page_title="InsightDesk - AI Data Assistant", page_icon="📄")
st.title("📄 InsightDesk - AI Data Assistant")
st.write("Upload PDF / CSV / TXT file, ask question, get answer only from that file.")

# API Key
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")
if not api_key:
    api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-3.5-flash-lite")
else:
    st.warning("Please enter Gemini API Key in sidebar")
    st.stop()

# File Upload - PDF + CSV + TXT
uploaded_file = st.file_uploader("Upload File", type=["pdf", "csv", "txt"])

document_text = ""

if uploaded_file:
    file_name = uploaded_file.name

    # 1. PDF
    if file_name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                document_text += text + "\n"
        st.success("PDF Loaded Successfully!")

    # 2. CSV - new
    elif file_name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        st.success(f"CSV Loaded! {len(df)} rows, {len(df.columns)} columns")
        st.write("Preview:")
        st.dataframe(df.head(10))
        # CSV to text converting
        document_text = df.to_string(index=False)
        # Columns  adding
        document_text = f"Columns: {', '.join(df.columns)}\n\n" + document_text

    # 3. TXT
    elif file_name.endswith(".txt"):
        document_text = uploaded_file.read().decode("utf-8")
        st.success("TXT Loaded Successfully!")

    # Question Input
    if document_text:
        st.info("File ready! Ippudu question adugu.")
        question = st.text_input("Ask your question:")

        if st.button("Get Answer") and question:
            with st.spinner("Thinking..."):
                prompt = f"""
                You are InsightDesk, a helpful AI Data Assistant.
                Answer ONLY from the document data given below.
                If answer is not in document, say "This information is not in the uploaded file."

                Document Data:
                {document_text[:12000]}

                User Question: {question}

                Give simple, clear answer in easy language.
                """
                response = model.generate_content(prompt)
                st.subheader("Answer:")
                st.write(response.text)
else:
    st.info("Please upload a PDF, CSV or TXT file to start.")
        
                
    
        

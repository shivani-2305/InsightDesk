import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader


genai.configure(api_key="AQ.Ab8RN6Jca5YRsaXVUPQydcA2Xpqpzq0ORe2fyR-Y5k82mktdIA")
model = genai.GenerativeModel("gemini-3.5-flash-lite")

st.set_page_config(page_title="InsightDesk AI", page_icon="📄")
st.title("📄 InsightDesk AI - With Source Page")
st.write("PDF upload chey, question adugu, AI Page Number tho saha answer isthundi!")

uploaded_file = st.file_uploader("PDF Upload Chey", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    pages_text = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages_text.append(f"[PAGE {i+1}]\n{text}")
    
    full_text = "\n\n".join(pages_text)
    st.success(f"PDF Ready! Total Pages: {len(reader.pages)}")

    question = st.text_input("Nee Question Adugu:")

    if question:
        with st.spinner("Searching..."):
            prompt = f"""
            You are a helpful assistant. Answer ONLY from the PDF text below.
            If answer is not in PDF, say "This info is not available in pdf".
            
            IMPORTANT: At the end of your answer, you MUST mention the Source Page Number like this:
            Source: Page X
            
            PDF Text:
            {full_text[:15000]}

            Question: {question}
            """
            response = model.generate_content(prompt)
            st.write("### Answer:")
            st.write(response.text)
        
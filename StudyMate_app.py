import streamlit as st
from helpers.utils import answer_question, summarize_text
from helpers.pdf_handler import process_pdf
from helpers.summarizer import summarize_pdf_text

def main():
    st.set_page_config(page_title="Generative Assistant", layout="wide")
    
    menu = ["Home", "PDF QA", "Summarizer"]
    choice = st.sidebar.selectbox("Main Menu", menu)

    if choice == "Home":
        st.title("📚 Generative Assistant")
        st.write("Welcome to StudyMate! Select a menu option from the sidebar to get started.")
        st.write("- Ask questions from PDFs")
        st.write("- Summarize PDFs or text")
        st.write("- Generative AI assistant for study help")

    elif choice == "PDF QA":
        st.title("📝 PDF Question Answering")
        pdf_file = st.file_uploader("Upload your PDF", type=["pdf"])
        if pdf_file:
            with st.spinner("Processing PDF..."):
                pdf_text = process_pdf(pdf_file)
                st.success("PDF processed successfully!")
            question = st.text_input("Ask a question about your PDF:")
            if question:
                with st.spinner("Generating answer..."):
                    answer = answer_question(pdf_text, question)
                    st.write("**Answer:**")
                    st.info(answer)

    elif choice == "Summarizer":
        st.title("🗒️ Summarizer")
        pdf_file = st.file_uploader("Upload PDF to summarize", type=["pdf"])
        text_input = st.text_area("Or paste text to summarize:")
        if pdf_file or text_input:
            with st.spinner("Summarizing..."):
                if pdf_file:
                    pdf_text = process_pdf(pdf_file)
                    summary = summarize_pdf_text(pdf_text)
                else:
                    summary = summarize_pdf_text(text_input)
                st.write("**Summary:**")
                st.success(summary)

if __name__ == "__main__":
    main()


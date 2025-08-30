def answer_question(pdf_text, question):
    lines = pdf_text.split("\n")
    for line in lines:
        if any(word.lower() in line.lower() for word in question.split()):
            return line
    return "Sorry, I could not find an answer in the PDF."

def summarize_text(text):
    lines = text.split("\n")
    return "\n".join(lines[:3])

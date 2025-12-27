import streamlit as st
import os
import zipfile
import re
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_google_genai import ChatGoogleGenerativeAI

# =========================
# ENV SETUP
# =========================
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("gemini")

# =========================
# STREAMLIT CONFIG
# =========================
st.set_page_config(page_title="Resume Portfolio Generator", page_icon="🤖")
st.title("Resume → Portfolio Website Generator")

# =========================
# HELPERS
# =========================
def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


def extract_between(text, start, end):
    try:
        if end:
            return text.split(start)[1].split(end)[0].strip()
        else:
            return text.split(start)[1].strip()
    except IndexError:
        return ""


def clean_code(code: str) -> str:
    # Remove markdown blocks
    code = re.sub(r"```.*?```", "", code, flags=re.DOTALL)

    # Remove JS comments accidentally injected
    code = re.sub(r"//.*", "", code)

    # Remove copyright lines
    code = re.sub(r"©.*?reserved\.", "", code, flags=re.IGNORECASE)

    # Remove section labels if echoed
    for tag in ["---HTML---", "---CSS---", "---JS---"]:
        code = code.replace(tag, "")

    return code.strip()

# =========================
# UI
# =========================
uploaded_pdf = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

if uploaded_pdf:
    resume_text = extract_text_from_pdf(uploaded_pdf)
    st.success("Resume uploaded successfully")

    if st.button("Generate Portfolio Website"):
        system_prompt = """
You are an expert web developer and UI/UX designer and an animation specialist. so include some animations in the website.Desgin website in modren trends.
Create a website with any desgins in you like but make it look professional and eye catching.

CRITICAL RULES (MANDATORY):
- Output ONLY raw code
- NO markdown, NO ``` blocks
- NO explanations, NO comments, NO copyright text
- DO NOT mix languages
- HTML section → HTML ONLY
- CSS section → CSS ONLY
- JS section → JavaScript ONLY

STRICT FORMAT (DO NOT BREAK):
---HTML---
<raw html code>
---CSS---
<raw css code>
---JS---
<raw javascript code>
"""

        user_prompt = f"""
Resume Content:
{resume_text}

Create a professional personal portfolio website.
"""

        messages = [
            ("system", system_prompt),
            ("user", user_prompt)
        ]

        model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
        response = model.invoke(messages)

        html_code = clean_code(
            extract_between(response.content, "---HTML---", "---CSS---")
        )

        css_code = clean_code(
            extract_between(response.content, "---CSS---", "---JS---")
        )

        js_code = clean_code(
            extract_between(response.content, "---JS---", "")
        )

        if not html_code or not css_code:
            st.error("AI output malformed. Please try again.")
            st.stop()

        # =========================
        # FILE WRITE
        # =========================
        with open("index.html", "w", encoding="utf-8") as f:
            f.write(html_code)

        with open("style.css", "w", encoding="utf-8") as f:
            f.write(css_code)

        with open("script.js", "w", encoding="utf-8") as f:
            f.write(js_code)

        # =========================
        # ZIP CREATION
        # =========================
        with zipfile.ZipFile("portfolio_website.zip", "w") as zipf:
            zipf.write("index.html")
            zipf.write("style.css")
            zipf.write("script.js")

        st.success("Portfolio website generated successfully!")

        with open("portfolio_website.zip", "rb") as file:
            st.download_button(
                "Download Portfolio Website",
                data=file,
                file_name="portfolio_website.zip",
                mime="application/zip"
            )

else:
    st.info("Please upload a resume PDF to continue.")

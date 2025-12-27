# AI-Generated Portfolio Website from Resume

🚀 **End-to-End AI Application** that automatically generates a professional, multi-section portfolio website from a resume (PDF or DOCX) using Large Language Models.

This project demonstrates a complete AI pipeline — from document parsing and prompt engineering to website code generation and deployment-ready output.

---

## 📌 Overview

Creating a personal portfolio website typically requires:
- Web development skills (HTML, CSS, JavaScript)
- Design knowledge
- Manual formatting of resume content

This project eliminates those barriers by allowing users to **upload a resume and instantly receive a fully functional portfolio website**.

**Resume → AI Processing → Website Code → Downloadable ZIP**

---

## 🎯 Problem Statement

Many professionals lack the time or technical expertise to build a personal portfolio website.

**Objective:**  
Develop an AI-powered system that converts a resume into a complete, professional portfolio website automatically.

---

## 💡 Solution

The system uses a **two-stage LLM pipeline** integrated with a Streamlit web application:

1. **Resume Parsing** – Extracts structured text from PDF/DOCX  
2. **Prompt Engineering (LLM #1)** – Converts resume content into a website specification  
3. **Code Generation (LLM #2)** – Generates production-ready HTML, CSS, and JavaScript  
4. **Live Preview** – Displays the website inside the app  
5. **ZIP Export** – Allows users to download the complete website source code  

---

## 🏗 System Architecture

### Components

- **Streamlit UI**
- **Resume Extractor**
  - `PyPDF2` for PDF files
  - `python-docx` for DOCX files
- **LLM #1** – Resume → Structured website prompt
- **LLM #2** – Prompt → Website source code
- **HTML Preview Engine**
- **ZIP Packaging Module**

### Advantages

- ✅ Fully automated end-to-end pipeline  
- ✅ Supports PDF and DOCX resumes  
- ✅ Customizable website structure and styling  
- ✅ Generates deployment-ready website files  

---

## 🛠 Tech Stack

| Layer | Tools / Libraries |
|-----|------------------|
| UI | Streamlit |
| Document Parsing | PyPDF2, python-docx |
| LLM Integration | OpenAI API / Google API / Anthropic API |
| Backend Logic | Python |
| File Packaging | zipfile |
| Website Preview | Streamlit HTML Components |

---

## 🔄 Workflow

### Step 1: Resume Upload
User uploads a resume (PDF or DOCX) via Streamlit.

### Step 2: Resume Text Extraction
- PDF → PyPDF2  
- DOCX → python-docx  

### Step 3: Prompt Generation (LLM #1)
Extracts structured information such as:
- Name
- Skills
- Experience
- Projects
- Education
- Achievements
- Preferred design style

### Step 4: Website Code Generation (LLM #2)
Generates:
- `index.html`
- `style.css`
- `script.js`

### Step 5: Live Preview
Website is rendered directly within the Streamlit app.

### Step 6: Download ZIP
All generated files are bundled and downloaded as a ZIP.

---

## 📂 Output Structure

```text
portfolio-website/
│
├── index.html   # Website structure
├── style.css    # Styling and theme
├── script.js    # Interactivity
└── assets/      # (optional) images or icons

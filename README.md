# 🧭 POLICY NAV: AI-Powered Public Policy Navigator

This project is a **multi-modal AI chatbot**, developed as part of the **Infosys Springboard Internship** program.  
It’s designed to make complex public policy documents **accessible and conversational**.

The application allows users to **upload images of documents**, extract the text using **Optical Character Recognition (OCR)**, and **ask contextual questions** that are answered by a **locally-run Large Language Model (LLM)**.

---

## 🚀 Features

### 🗨️ Interactive Chat UI
A responsive and polished **Streamlit** user interface with:
- Complete conversation history  
- Search functionality  
- Custom CSS styling for a modern AI chat feel

### 🤖 Local AI Integration
- Powered by **Google’s Gemma model**
- Runs **locally via Ollama**
- Ensures **100% data privacy** and **offline capability**

### 🧠 OCR Functionality
- Upload **JPG** or **PNG** document images  
- Uses **Tesseract OCR engine** to extract and analyze text

### 💬 Contextual Conversations
- The AI understands and answers **follow-up questions**
- Robust **context-handling system** maintains conversation flow

### 🎨 Custom Front-End
- UI fully customized using **CSS**  
- Mimics the design of top-tier modern AI chat interfaces

---

## ⚙️ How to Run This Project

### 🧩 Prerequisites

Make sure you have the following installed:

- **[Ollama](https://ollama.com/)** — Local LLM runner  
- **[Tesseract OCR](https://github.com/tesseract-ocr/tesseract)** — Add it to your system PATH  
- **Python 3.8+** — Recommended version

---

### 🛠️ Setup

Clone the repository:

```bash
git clone [https://github.com/Venuu07/policy-nav-chatbot.git](https://github.com/Venuu07/policy-nav-chatbot.git)

```
Navigate to the project directory:

```bash
cd policy-nav-chatbot
```

Create a virtual environment and activate it (for Windows):

```bash
python -m venv venv
.\venv\Scripts\activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```


Pull the necessary Ollama model:

```bash
pip install -r requirements.txt
```

---

## Running the App


Ensure the Ollama application is running in the background (check your system tray for the icon).

Run the Streamlit app from your terminal:

```bash
streamlit run app.py
```

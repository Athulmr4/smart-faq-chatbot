# 🤖 Smart FAQ Chatbot (College Website)

An AI-powered chatbot that answers user questions based on the content of a college website.
This project uses **Retrieval-Augmented Generation (RAG)** with a **Large Language Model (LLM)** to provide accurate and context-aware responses.

---

## 📌 Overview

College websites contain a large amount of information such as faculty details, courses, administration, etc.
Finding specific information manually can be time-consuming.

This project solves that problem by building a **chatbot interface** where users can:

* Enter a college website URL
* Ask questions in natural language
* Receive accurate answers based on website content

---

## 🚀 Features

* 🌐 Website-based question answering
* 💬 ChatGPT-style conversational interface
* 🧠 Context-aware responses using RAG
* ⚡ Fast inference using Groq API
* 📄 Automatic content extraction from webpages
* 🔍 Semantic search using vector embeddings
* 🗑 Clear chat functionality

---

## 🏗️ System Architecture

User Question
↓
Website Content Extraction (BeautifulSoup)
↓
Text Chunking
↓
Embeddings (Hugging Face Model)
↓
FAISS Vector Database
↓
Relevant Context Retrieval
↓
LLM (Groq API)
↓
Generated Answer

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit** – User Interface
* **LangChain** – Text processing & pipeline
* **FAISS** – Vector database for similarity search
* **Hugging Face Embeddings** – Text vectorization
* **Groq API** – Large Language Model inference
* **BeautifulSoup** – Web scraping

---

## 🧠 Key Concepts

* **LLM (Large Language Model):** Generates human-like responses
* **RAG (Retrieval-Augmented Generation):** Combines retrieval + generation
* **Embeddings:** Converts text into numerical vectors
* **Vector Search:** Finds relevant content using similarity
* **Prompt Engineering:** Guides model responses

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/smart-faq-chatbot.git
cd smart-faq-chatbot
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Setup environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

### 4️⃣ Run the application

```bash
streamlit run app.py
```

---

## 💡 How It Works

1. User enters a **college website URL**
2. The system extracts webpage content using BeautifulSoup
3. Text is split into smaller chunks
4. Each chunk is converted into embeddings
5. Stored in FAISS vector database
6. User asks a question
7. Relevant chunks are retrieved
8. LLM generates an answer based on context

---

## 💬 Example Usage

**Input:**

```
Who is the principal of the college?
```

**Output:**

```
The principal of the college is Dr. XYZ.
```

---

## 📸 User Interface

* Chat-based interface similar to ChatGPT
* Displays conversation history
* Sidebar for entering website URL
* Clear chat option

---

## ✅ Advantages

* Fast and interactive
* Reduces manual searching
* Provides accurate context-based answers
* Easy to use interface
* Scalable to other domains

---

## ⚠️ Limitations

* Works best with **static web content**
* May not capture **JavaScript-rendered content**
* Limited to the provided webpage
* Accuracy depends on website content

---

## 🔮 Future Enhancements

* Multi-page website crawling
* Support dynamic content using Selenium/Playwright
* Voice-based interaction
* Deployment on cloud platforms
* Chat history storage

---

## 🧪 Project Structure

```bash
smart-faq-chatbot/
│── app.py
│── requirements.txt
│── README.md
│── .env (not uploaded)
```

---

## 🔐 Security Note

* API keys are stored securely using `.env`
* `.env` file is excluded via `.gitignore`

---

## 🎓 Conclusion

This project demonstrates how **AI + RAG + Web Scraping** can be combined to build an intelligent chatbot that improves access to information on college websites.

---

## 🙌 Acknowledgements

* Groq API
* LangChain
* Hugging Face
* Streamlit

---

## 📬 Contact

For any queries or suggestions, feel free to reach out.

---

⭐ If you found this project useful, consider giving it a star!

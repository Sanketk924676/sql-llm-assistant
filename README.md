# 🧠 SQL LLM Assistant (Text-to-SQL with Gemini)

## 🚀 Overview

This project is an **AI-powered Text-to-SQL system** that converts natural language queries into SQL commands using **Google Gemini (LLM)** and retrieves results from a **SQLite database**.

It also includes **semantic similarity analysis** using Sentence Transformers for understanding relationships between sentences.

---

## ✨ Features

* 💬 Convert natural language → SQL queries
* 🤖 Powered by Google Gemini (LLM)
* 🗄 Query execution on SQLite database
* 📊 Real-time results display using Streamlit
* 🧠 Sentence similarity using embeddings (Sentence Transformers)

---

## 🧠 How It Works

### 🔹 Text-to-SQL Flow

1. User enters a question (e.g., *"Show all Data Engineers"*)
2. Gemini converts it into SQL query
3. Query is executed on SQLite database
4. Results are displayed in the UI

### 🔹 Semantic Similarity Flow

1. Sentences are converted into embeddings
2. Cosine similarity is calculated
3. Similarity scores indicate semantic closeness

---

## 🛠 Tech Stack

* Python
* Streamlit
* Google Generative AI (Gemini Pro)
* SQLite
* Sentence Transformers
* PyTorch

---

## 📂 Project Structure

```
SQL_LLM/
│── app.py
│── database.py
│── employee.db
│── README.md
│── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Sanketk924676/sql-llm-assistant.git
cd sql-llm-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API Key

Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

### 4. Run the Application

```bash
streamlit run app.py
```

---

## 🗄 Database Schema

**Table: EMPLOYEE**

| Column      | Type    |
| ----------- | ------- |
| EMP_NAME    | VARCHAR |
| EMP_ID      | VARCHAR |
| DESIGNATION | VARCHAR |
| EMP_AGE     | INT     |

---

## 📌 Example Queries

* "How many employees are there?"
* "Show all Data Engineers"
* "List employees above age 30"

---

## 📊 Example Output

```
('Aditya', 'XY014', 'Data Engineer', 35)
('Akshay', 'XY013', 'Data Scientist', 32)
```

---

## ⚠️ Known Issues

* Minor typos in cosine similarity function (can be fixed)
* No validation for incorrect SQL queries
* Limited database schema

---

## 🔥 Future Improvements

* Add support for complex SQL queries (JOIN, GROUP BY)
* Improve prompt engineering for better accuracy
* Add UI enhancements
* Deploy as web application
* Add database selection feature

---

## 👨‍💻 Author

**Sanket Kerannavar**
🔗 GitHub: https://github.com/Sanketk924676

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

# 📊 AI Powered EDA Report Generator

An intelligent Exploratory Data Analysis (EDA) application built with **Python**, **Streamlit**, and **Large Language Models (LLMs)** that automates dataset analysis and generates human-readable insights.

🚀 **Live Demo:** *https://ai-powered-eda-report-generator-wugpsksxryrr6gjhvmq8pv.streamlit.app/*

---

## ✨ Features

- 📁 Upload CSV and Excel datasets
- 🧹 Data Overview
- 📊 Comprehensive Exploratory Data Analysis
- 🔍 Missing value analysis
- 📉 Correlation analysis
- 📋 Statistical summary
- 🤖 AI-generated insights and recommendations using LLMs
- 📝 Download AI-generated EDA report in Markdown format
- ⚡ Fast, intuitive, and user-friendly Streamlit interface

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| UI | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| AI | Google Gemini |
| File Handling | OpenPyXL |
| Environment | Python-dotenv |

---

## 📂 Project Structure

```
ai-powered-eda-report-generator/
│
├── data/
│   └── titanic.csv
│
├── output/
│   ├── plots/
│   ├── summary.json
│   ├── EDA_Report.md
│   └── eda_report.txt
│
├── app.py
├── streamlit_app.py
├── ai_report.py
├── config.py
├── eda.py
├── utils.py
│
├── requirements.txt
├── runtime.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/BhanuPShahi/ai-powered-eda-report-generator.git
```

Move into the project directory

```bash
cd ai-powered-eda-report-generator
```

Create a virtual environment

```bash
python -m venv myenv
```

Activate the virtual environment

### Windows

```bash
myenv\Scripts\activate
```

### Linux / macOS

```bash
source myenv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run streamlit_app.py
```

---

## 📊 Workflow

```
Upload Dataset
        │
        ▼
Data Validation
        │
        ▼
Preprocessing
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Visualizations
        │
        ▼
LLM-based Insight Generation
        │
        ▼
Markdown Report Generation
```

---


## 🤝 Contributing

Contributions, feature requests, and suggestions are welcome.

Feel free to fork the repository and submit a Pull Request.

---

## 👨‍💻 Author

**Bhanu Shahi**

GitHub: https://github.com/BhanuPShahi
---

⭐ If you found this project useful, consider giving it a star.

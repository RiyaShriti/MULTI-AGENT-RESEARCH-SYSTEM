\# 🔎 Multi-Agent Research System



An AI-powered research system that searches the web, extracts relevant information, generates a structured research report, and evaluates the report using an AI critic.



\## ✨ Features



\- 🔍 Web search using Tavily

\- 📚 Webpage content extraction using BeautifulSoup

\- ✍️ AI-powered research report generation using Google Gemini

\- 🧐 AI critic for evaluating generated reports

\- 🖥️ Interactive Streamlit interface

\- 📥 Download generated reports as Markdown

\- 🔐 API keys stored securely using environment variables



\## 🏗️ Architecture



```text

User

&#x20; │

&#x20; ▼

Streamlit UI

&#x20; │

&#x20; ▼

Tavily Web Search

&#x20; │

&#x20; ▼

Webpage Scraper

&#x20; │

&#x20; ▼

Gemini Writer

&#x20; │

&#x20; ▼

Gemini Critic

&#x20; │

&#x20; ▼

Final Research Report


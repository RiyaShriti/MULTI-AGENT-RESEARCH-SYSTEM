\## Multi-Agent Research System

An AI-powered research system that searches the web, extracts relevant information, generates a structured research report, and evaluates the report using an AI critic.



\## Features



\- Web search using Tavily

\- Webpage content extraction using BeautifulSoup

\- AI-powered research report generation using Google Gemini

\- AI critic for evaluating generated reports

\- Interactive Streamlit interface

\- Download generated reports as Markdown

\- API keys stored securely using environment variables



\## Architecture



```text

User

&#x20; |

&#x20; v

Streamlit UI

&#x20; |

&#x20; v

Tavily Web Search

&#x20; |

&#x20; v

Webpage Scraper

&#x20; |

&#x20; v

Gemini Writer

&#x20; |

&#x20; v

Gemini Critic

&#x20; |

&#x20; v

Final Research Report

```

## Tech Stack



\- Python

\- Streamlit

\- LangChain

\- LangGraph

\- Google Gemini

\- Tavily

\- BeautifulSoup

\- Requests

\- python-dotenv



\## Project Highlights



\- Multi-agent AI research workflow

\- Real-time web search using Tavily

\- Automated webpage content extraction

\- AI-generated structured research reports

\- AI-based report evaluation and scoring

\- Interactive Streamlit user interface

\- Markdown report download





\## Project Structure



```text

multi-agent-research-system/

|

├── app.py              # Streamlit user interface

├── agents.py           # AI agents and Gemini chains

├── pipeline.py         # Main research workflow

├── tools.py            # Web search and scraping tools

├── requirements.txt    # Project dependencies

├── .gitignore          # Files excluded from Git

└── README.md           # Project documentation

```



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/RiyaShriti/MULTI-AGENT-RESEARCH-SYSTEM.git

cd MULTI-AGENT-RESEARCH-SYSTEM

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the virtual environment



For Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



````markdown

\## API Keys



This project requires API keys for Google Gemini and Tavily.



Create a `.env` file in the project root directory:



```env

GOOGLE\_API\_KEY=your\_google\_api\_key

TAVILY\_API\_KEY=your\_tavily\_api\_key







\## Run the Application



Start the Streamlit application using:



```bash

python -m streamlit run app.py

```



After running the command, Streamlit will display a local URL in the terminal.



Open the URL in your web browser to access the application.



Usually:



```text

http://localhost:8501

```





\## How It Works



\### 1. Search Agent



The Search Agent uses Tavily to search the web for recent and relevant information about the user's research topic.



\### 2. Reader Agent



The Reader Agent selects a relevant URL from the search results and extracts webpage content using Requests and BeautifulSoup.



\### 3. Writer



The Writer uses Google Gemini to combine the gathered research and generate a structured research report containing:



\- Introduction

\- Key Findings

\- Conclusion

\- Sources



\### 4. Critic



The Critic uses Google Gemini to evaluate the generated report and provides:



\- Score

\- Strengths

\- Areas for Improvement

\- One-line Verdict





\## Example Research Topics



You can use the system to research topics such as:



```text

Impact of AI on healthcare

Quantum computing and cybersecurity

Impact of war on stock markets

Future of renewable energy

Impact of artificial intelligence on education

```



\## Current Limitations



\- Some websites may block automated scraping.

\- Gemini API usage is subject to API quotas and rate limits.

\- Research quality depends on the sources returned by the search engine.

\- JavaScript-heavy websites may not be fully accessible using the current scraper.

\- The system currently processes the research workflow sequentially.



\## Future Improvements



\- Add automatic fallback when a webpage blocks scraping.

\- Improve source validation and reliability.

\- Add parallel research agents for faster processing.

\- Improve citation and source handling.

\- Add research history and saved reports.

\- Add PDF report generation.

\- Add advanced fact-checking capabilities.

\- Support additional LLM providers.

\- Improve the Streamlit interface and user experience.



\## Author



\*\*Riya Shriti\*\*



B.Tech CSE - AI/ML



Interested in Artificial Intelligence, Machine Learning, and Software Development.




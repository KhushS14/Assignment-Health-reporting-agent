PS Project Health Reporting Agent

An AI-powered automation system that checks multi-workbook project health, normalizes data errors, and synthesizes monthly executive portfolio summaries.


Project Architecture

1. Data Ingestion: Python scripts use Pandas and openpyxl to open raw Excel files directly and extract key metrics and commentary text.
2. Error Normalization: Programmatic rules scrub out Smartsheet and Excel system errors like UNPARSEABLE, preventing code failures.
3. Health Assessment: Cleaned project inputs stream into the Groq API running the Llama 3.3 70B model to dynamically evaluate and output strict JSON health summaries.
4. Executive Synthesis: A consolidation engine matches weekly project outputs against each other to identify cross-project thematic risks and generate an executive slide deck.


File Structure

d:\health-agent\
├── agent.py               Core script to clean data and generate individual project RAG statuses
├── synthesizer.py         Script to aggregate project data into an executive presentation layout
├── methodology.md         The standardized PMO rules and definitions for project tracking
├── README.md              System overview and operation guide
└── data\                  Folder containing raw source project workbooks
    ├── S2P Project.xlsx
    └── Project Plan B.xlsx


Prerequisites

Make sure you have Python installed on your system. Run this command in your terminal window to install all necessary processing dependencies at once:

python -m pip install pandas groq openpyxl python-dotenv


How to Run the System

Step 1: Set up the API Key
Open agent.py and synthesizer.py. Paste your active free Groq API key into the designated API Key variable slots inside both files:
YOUR_GROQ_API_KEY = "your_actual_key_here"

Step 2: Generate Weekly Health Reports
Run the core analytical agent via the terminal:
python agent.py

This scans the Summary and Comments sheets inside the workbooks, identifies individual health factors, and prints a structured project diagnostic layout directly to your screen.

Step 3: Generate the Monthly Executive Slide Deck
Run the synthesis engine via the terminal:
python synthesizer.py

This takes the project diagnostics, reviews portfolio-wide operational trends, and creates a comprehensive 7-slide presentation complete with speaker notes, saved automatically inside monthly_executive_briefing.md.
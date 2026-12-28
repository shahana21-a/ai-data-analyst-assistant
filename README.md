
# AI Data Analyst Assistant
### Ask Your Data in Plain English

## About the Project

AI Data Analyst Assistant is a data analytics
application designed to help users explore
sales datasets using natural language-based
data analysis.

It uses Python, SQLite, Streamlit and SQL
validation to process and visualize data.

## Features

- CSV Dataset Upload
- Dataset Overview
- SQLite Database Integration
- SQL Query Validation
- Read-Only SQL Execution
- Interactive Data Tables
- Interactive Charts
- SQL Testing with 20 Test Cases

## Tech Stack

- Python
- Streamlit
- SQLite
- Pandas
- Plotly
- SQLGlot
- OpenAI API (Integration Pending)

## Project Structure

ai-data-analyst-assistant/
│
├── data/
├── reports/
├── src/
│   ├── app.py
│   ├── database.py
│   ├── llm.py
│   ├── sql_validator.py
│   └── visualization.py
│
├── tests/
│   └── test_queries.py
│
├── .gitignore
├── README.md
└── requirements.txt

## Testing Results

Total Test Cases: 20
Passed: 20
Failed: 0
SQL Test Accuracy: 100%

Note: This accuracy represents predefined
SQL test cases, not LLM accuracy.

## How to Run

1. Clone the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

python -m streamlit run src/app.py

## Future Enhancements

- LLM Integration
- Natural Language to SQL
- AI-Powered Data Analysis
- Automated AI Testing

## Author

Shahana

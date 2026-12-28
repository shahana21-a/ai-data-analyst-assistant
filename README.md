# AI Data Analyst Assistant

An AI-powered data analysis application that allows users to upload CSV datasets and interact with their data using natural language. The application converts user questions into SQL queries using the Groq API, validates the generated SQL, executes safe queries on an SQLite database, and presents results through tables and interactive visualizations.

## Project Overview

The AI Data Analyst Assistant simplifies data analysis by allowing users to ask questions in plain English instead of writing SQL queries manually.

For example:
- Which product generated the highest sales?
- What are the total sales in Chennai?
- Show monthly sales.

The application generates SQL queries, validates them before execution, and displays the results in an easy-to-understand format.

## Key Features

- **CSV File Upload:** Upload datasets in CSV format.
- **Dataset Overview:** View dataset information, column details, and data previews.
- **Natural Language to SQL:** Convert questions written in plain English into SQL queries using the Groq API.
- **SQL Query Validation:** Validate generated SQL queries using SQLGlot.
- **Secure Query Execution:** Allow only SELECT queries and block potentially destructive operations.
- **SQLite Database:** Store and query uploaded dataset information.
- **Interactive Visualizations:** Display query results using Plotly charts.
- **Data Presentation:** View query results in tabular format.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas |
| Database | SQLite |
| AI Integration | Groq API |
| AI SDK | Groq Python SDK |
| SQL Validation | SQLGlot |
| Data Visualization | Plotly |
| Environment Management | python-dotenv |
| Testing | pytest |

## Project Structure

```text
ai-data-analyst-assistant/
│
├── data/
│   └── sales_data.csv
│
├── reports/
│   ├── 01_dashboard_overview.png
│   ├── 02_ai_sql_generation.png
│   ├── 03_query_results.png
│   ├── 04_data_visualization.png
│   ├── 05_groq_api_test.png
│   ├── 06_sql_security_validation.png
│   ├── 07_testing_summary.png
│   ├── 08_testing_details_part1.png
│   ├── 09_testing_details_part2.png
│   └── 10_testing_details_part3.png
│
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
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shahana21-a/ai-data-analyst-assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd ai-data-analyst-assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API Key

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 7. Run the Application

```bash
python -m streamlit run src/app.py
```

The Streamlit application will open in your browser.

## SQL Security and Validation

SQL queries are validated using SQLGlot before execution.

The validation layer includes:

- Only SELECT statements are permitted.
- DELETE, DROP, and UPDATE statements are rejected.
- Multiple SQL statements are not allowed.
- SELECT INTO operations are blocked.
- Empty and invalid SQL queries are rejected.

This validation helps prevent potentially destructive SQL operations from being executed through the application.

## Testing and Results

The project includes predefined SQL query test cases to evaluate query execution and expected results.

**Testing Summary:**

- Total test cases: 20
- Passed: 20
- Failed: 0
- Predefined SQL test accuracy: 100%

The 100% result represents the predefined SQL test cases only. It does not represent the overall accuracy of AI-generated SQL queries.

SQL security validation was also tested separately using valid SELECT queries and blocked SQL operations.

## Screenshots

The `reports/` folder contains screenshots demonstrating:

1. Dashboard overview and dataset preview.
2. AI-generated SQL queries.
3. SQL query execution results.
4. Interactive data visualizations.
5. Groq API integration testing.
6. SQL security validation.
7. Testing summary.
8. Detailed testing results – Part 1.
9. Detailed testing results – Part 2.
10. Detailed testing results – Part 3.

## Future Enhancements

- Support for additional data formats such as Excel.
- Advanced data visualization options.
- More complex natural-language query handling.
- Downloadable reports and analysis results.
- Improved SQL generation and error handling.

## Author

**Shahana**

B.Tech – Electronics and Communication Engineering

GitHub: [shahana21-a](https://github.com/shahana21-a)

---

*AI Data Analyst Assistant – Making data analysis easier through natural language and AI.*
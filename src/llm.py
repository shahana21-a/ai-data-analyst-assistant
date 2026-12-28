import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)

# Model configuration
MODEL_NAME = "openai/gpt-oss-120b"


def generate_sql(question, table_schema):
    """
    Convert a natural language question into a SQL query.
    """

    system_prompt = f"""
    You are an expert SQL assistant.

    Database table: sales

    Table schema:
    {table_schema}

    Rules:
    1. Generate only valid SQLite SELECT queries.
    2. Never generate INSERT, UPDATE, DELETE or DROP.
    3. Use only the provided table and columns.
    4. Return only SQL code.
    5. Do not include explanations or markdown.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()

import streamlit as st
import pandas as pd
from pathlib import Path
from visualization import display_results
from llm import generate_sql
from database import execute_query, get_table_columns

# Page configuration
st.set_page_config(
    page_title="AI Data Analyst Assistant",
    page_icon="📊",
    layout="wide"
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CSV = BASE_DIR / "data" / "sales_data.csv"

# Application title
st.title("📊 AI Data Analyst Assistant")
st.caption("Ask Your Data in Plain English")

st.markdown("""
Welcome to your AI-powered data analytics assistant.
Upload a CSV dataset and explore your data easily.
""")

# Sidebar
st.sidebar.title("⚙️ Data Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV dataset",
    type=["csv"]
)

# Load dataset
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Dataset uploaded successfully!")

elif DEFAULT_CSV.exists():
    df = pd.read_csv(DEFAULT_CSV)
    st.sidebar.info("Default sales dataset loaded.")

else:
    df = None

# Main dashboard
if df is not None:

    st.subheader("📁 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", len(df))

    with col2:
        st.metric("Total Columns", len(df.columns))

    with col3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    # Dataset preview
    st.subheader("📋 Dataset Preview")
    st.dataframe(df, use_container_width=True)

    # Column information
    st.subheader("🔍 Dataset Information")

    column_info = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(column_info, use_container_width=True)

   
# AI question section
st.subheader("💬 Ask Your Data")

st.write(
    "Ask questions about your dataset using plain English."
)

question = st.text_input(
    "Enter your question",
    placeholder="Example: Which product has the highest sales?"
)
if st.button("Ask AI Assistant"):
    if question.strip():
        try:
            with st.spinner("AI is generating SQL..."):
                columns = get_table_columns()
                table_schema = ", ".join(columns)

                sql_query = generate_sql(question, table_schema)

            st.subheader("Generated SQL")
            st.code(sql_query, language="sql")

            with st.spinner("Executing SQL query..."):
                result = execute_query(sql_query)

            st.success("Query executed successfully!")
            display_results(result)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")

# Manual SQL testing section
st.divider()

st.subheader("🧪 SQL Query Testing")

sql_query = st.text_area(
    "Enter a SQL SELECT query",
    value="SELECT product, SUM(sales) AS total_sales "
          "FROM sales GROUP BY product "
          "ORDER BY total_sales DESC"
)

if st.button("Execute SQL"):

    try:

        from database import execute_query

        result = execute_query(sql_query)

        st.success("Query executed successfully!")

        display_results(result)

    except Exception as e:

        st.error(f"Query execution failed: {e}")


# Footer
st.divider()

st.caption(
    "AI Data Analyst Assistant | "
    "Built with Python, Streamlit and Generative AI"
)

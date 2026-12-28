
import pandas as pd
import plotly.express as px
import streamlit as st


def display_results(df: pd.DataFrame):
    """Display SQL query results as a table and chart."""

    if df.empty:
        st.warning("No results found.")
        return

    st.subheader("📊 Query Results")

    # Display result table
    st.dataframe(
        df,
        use_container_width=True
    )

    # Generate chart when suitable numeric data exists
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(df.columns) >= 2 and numeric_columns:

        st.subheader("📈 Data Visualization")

        category_columns = [
            col for col in df.columns
            if col not in numeric_columns
        ]

        if category_columns:

            category = category_columns[0]
            value = numeric_columns[0]

            chart_type = st.selectbox(
                "Choose chart type",
                ["Bar Chart", "Line Chart", "Pie Chart"]
            )

            if chart_type == "Bar Chart":

                fig = px.bar(
                    df,
                    x=category,
                    y=value,
                    title=f"{value} by {category}"
                )

            elif chart_type == "Line Chart":

                fig = px.line(
                    df,
                    x=category,
                    y=value,
                    markers=True,
                    title=f"{value} by {category}"
                )

            else:

                fig = px.pie(
                    df,
                    names=category,
                    values=value,
                    title=f"{value} distribution"
                )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        st.info(
            "A chart requires at least one category "
            "and one numeric column."
        )

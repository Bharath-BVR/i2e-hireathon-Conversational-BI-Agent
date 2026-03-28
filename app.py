import streamlit as st
import time
from db import load_data
from llm import generate_sql
from charts import create_chart


st.set_page_config(layout="wide")

st.title("Conversational BI Agent using Llama3")

st.write("""
Ask questions in plain English.

Example questions:
• Top 10 products by reorder rate
• Orders by day of week
• Average basket size by department
• Top aisles by sales
""")


# initialize database once
@st.cache_resource
def init_db():
    return load_data()

con = init_db()


# cache SQL results
@st.cache_data
def run_query(sql):
    return con.execute(sql).fetchdf()


# INPUT BOX (important)
question = st.text_input(
    "Enter your business question",
    placeholder="Top 10 products by reorder rate"
)


# EXECUTION
if question:

    start_total = time.time()

    with st.spinner("Generating SQL..."):

        # LLM timing
        start_llm = time.time()
        sql = generate_sql(question)
        end_llm = time.time()

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        st.write(f"LLM time: {round(end_llm-start_llm,2)} sec")


        try:

            # query timing
            start_query = time.time()
            df = run_query(sql)
            end_query = time.time()

            st.subheader("Results")
            st.dataframe(df)

            st.write(f"Query time: {round(end_query-start_query,2)} sec")


            fig = create_chart(df)

            if fig:
                st.subheader("Chart")
                st.pyplot(fig)

        except Exception as e:

            st.error("SQL execution failed")
            st.exception(e)

    end_total = time.time()

    st.write(f"Total time: {round(end_total-start_total,2)} sec")
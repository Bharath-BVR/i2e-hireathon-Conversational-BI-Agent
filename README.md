# Conversational BI Agent

AI-powered analytics system that converts natural language questions into SQL queries and generates insights from structured e-commerce data.

---

## Problem Statement

Business analysts spend hours writing SQL queries and creating dashboards.

This system allows users to ask questions in plain English and receive tables or charts automatically.

Example:
"Top 10 departments by reorder rate"

---

## Architecture

User Question → LLM → SQL Query → DuckDB → Result → Visualization

---

## Tech Stack

LLM: llama3
Database: DuckDB
Backend: Python
UI: Streamlit
Charts: Matplotlib
Data: Instacart Dataset

---

## Setup Instructions

1. clone repo

2. install dependencies

pip install -r requirements.txt

3. add dataset CSV files to /data folder

4. run application

streamlit run app.py

---

## Example Questions

Top 10 products by reorder rate

Most popular departments

Orders by day of week

Average basket size

Most reordered aisles

---

## Key Design Decisions

DuckDB chosen for fast SQL queries on large CSV files

LLM used for converting natural language to SQL

Rule-based chart selection for simplicity

---

## Limitations

LLM may generate inefficient SQL

Chart selection rules are basic

Complex multi-step reasoning may need prompt tuning

---

## Future Improvements

Conversational memory

Better chart recommendation logic

Query caching

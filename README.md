# AI-Powered Business Insights Dashboard

## Project Overview

1. Data Cleaning - Raw CSV sales data is cleaned using Python and pandas (removing duplicates, handling missing values, fixing negative or invalid entries).
2. Database Loading - The cleaned data is loaded into a PostgreSQL database using SQLAlchemy.
3. Dashboard - An interactive Tableau dashboard visualizes sales trends and category performance.
4. AI-Powered Insights (done) - A natural language "Ask AI" feature powered by Google Gemini, available both as a terminal script and as an interactive web app built with Streamlit. Users can type questions in plain English or Bangla (e.g. "which product sold the most?") or ask by voice using their microphone, and get instant answers as a single value, a bar chart, or a table. The generated SQL query is shown on demand behind an expandable "Show SQL Query" section.

## Tech Stack

- Python (pandas, SQLAlchemy)
- PostgreSQL
- Tableau Public
- Google Gemini AI (google-genai) - for natural language to SQL and voice transcription
- Streamlit (for the web app and voice recording)
- python-dotenv (for secure API key management)

## Project Files

- clean_data.py - Cleans the raw sales data
- load_to_database.py - Loads cleaned data into PostgreSQL
- Ask_ai.py - Terminal version of the Ask AI feature
- app.py - Streamlit web app version of the Ask AI feature, with text and voice (Bangla/English) input
- shop_sales_raw.csv - Original raw data
- my_clean_data.csv - Cleaned output data

## How to Run

1. Install dependencies: pip install pandas sqlalchemy psycopg2 python-dotenv google-genai streamlit
2. Run python clean_data.py to clean the raw data
3. Run python load_to_database.py to load data into PostgreSQL
4. Open the Tableau workbook to view the dashboard
5. Run python Ask_ai.py to use the Ask AI feature in the terminal
6. Run streamlit run app.py to use the Ask AI feature as a web app, with text or voice input

## Author

Ayesha Ferdaus Drishty

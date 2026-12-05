# AI-Powered Business Insights Dashboard

An end-to-end data analytics project that cleans raw sales data, loads it into PostgreSQL, visualizes business insights in Tableau, and will soon let users ask questions about the data in plain English using Google Gemini AI.

## Project Overview

1. Data Cleaning - Raw CSV sales data is cleaned using Python and pandas (removing duplicates, handling missing values, fixing negative numbers).
2. Database Loading - The cleaned data is loaded into a PostgreSQL database using SQLAlchemy.
3. Dashboard - An interactive Tableau dashboard visualizes sales trends and category performance.
4. AI-Powered Insights (coming soon) - A natural language Ask AI feature powered by Google Gemini.

## Tech Stack

- Python (pandas, SQLAlchemy)
- PostgreSQL
- Tableau Public
- Google Gemini AI

## Project Files

- clean_data.py - Cleans the raw sales data
- load_to_database.py - Loads cleaned data into PostgreSQL
- shop_sales_raw.csv - Original raw data
- my_clean_data.csv - Cleaned output data

## How to Run

1. Install dependencies: pip install pandas sqlalchemy psycopg2
2. Run python clean_data.py to clean the raw data
3. Run python load_to_database.py to load data into PostgreSQL
4. Open the Tableau workbook to view the dashboard

## Author

Ayesha Ferdaus Drishty
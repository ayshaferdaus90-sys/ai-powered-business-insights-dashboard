import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from google import genai
from google.genai import types
import streamlit as st

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

engine = create_engine("postgresql://ayeshaferdausdrishty@localhost:5432/ayeshaferdausdrishty")

def get_schema():
    query = """
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_name = 'shop_sales'
    """
    return pd.read_sql(query, engine)

def ask_question(question):
    schema_df = get_schema()
    schema_text = "\n".join([f"{row['column_name']} ({row['data_type']})" for _, row in schema_df.iterrows()])

    prompt = f"""
You are an assistant that converts natural language questions into PostgreSQL SQL queries.

Table name: shop_sales
Columns:
{schema_text}

Question: {question}

Return only the SQL query. No explanation, no markdown formatting, no code blocks.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    sql_query = response.text.strip()
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    result_df = pd.read_sql(sql_query, engine)
    return sql_query, result_df

def transcribe_audio(audio_bytes):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav"),
            "Transcribe this audio into plain text, in whichever language is spoken (Bangla or English). Return only the transcribed text, nothing else."
        ]
    )
    return response.text.strip()

st.set_page_config(page_title="Ask AI - Business Insights", page_icon="🤖")

st.title("🤖 Ask AI - Business Insights")
st.write("Ask any question about your sales data in plain English or Bangla — by typing or by voice.")

if "question_text" not in st.session_state:
    st.session_state.question_text = ""

audio_value = st.audio_input("🎤 Or record your question")

if audio_value is not None:
    with st.spinner("Listening..."):
        audio_bytes = audio_value.read()
        st.session_state.question_text = transcribe_audio(audio_bytes)

question = st.text_input("Your question:", key="question_text")

if st.button("Ask") and question:
    with st.spinner("Thinking..."):
        try:
            sql_query, result_df = ask_question(question)

            st.subheader("Result")

            if result_df.shape == (1, 1):
                value = result_df.iloc[0, 0]
                st.metric(label="Answer", value=value)
            elif result_df.shape[1] == 2 and result_df.shape[0] > 1:
                st.bar_chart(result_df.set_index(result_df.columns[0]))
                st.dataframe(result_df)
            else:
                st.dataframe(result_df)

            with st.expander("🔍 Show SQL Query"):
                st.code(sql_query, language="sql")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3 
import google.generativeai as genai

#Configure API KEY
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-pro')

#function to get gemini response
def get_gemini_response(prompt,question):
    response=model.generate_content([prompt,question])
    parts=response.candidates[0].content.parts
    text=' '.join(part.text for part in parts)
    return text
#Function to querry database
def read_sql_query(sql,db):
    connection=sqlite3.connect(db)
    cursor=connection.cursor()
    cursor.execute(sql)
    rows=cursor.fetchall()
    connection.commit()
    connection.close()
    for row in rows:
        print(row)
    return rows

#prompt to set LLM Behaviour
prompt="""
    You are an expert in converting english questions to SQL query.
    The SQL database has the table name EMPLOYEE and has the following columns - 
    EMP_NAME, EMP_ID, DESIGNATION, EMP_AGE 
    \n\n
    
    For example,\nExample 1 - How many entries of records are present?, 
    the SQL command will be something like this SELECT COUNT(*) FROM EMPLOYEE ;
    
    \nExample 2 - Tell me all the employees with designation Data Engineer?, 
    the SQL command will be something like this SELECT * FROM EMPLOYEE 
    where DESIGNATION='Data Engineer'; 
    also the sql code should not have ``` in beginning or end.
    """
st.set_page_config(page_title="AskSQL")
st.header("Gemini application to retrive SQL data")
question=st.text_input("Enter your questions: ",key="input")
submit=st.button("Submit")

if submit:
    response=get_gemini_response(prompt,question)
    print(response)
    response=read_sql_query(response,"employee.db")
    if not response:
        st.subheader("There is no record for this question,please try another")
    else:
        st.subheader("The LLM response is:")    
    for row in response:
        st.write(row) 
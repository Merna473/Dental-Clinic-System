import mysql.connector
import streamlit as st

def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            port=3307,
            user="root",
            password="merna123", # اكتبي الباسورد بتاعتك هنا
            database="dental_clinic"
        )
        return conn
    except Exception as e:
        st.error(f"❌ Not connected {e}")
        return None
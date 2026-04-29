import streamlit as st
import pandas as pd
from db_connection import connect_to_db

def show_records_page():
    st.header("📜 System Records & History")
    
    conn = connect_to_db()
    if conn:
        try:
            # 1. عرض جدول المرضى
            st.subheader("👥 Registered Patients")
            patients_df = pd.read_sql("SELECT * FROM PATIENT", conn)
            st.dataframe(patients_df, use_container_width=True)
            
            st.markdown("---")
            
            # 2. عرض جدول المواعيد
            st.subheader("📅 Appointment History")
            appointments_df = pd.read_sql("""
                SELECT a.appointment_id, p.first_name, p.last_name, 
                       a.appointment_datetime, a.reason, a.status, a.treatment_cost 
                FROM APPOINTMENT a
                JOIN PATIENT p ON a.patient_id = p.patient_id
                ORDER BY a.appointment_datetime DESC
            """, conn)
            st.dataframe(appointments_df, use_container_width=True)
            
        except Exception as e:
            st.error(f"Error loading records: {e}")
        finally:
            conn.close()
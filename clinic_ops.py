import streamlit as st
import pandas as pd
from db_connection import connect_to_db

def show_clinic_ops_page():
    st.header("🏥 Clinic Operations (Prescriptions & Invoices)")
    
    conn = connect_to_db()
    if conn:
        try:
            # اختيار الموعد لإضافة روشتة أو فاتورة
            cursor = conn.cursor()
            cursor.execute("""
                SELECT a.appointment_id, p.first_name, a.reason 
                FROM APPOINTMENT a JOIN PATIENT p ON a.patient_id = p.patient_id
            """)
            appts = cursor.fetchall()
            appt_opts = {f"Appt #{row[0]} - Patient: {row[1]} ({row[2]})": row[0] for row in appts}
            selected_appt = st.selectbox("Select Appointment", list(appt_opts.keys()))
            appt_id = appt_opts[selected_appt]

            col1, col2 = st.columns(2)

            # --- الجزء الخاص بالـ PRESCRIPTION من الـ ERD ---
            with col1:
                st.subheader("📝 Write Prescription")
                notes = st.text_area("Medical Notes & Medicines")
                if st.button("Save Prescription"):
                    cursor.execute("INSERT INTO PRESCRIPTION (appointment_id, notes) VALUES (%s, %s)", (appt_id, notes))
                    conn.commit()
                    st.success("Prescription Saved!")

            # --- الجزء الخاص بالـ INVOICE من الـ ERD ---
            with col2:
                st.subheader("💰 Generate Invoice")
                amount = st.number_input("Total Amount ($)", min_value=0.0)
                method = st.selectbox("Payment Method", ["Cash", "Credit Card", "Insurance"])
                status = st.selectbox("Status", ["Paid", "Unpaid"])
                if st.button("Generate & Save Invoice"):
                    cursor.execute("INSERT INTO INVOICE (appointment_id, total_amount, payment_status, payment_method) VALUES (%s, %s, %s, %s)", 
                                   (appt_id, amount, status, method))
                    conn.commit()
                    st.balloons()
                    st.success("Invoice Generated!")

        except Exception as e:
            st.error(f"Error: {e}")
        finally:
            conn.close()
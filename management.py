import streamlit as st
import pandas as pd
from db_connection import connect_to_db

def show_management_page():
    st.header("⚙️ Data Management & Editing")
    
    conn = connect_to_db()
    if conn:
        try:
            # --- قسم تعديل بيانات المريض ---
            st.subheader("✏️ Edit Patient Information")
            
            # جلب قائمة المرضى للاختيار منهم
            patients_df = pd.read_sql("SELECT * FROM PATIENT", conn)
            patient_list = {f"{row['first_name']} {row['last_name']} (ID: {row['patient_id']})": row for _, row in patients_df.iterrows()}
            
            selected_patient_label = st.selectbox("Select Patient to Edit", list(patient_list.keys()))
            
            if selected_patient_label:
                p_data = patient_list[selected_patient_label]
                
                # إنشاء نموذج (Form) بالبيانات الحالية
                with st.form("edit_patient_form"):
                    col1, col2 = st.columns(2)
                    with col1:
                        new_f_name = st.text_input("First Name", value=p_data['first_name'])
                        new_age = st.number_input("Age", 1, 100, value=int(p_data['age']))
                        new_phone = st.text_input("Phone", value=p_data['phone'])
                    with col2:
                        new_l_name = st.text_input("Last Name", value=p_data['last_name'])
                        new_gender = st.selectbox("Gender", ["Male", "Female"], index=0 if p_data['gender'] == "Male" else 1)
                        new_email = st.text_input("Email", value=p_data['email'])
                    
                    if st.form_submit_button("Update Patient Info"):
                        cursor = conn.cursor()
                        update_query = """
                            UPDATE PATIENT 
                            SET first_name=%s, last_name=%s, gender=%s, age=%s, phone=%s, email=%s 
                            WHERE patient_id=%s
                        """
                        cursor.execute(update_query, (new_f_name, new_l_name, new_gender, new_age, new_phone, new_email, p_data['patient_id']))
                        conn.commit()
                        st.success(f"✅ Data for {new_f_name} updated successfully!")
                        st.rerun() # لإعادة تحميل الصفحة بالبيانات الجديدة

            st.markdown("---")
            
            # --- قسم حذف المواعيد (اختياري) ---
            st.subheader("🗑️ Manage Appointments")
            appointments_df = pd.read_sql("SELECT appointment_id, reason FROM APPOINTMENT", conn)
            if not appointments_df.empty:
                appt_to_delete = st.selectbox("Select Appointment ID to Delete", appointments_df['appointment_id'])
                if st.button("Delete Appointment", type="secondary"):
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM APPOINTMENT WHERE appointment_id=%s", (appt_to_delete,))
                    conn.commit()
                    st.warning(f"Record {appt_to_delete} deleted.")
                    st.rerun()

        except Exception as e:
            st.error(f"Error: {e}")
        finally:
            conn.close()
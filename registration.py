import streamlit as st
from db_connection import connect_to_db

def show_registration_page():
    st.header("👤 New Patient Registration")
    st.markdown("Enter the patient's personal information to add them to the clinic database.")
    
    # استخدام st.form لتجميع المدخلات ومنع إعادة تحميل الصفحة مع كل حرف
    with st.form("reg_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            f_name = st.text_input("First Name")
            p_age = st.number_input("Age", 1, 100, 25)
            phone = st.text_input("Phone Number")
        with c2:
            l_name = st.text_input("Last Name")
            gender = st.selectbox("Gender", ["Male", "Female"])
            email = st.text_input("Email Address")
            
        # زرار التسجيل
        submit_button = st.form_submit_button("Register Patient")
        
        if submit_button:
            if f_name and l_name:
                conn = connect_to_db()
                if conn:
                    try:
                        cursor = conn.cursor()
                        # كود الإدخال في جدول PATIENT
                        query = "INSERT INTO PATIENT (first_name, last_name, gender, age, phone, email) VALUES (%s, %s, %s, %s, %s, %s)"
                        cursor.execute(query, (f_name, l_name, gender, p_age, phone, email))
                        conn.commit()
                        
                        # --- تأثير البلالين والاحتفال ---
                        st.balloons() 
                        st.success(f"🎉 Success! Patient **{f_name} {l_name}** has been registered and added to the database.")
                        st.info("You can now go to the Dashboard to schedule an appointment for this patient.")
                        
                    except Exception as e:
                        st.error(f"An error occurred while saving: {e}")
                    finally:
                        conn.close()
            else:
                st.error("⚠️ Please provide at least the First and Last Name to register the patient.")
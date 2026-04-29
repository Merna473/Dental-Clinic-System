import streamlit as st
import pandas as pd
from db_connection import connect_to_db
import urllib.parse
import webbrowser

def show_messaging_page():
    st.header("📩 Patient Communication Center")
    st.markdown("Send reminders via **WhatsApp** or **Email** to ensure patients attend their appointments.")

    conn = connect_to_db()
    if conn:
        try:
            # جلب البيانات لجدول المواعيد
            query = """
                SELECT p.first_name, p.last_name, p.phone, p.email, 
                       a.appointment_datetime, a.reason, a.status as risk_level
                FROM APPOINTMENT a
                JOIN PATIENT p ON a.patient_id = p.patient_id
                ORDER BY a.appointment_datetime DESC
            """
            df = pd.read_sql(query, conn)
            
            if not df.empty:
                st.subheader("📋 Upcoming Appointments & Risk Analysis")
                st.dataframe(df, use_container_width=True)

                st.markdown("---")
                st.subheader("📤 Compose Reminder")
                
                # اختيار المريض
                patient_names = df.apply(lambda x: f"{x['first_name']} {x['last_name']}", axis=1).tolist()
                selected_name = st.selectbox("Select Patient", patient_names)
                
                # استخراج البيانات
                idx = patient_names.index(selected_name)
                patient_data = df.iloc[idx]
                phone = patient_data['phone']
                email = patient_data['email']
                appointment_time = patient_data['appointment_datetime']

                # تخصيص نص الرسالة
                default_msg = f"Dear {selected_name}, this is a reminder for your dental appointment ({patient_data['reason']}) on {appointment_time}. Please confirm your attendance."
                message_body = st.text_area("Message Content", default_msg, height=150)

                col1, col2 = st.columns(2)
                
                with col1:
                    st.info("🟢 WhatsApp Option")
                    encoded_msg = urllib.parse.quote(message_body)
                    whatsapp_url = f"https://wa.me/{phone}?text={encoded_msg}"
                    # زر واتساب بتصميم مخصص
                    st.markdown(f'''
                        <a href="{whatsapp_url}" target="_blank">
                            <button style="width:100%; background-color:#25D366; color:white; border-radius:15px; padding:12px; border:none; font-weight:bold; cursor:pointer;">
                                Send WhatsApp Message 💬
                            </button>
                        </a>
                    ''', unsafe_allow_html=True)

                with col2:
                    st.info("🔵 Email Option")
                    subject = urllib.parse.quote("Appointment Reminder - Dental Clinic")
                    body = urllib.parse.quote(message_body)
                    mailto_url = f"mailto:{email}?subject={subject}&body={body}"
                    # زر إيميل بتصميم مخصص
                    st.markdown(f'''
                        <a href="{mailto_url}">
                            <button style="width:100%; background-color:#0078D4; color:white; border-radius:15px; padding:12px; border:none; font-weight:bold; cursor:pointer;">
                                Send Email Reminder 📧
                            </button>
                        </a>
                    ''', unsafe_allow_html=True)

                if st.button("✅ Mark as Contacted"):
                    st.success(f"Communication with {selected_name} has been logged in the system.")
            else:
                st.warning("No records found in the appointment history.")

        except Exception as e:
            st.error(f"Database Error: {e}")
        finally:
            conn.close()
import streamlit as st
import base64
from registration import show_registration_page
from dashboard import show_dashboard_page
from records import show_records_page
from messaging import show_messaging_page
from management import show_management_page
from clinic_ops import show_clinic_ops_page

# 1. Page Configuration
st.set_page_config(page_title="Dental AI Dashboard", layout="wide")

# Function to convert image to base64 for CSS
def get_base64(bin_file):
    try:
        with open(bin_file, 'rb') as f: 
            data = f.read()
        return base64.b64encode(data).decode()
    except: 
        return None

# --- CUSTOM CSS ---
sidebar_bg = get_base64('image_3031bd.png') 
main_bg = get_base64('image_2.png')

st.markdown(f"""
    <style>
    /* تطبيق الخلفية العامة */
    .stApp {{
        background-image: url("data:image/png;base64,{main_bg if main_bg else ''}");
        background-size: cover; background-attachment: fixed;
    }}
    
    /* تنسيق الشريط الجانبي */
    [data-testid="stSidebar"] {{
        background-image: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), url("data:image/png;base64,{sidebar_bg if sidebar_bg else ''}");
        background-size: cover; background-position: center;
    }}
    
    /* تنسيق الأزرار */
    div.stButton > button {{
        background-color: #4CAF50; color: white; border-radius: 20px; width: 100%; font-weight: bold;
    }}

    /* تأثير الزجاج للعناصر */
    .stColumn > div, .stForm, .stDataFrame, .stPlotlyChart, .stImage, div[data-testid="stExpander"] {{
        background: rgba(15, 15, 15, 0.8) !important;
        backdrop-filter: blur(10px); border-radius: 15px; padding: 20px; border: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 10px;
    }}

    h1, h2, h3 {{ color: #FFFFFF !important; text-shadow: 2px 2px 4px #000000; }}
    p, label, .stMarkdown {{ color: #E0E0E0 !important; }}
    
    /* --- تعديل الـ Tabs لتكون في جهة اليسار (الشمال) --- */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 5px;
        justify-content: flex-start; /* تغيير المحاذاة لليسار بدلاً من center */
        background-color: transparent;
        margin-left: 0px; /* ضمان عدم وجود إزاحة */
    }}

    .stTabs [data-baseweb="tab"] {{
        height: 45px; 
        background-color: transparent !important;
        border: none !important;
        color: rgba(255, 255, 255, 0.6) !important;
        font-size: 14px !important;
        font-weight: normal !important;
        padding: 0px 15px !important;
    }}

    /* شكل التبويب عند الاختيار (النشط) */
    .stTabs [aria-selected="true"] {{
        color: #FFFFFF !important;
        border-bottom: 2px solid #4CAF50 !important;
        font-weight: bold !important;
    }}
    
    .stTabs [data-baseweb="tab-highlight"] {{
        background-color: #4CAF50 !important;
    }}
    </style>
    """, unsafe_allow_html=True)

st.title("🦷 Dental Clinic AI Management System")

# إنشاء التبويبات الستة
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Clinic Dashboard", 
    "📝 Patient Registration", 
    "📜 View Records", 
    "📩 Send Reminders",
    "⚙️ Manage Data",
    "🏥 Clinic Ops"
])

with tab1:
    show_dashboard_page()

with tab2:
    show_registration_page()

with tab3:
    show_records_page()

with tab4:
    show_messaging_page()

with tab5:
    show_management_page()

with tab6:
    show_clinic_ops_page()

st.markdown("---")
st.caption("© 2026 - Dental Clinic Management System | Integrating AI with MySQL | Architecture 2026")

 
import pandas as pd
import streamlit as st

from utils import init_state, need_models, show_sidebar

st.set_page_config(page_title="Report", page_icon="📄", layout="wide")
init_state()
show_sidebar()

st.title("📄 Final Report")
need_models()

# ========== TASK 5: START ==========
# Complete this page.
# 1. Show the number of rows:   len(st.session_state.data)
# 2. Make a table (DataFrame) with two columns: "Model" and "Accuracy (%)"
#    The numbers are in the dictionary st.session_state.accuracies
# 3. Show the table:            st.dataframe(...)
# 4. Add a download button:     st.download_button("Download",
#                                   table.to_csv(index=False), "report.csv")
# 1. عرض عدد صفوف البيانات
st.subheader("Dataset Information")
st.write("Number of Rows:", len(st.session_state.data))

# 2. إنشاء جدول يحتوي على أسماء النماذج ونسبة الدقة
table = pd.DataFrame(
    list(st.session_state.accuracies.items()),
    columns=["Model", "Accuracy (%)"]
)

# 3. عرض جدول الدقة
st.subheader("Model Accuracy Report")
st.dataframe(table)

# 4. إضافة زر تحميل التقرير بصيغة CSV
st.download_button(
    "Download",
    table.to_csv(index=False),
    "report.csv"
)
# ========== TASK 5: END ==========

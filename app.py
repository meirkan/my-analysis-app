import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Беттің дизайны мен тақырыбы
st.set_page_config(page_title="Деректерді Талдау Орталығы", page_icon="📊", layout="wide")

st.title("📊 Деректерді Талдау және Визуализация")
st.write("Бұл жерде сіз үлкен көлемдегі деректерді файл арқылы жүктей аласыз немесе қолмен енгізе аласыз.")

# Сол жақтағы мәзір (Sidebar)
st.sidebar.header("Баптаулар")
upload_option = st.sidebar.radio("Деректерді енгізу түрі:", ("Файл жүктеу (Excel/CSV)", "Қолмен енгізу"))

# Графиктің түсін таңдау
line_color = st.sidebar.color_picker("График сызығының түсін таңдаңыз:", "#0078D4")

# 1-нұсқа: Файл жүктеу
if upload_option == "Файл жүктеу (Excel/CSV)":
    uploaded_file = st.file_uploader("CSV немесе Excel файлын таңдаңыз", type=["csv", "xlsx"])
    
    if uploaded_file is not None:
        try:
            # Файл түрін анықтау және оқу
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success("Файл сәтті жүктелді!")
            
            # Деректер кестесін көрсету
            with st.expander("Деректер кестесін көру"):
                st.dataframe(df)
            
            # График үшін бағандарды таңдау
            columns = df.columns.tolist()
            x_axis = st.selectbox("X осі үшін бағанды таңдаңыз:", columns)
            y_axis = st.selectbox("Y осі үшін бағанды таңдаңыз:", columns)
            
            if st.button("График құру"):
                fig, ax = plt.subplots(figsize=(12, 6))
                ax.plot(df[x_axis], df[y_axis], marker='o', color=line_color, linestyle='-')
                ax.set_xlabel(x_axis)
                ax.set_ylabel(y_axis)
                ax.grid(True, alpha=0.3)
                st.pyplot(fig)
                
        except Exception as e:
            st.error(f"Файлды өңдеу кезінде қате кетті: {e}")

# 2-нұсқа: Қолмен енгізу
else:
    st.subheader("Қолмен дерек енгізу")
    data_text = st.text_area("Сандарды үтір арқылы енгізіңіз (мысалы: 10, 50, 30, 80, 20...):", 
                             "10, 20, 15, 30, 45, 25, 60", height=150)
    
    if data_text:
        try:
            # Мәтінді сандарға айналдыру
            values = [float(x.strip()) for x in data_text.split(",")]
            
            if st.button("Графикті жаңарту"):
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.plot(range(1, len(values) + 1), values, marker='s', color=line_color, linewidth=2)
                ax.set_title("Енгізілген мәндер графигі")
                ax.grid(True, linestyle='--')
                st.pyplot(fig)
                
                # Статистика
                col1, col2, col3 = st.columns(3)
                col1.metric("Жалпы саны", len(values))
                col2.metric("Орташа мән", f"{sum(values)/len(values):.2f}")
                col3.metric("Максимум", max(values))
                
        except ValueError:
            st.error("Тек сандарды енгізіңіз! Әріптер немесе басқа белгілер болмауы керек.")

# Жоба туралы ақпарат
st.divider()
st.info("Кеңес: Егер мәліметтер өте көп болса (1000-нан астам), Excel файлын қолданған ыңғайлы.")
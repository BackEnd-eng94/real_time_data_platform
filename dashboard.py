import streamlit as st
import plotly.express as px
from main import main

st.set_page_config(page_title = "Real-Time Data Platform",
                   page_icon = "⚙️",
                   layout= "wide")

st.title("⚙️ Real-Time Data Platform ")
st.caption(" ETL Pipeline Monitoring & Analytics ")

st.divider()

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Pipeline History", "Data Analytics", "Database"])

if page == "Overview":
    records_extracted = 0
    records_transformed= 0
    records_loaded = 0
    st.title("Overview")
    if st.button("▶ Run ETL Pipeline"):
        with st.spinner("Running ETL pipeline..."):
    
            try:
                records_extracted, records_transformed, records_loaded = main()
                st.success("ETL Pipeline completed successffuly")

            except Exception as e:
                st.error(f"Pipeline failed: {e}")

    with st.container():
        st.subheader("Pipeline performance")
        tab1, tab2, tab3 = st.tabs(["ETL Architecture", "Pipeline", "Execution Details"])

    with tab1:
        st.subheader("ETL Architecture")
        st.write("API -> Python -> PostgreSQL")

    with tab2:
        st.subheader("Pipeline performance")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Records extracted", records_extracted)

        with col2:
            st.metric("Records transformed", records_transformed)

        with col3:
            st.metric("Records loaded", records_loaded)
    with tab3:
        st.subheader("Execution details")

elif page == "Pipeline History":
     st.title("Pipeline History")

elif page == "Data Analytics":
    st.title("Data Analytics")

elif page == "Database":
    st.title("Database")


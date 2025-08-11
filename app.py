import streamlit as st
import pandas as pd
from utils_io import load_csv, save_csv
from utils_process import process_names

st.title("Name Processor - Remove Vowels")

input_method = st.radio("Choose input method:", ("Upload CSV File", "Enter Names Manually"))

if input_method == "Upload CSV File":
    uploaded_file = st.file_uploader("Upload a CSV file with 'name' column", type=["csv"])
    if uploaded_file:
        df = load_csv(uploaded_file)
        st.subheader("Uploaded Data")
        st.dataframe(df)

        if st.button("Process All Names"):
            processed_df = process_names(df)
            st.subheader("Processed Names (No Vowels)")
            st.dataframe(processed_df)

            csv_bytes = save_csv(processed_df)
            st.download_button(
                label="Download Processed CSV",
                data=csv_bytes,
                file_name="processed_names.csv",
                mime="text/csv"
            )

elif input_method == "Enter Names Manually":
    st.write("Enter names one by one. Leave a field empty to skip it.")
    names = []
    i = 0
    while True:
        name = st.text_input(f"Name {i+1}", key=f"name_{i}")
        i += 1
        if name:
            names.append(name)
        else:
            # Stop adding inputs after first empty field
            break

    if names:
        df = pd.DataFrame({"name": names})
        if st.button("Process All Entered Names"):
            processed_df = process_names(df)
            st.subheader("Processed Names (No Vowels)")
            st.dataframe(processed_df)

            csv_bytes = save_csv(processed_df)
            st.download_button(
                label="Download Processed CSV",
                data=csv_bytes,
                file_name="processed_names.csv",
                mime="text/csv"
            )

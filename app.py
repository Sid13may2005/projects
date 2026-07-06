import streamlit as st
import pandas as pd
import numpy as np
import openpyxl as pxl
import io 

# 1. Set up the web page
st.title("🧹 Automated Data Cleaner")
st.write("Upload your messy employee data, and this app will clean the errors, handle outliers, and format it perfectly!")

# 2. Create a file uploader widget
uploaded_file = st.file_uploader("Upload a file", type=["csv", "xlsx"])

# 3. Only run this if a file is actually uploaded
if uploaded_file is not None:
    
    # Read the uploaded file based on its type
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Your Original Data:")
    st.dataframe(df.head())
    
    # Create a button to trigger the cleaning process
    if st.button("Clean My Data!"):
        
        # Make a copy of the data to clean
        df_clean = df.copy()
        
        # --- YOUR CUSTOM DATA CLEANING LOGIC ---
        if 'Salary (INR)' in df_clean.columns:
            df_clean['Salary (INR)'] = df_clean['Salary (INR)'] // 10
            
        df_clean.replace([np.inf, -np.inf], np.nan, inplace=True)
        
        if 'Department' in df_clean.columns:
            if 'Salary (INR)' in df_clean.columns:
                df_clean['Salary (INR)'] = df_clean['Salary (INR)'].fillna(df_clean.groupby('Department')['Salary (INR)'].transform('mean'))
            if 'Performance Rating' in df_clean.columns:
                df_clean['Performance Rating'] = df_clean['Performance Rating'].fillna(df_clean.groupby('Department')['Performance Rating'].transform('median'))
        
        df_clean.fillna(df_clean.mean(numeric_only=True), inplace=True)
        df_clean.drop_duplicates(inplace=True)
        
        if 'Salary (INR)' in df_clean.columns:
            df_clean['Salary (INR)'] = np.where(df_clean['Salary (INR)'] < 0, df_clean['Salary (INR)'].mean(), df_clean['Salary (INR)'])
            
            salary_mean = df_clean['Salary (INR)'].mean()
            salary_std = df_clean['Salary (INR)'].std()
            lower_bound = salary_mean - (3 * salary_std)
            upper_bound = salary_mean + (3 * salary_std)
            df_clean = df_clean[(df_clean['Salary (INR)'] >= lower_bound) & (df_clean['Salary (INR)'] <= upper_bound)]
            
        if 'City' in df_clean.columns:
            df_clean['City'] = df_clean['City'].str.title()
            
        # ------------------------------------------
        
        # SAVE TO MEMORY: Tell Streamlit to remember this cleaned data!
        st.session_state['cleaned_data'] = df_clean

    # ==========================================
    # 4. SHOW CLEANED DATA AND DOWNLOAD OPTIONS
    # ==========================================
    # Check if the cleaned data exists in memory
    if 'cleaned_data' in st.session_state:
        st.success("Data cleaning completed!")
        
        st.subheader("Your Cleaned Data:")
        st.dataframe(st.session_state['cleaned_data'].head())
        
        st.subheader("📥 Download Your Data")
        
        # Let the user choose the format
        download_format = st.radio("Choose a file format:", ("CSV", "Excel"))
        
        if download_format == "CSV":
            # Generate CSV data from memory
            csv_data = st.session_state['cleaned_data'].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download as CSV",
                data=csv_data,
                file_name="cleaned_data.csv",
                mime="text/csv",
            )
            
        elif download_format == "Excel":
            # Generate Excel data from memory
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                st.session_state['cleaned_data'].to_excel(writer, index=False)
                
            st.download_button(
                label="Download as Excel",
                data=buffer.getvalue(),
                file_name="cleaned_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
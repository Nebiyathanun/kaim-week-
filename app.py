import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt 
st.set_page_config(page_title="Togo-Dapaong Solar Data Dashboard") 
with st.sidebar: 
    selected_option = st.radio("Select an option", [1, 2]) 
    st.title("Togo_Dapaong Solar Data Dashboard")
    if selected_option == 1:
        st.header("option1: upload csv and plot Data")
        uploaded_file = st.file_uploader("choose a CSV file to upload",type="csv")
        if uploaded_file is not None:
            data = pd.read_csv(uploaded_file) 
            st.subheader("Uploaded Data Preview") 
            st.dataframe(data.head())
            st.subheader("Graph of Uploaded Data")
            if st.checkbox("show plot"):
                if data.shape[1] >= 2:
                    x_col = st.selectbox("Select X-axis column", data.columns)
                    y_col = st.selectbox("Select Y-axis column", data.columns)
                    fig, ax = plt.subplots(figsize=[8,2]) 
                    ax.plot(data[x_col], data[y_col], marker='o')
                    ax.set_xlabel(x_col)
                    ax.set_ylabel(y_col)
                    ax.set_title(f"{y_col} vs {x_col}")
                    st.pyplot(fig)
                else:
                    st.warning("uploaded Data must have at least two columns for platting.")
            else:
                st.warning("please upload a csv file to display and plot the data.")
        elif selected_option == 2:
            st.header("Display Sample Data and Plot") 
            st.subheader("Sample Data Preview")
sample_data = {"Month": ["January", "February", "March", "April","May", "June"],
               "Sales": [250, 360, 450, 200, 500, 400 ]} 
df = pd.DataFrame(sample_data)
st.dataframe(df) 
st.subheader("Sample Data Plot")
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(df["Month"], df["Sales"], marker="o")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.set_title("Monthly Sales")
st.pyplot(fig)
st.markdown("<h6 style='text-align:center;'>Dashboard development using Streamlit</h6>", unsafe_allow_html=True)
st.subheader("GHI Distribution")
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(data["GHI"].dropna(),bins=30)
ax.set_xlabel("GHI")
ax.set_ylabel("Frequency")
ax.set_title("Distribution of Global Horizontal Irradiance")
st.pyplot(fig)
st.subheader("GHI vs DNI")
fig, ax = plt.subplots(figsize=(8, 4))
ax.scatter(data["GHI"], data["DNI"])
ax.set_xlabel("GHI")
ax.set_ylabel("DNI")
ax.set_title("GHI vs DNI")
st.pyplot(fig)
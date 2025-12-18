import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Student Result Analyzer", layout="centered")

# Title
st.title("📊 Student Result Analyzer")
st.write("Analyze student performance using a Kaggle CSV dataset.")

# Upload CSV
uploaded_file = st.file_uploader("Upload Kaggle CSV file", type=["csv"])

if uploaded_file is not None:

    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Raw Student Data")
    st.dataframe(df)

    # Select columns
    name_col = st.selectbox("Select Name Column", df.columns)

    mark_cols = st.multiselect(
        "Select Marks Columns (numeric only)",
        df.columns
    )

    if name_col and mark_cols:

        # 🔑 CONVERT MARK COLUMNS TO NUMERIC (FIX)
        for col in mark_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # Replace missing / invalid values with 0
        df[mark_cols] = df[mark_cols].fillna(0)

        # Calculate total & average
        df["Total"] = df[mark_cols].sum(axis=1)
        df["Average"] = df["Total"] / len(mark_cols)

        # Pass mark
        pass_mark = st.slider("Select Pass Mark", 40, 100, 50)

        df["Result"] = df["Average"].apply(
            lambda x: "Pass" if x >= pass_mark else "Fail"
        )

        # Metrics
        st.subheader("📈 Performance Summary")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Students", len(df))
        with col2:
            st.metric("Pass Count", (df["Result"] == "Pass").sum())
        with col3:
            st.metric("Fail Count", (df["Result"] == "Fail").sum())

        # Topper
        topper = df.loc[df["Average"].idxmax()]
        st.success(f"🏆 Topper: {topper[name_col]} ({topper['Average']:.2f})")

        # Chart
        st.subheader("📊 Average Marks Chart")
        plt.figure()
        plt.bar(df[name_col], df["Average"])
        plt.xticks(rotation=45)
        st.pyplot(plt)

        # Final table
        st.subheader("✅ Final Result Table")
        st.dataframe(df)

else:
    st.info("Please upload your Kaggle CSV file to continue.")

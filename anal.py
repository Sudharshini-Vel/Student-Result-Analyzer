import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Result Analyzer",
    layout="centered"
)

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align: center; color:#4CAF50;'>🎓 Student Result Analyzer</h1>",
    unsafe_allow_html=True
)

st.markdown(
    """
    ### 📌 How to use this app
    1. Upload a **CSV file** (Kaggle or your own)
    2. Select **Name column**
    3. Select **Marks columns**
    4. Adjust **Pass Mark**
    5. View results & insights 📊
    """
)

st.divider()

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("🔍 Dataset Preview")
    st.caption("This is the raw data from your CSV file.")
    st.dataframe(df.head())

    st.divider()

    # ---------------- COLUMN SELECTION ----------------
    st.subheader("🧩 Column Selection")

    name_col = st.selectbox(
        "Select Student Name Column",
        df.columns
    )

    # Auto-detect numeric columns
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    mark_cols = st.multiselect(
        "Select Marks Columns (Numeric)",
        df.columns,
        default=numeric_cols
    )

    if not mark_cols:
        st.warning("⚠ Please select at least one numeric marks column.")

    else:
        # ---------------- DATA CLEANING ----------------
        for col in mark_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df[mark_cols] = df[mark_cols].fillna(0)

        # ---------------- CALCULATIONS ----------------
        df["Total"] = df[mark_cols].sum(axis=1)
        df["Average"] = df["Total"] / len(mark_cols)

        # ---------------- PASS MARK ----------------
        st.subheader("🎯 Pass Mark Settings")

        pass_mark = st.slider(
            "Set pass mark (Average)",
            min_value=30,
            max_value=100,
            value=50
        )

        df["Result"] = df["Average"].apply(
            lambda x: "Pass" if x >= pass_mark else "Fail"
        )

        st.divider()

        # ---------------- SUMMARY ----------------
        st.subheader("📈 Performance Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("👩‍🎓 Total Students", len(df))

        with col2:
            pass_count = (df["Result"] == "Pass").sum()
            st.metric("✅ Passed", pass_count)

        with col3:
            fail_count = (df["Result"] == "Fail").sum()
            st.metric("❌ Failed", fail_count)

        # ---------------- FAIL INSIGHT ----------------
        if pass_count == 0:
            st.error(
                "🚨 All students are failing.\n\n"
                "Possible reasons:\n"
                "- Pass mark is too high\n"
                "- Marks are very low in dataset\n"
                "- Wrong columns selected\n\n"
                "👉 Try reducing pass mark or re-check selected columns."
            )

        elif fail_count == 0:
            st.success("🎉 Excellent! All students have passed.")

        # ---------------- TOPPER ----------------
        topper = df.loc[df["Average"].idxmax()]
        st.success(
            f"🏆 Top Performer: **{topper[name_col]}** "
            f"with average **{topper['Average']:.2f}**"
        )

        st.divider()

        # ---------------- VISUALIZATION ----------------
        st.subheader("📊 Average Marks Comparison")

        fig, ax = plt.subplots()
        ax.bar(df[name_col], df["Average"])
        ax.set_ylabel("Average Marks")
        ax.set_xlabel("Students")
        plt.xticks(rotation=45)
        st.pyplot(fig)

        st.divider()

        # ---------------- FINAL TABLE ----------------
        st.subheader("📋 Final Result Table")
        st.caption("Cleaned and processed result data.")
        st.dataframe(df)

else:
    st.info("👆 Upload a CSV file to begin analysis.")


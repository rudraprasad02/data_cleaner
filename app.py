
import io
import streamlit as st
import pandas as pd
from cleaner import clean_dataframe

# PAGE CONFIG
st.set_page_config(
    page_title="Data Cleaner Pro",
    page_icon="🧹",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.main-title {
    color: #172554 !important;
    font-size: 34px !important;
    font-weight: 800 !important;
}

.subtitle {
    color: #475569 !important;
    font-size: 17px !important;
    font-weight: 500 !important;
    margin-bottom: 25px;
}

[data-testid="stMain"] {
    color: #1F2937 !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #E2E8F0 !important;
    border: 2px dashed #2563EB !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #172554 !important;
    font-weight: 600 !important;
}

[data-testid="stFileUploader"] button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
}

[data-testid="stDownloadButton"] button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:
    st.markdown("# 🧹 Data Cleaner")
    st.caption("Professional Data Cleaning Tool")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Data Cleaning", "About Project"]
    )

    st.divider()
    st.markdown("### Technology")
    st.write("🐍 Python")
    st.write("🐼 Pandas")
    st.write("📊 Streamlit")

    st.divider()
    st.caption("Data Cleaner Pro | Version 2.0")


# DASHBOARD
if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Welcome! Manage and clean your datasets easily.</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Upload your dataset from the Data Cleaning section to get started."
    )

    st.markdown("### What this application can do")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📁 File Upload")
        st.write("Import CSV and Excel datasets.")

    with col2:
        st.markdown("### 🧹 Data Cleaning")
        st.write("Remove duplicates and standardize data.")

    with col3:
        st.markdown("### 📥 Export")
        st.write("Download your cleaned datasets.")


# DATA CLEANING
elif page == "Data Cleaning":

    st.markdown(
        '<div class="main-title">Data Cleaning Studio</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Upload, inspect, clean and download your data.</div>',
        unsafe_allow_html=True
    )

    st.caption("200MB per file • CSV, XLSX")

    uploaded_file = st.file_uploader(
        "Choose your dataset",
        type=["csv", "xlsx"],
        help="Supported formats: CSV and Excel (.xlsx)"
    )

    if uploaded_file is not None:

        try:
            file_id = (uploaded_file.name, uploaded_file.size)

            if st.session_state.get("file_id") != file_id:
                st.session_state["file_id"] = file_id
                st.session_state.pop("cleaned_df", None)
                st.session_state.pop("report", None)

            if uploaded_file.name.lower().endswith(".csv"):
                df = pd.read_csv(uploaded_file, dtype=str)
            else:
                df = pd.read_excel(uploaded_file, dtype=str)

            st.markdown("### 📊 Dataset Statistics")

            total_rows = len(df)
            total_columns = len(df.columns)

            missing_values = int(
                (
                    df.isna()
                    | df.apply(
                        lambda col: col.astype("string").str.strip().eq("")
                    )
                ).sum().sum()
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Rows", f"{total_rows:,}")
            col2.metric("Total Columns", f"{total_columns:,}")
            col3.metric("Missing Values", f"{missing_values:,}")

            st.divider()

            st.markdown("### 📄 Original Dataset")

            st.dataframe(
                df.head(100),
                use_container_width=True,
                height=300
            )

            if st.button(
                "🧹 Clean My Data",
                type="primary",
                use_container_width=True
            ):
                with st.spinner("Cleaning your dataset..."):
                    cleaned_df, report = clean_dataframe(df)

                    st.session_state["cleaned_df"] = cleaned_df
                    st.session_state["report"] = report

                st.success("Your dataset has been cleaned successfully!")

            if "cleaned_df" in st.session_state:

                cleaned_df = st.session_state["cleaned_df"]
                report = st.session_state["report"]

                st.divider()
                st.markdown("### 📈 Cleaning Results")

                col1, col2, col3 = st.columns(3)

                col1.metric("Original Rows", len(df))
                col2.metric(
                    "Cleaned Rows",
                    len(cleaned_df),
                    delta=len(cleaned_df) - len(df)
                )
                col3.metric(
                    "Rows Removed",
                    len(df) - len(cleaned_df)
                )

                tab1, tab2 = st.tabs(
                    ["✨ Cleaned Data", "📋 Cleaning Report"]
                )

                with tab1:
                    st.dataframe(
                        cleaned_df.head(100),
                        use_container_width=True,
                        height=350
                    )

                with tab2:
                    if report:
                        for item in report:
                            st.write("✅", item)
                    else:
                        st.success("No cleaning changes were required.")

                st.divider()
                st.markdown("### 📥 Download Your Cleaned Dataset")

                col1, col2 = st.columns(2)

                csv_data = cleaned_df.to_csv(
                    index=False
                ).encode("utf-8")

                with col1:
                    st.download_button(
                        "⬇️ Download CSV",
                        data=csv_data,
                        file_name="cleaned_data.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

                excel_buffer = io.BytesIO()

                cleaned_df.to_excel(
                    excel_buffer,
                    index=False,
                    engine="openpyxl"
                )

                with col2:
                    st.download_button(
                        "⬇️ Download Excel",
                        data=excel_buffer.getvalue(),
                        file_name="cleaned_data.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        use_container_width=True
                    )

        except Exception as exc:
            st.error(f"Unable to process this file: {exc}")


# ABOUT PROJECT
elif page == "About Project":

    st.markdown(
        '<div class="main-title">About Data Cleaner Pro</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">A Python-based automated data cleaning application.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Information")

    st.write(
        "This application helps users clean CSV and Excel datasets "
        "by automating common data-cleaning operations."
    )

    st.markdown("### Technologies Used")
    st.write("- Python")
    st.write("- Pandas")
    st.write("- Regular Expressions")
    st.write("- Streamlit")
    st.write("- OpenPyXL")
    st.write("- Unittest")

    st.markdown("### Developer")
    st.write("Developed as a Python portfolio project.")


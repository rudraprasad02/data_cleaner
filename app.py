
import io
import pandas as pd
import streamlit as st

from cleaner import clean_dataframe
from file_tools import (
    format_file_size,
    calculate_savings,
    resize_photo,
    optimize_pdf,
    optimize_excel,
    convert_file_size,
    target_size_savings,
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="File Tools Studio",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# --------------------------------------------------
# PROFESSIONAL DESIGN - CANVA INSPIRED
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #EDE9FE 0%, transparent 35%),
        radial-gradient(circle at 90% 5%, #DBEAFE 0%, transparent 35%),
        #F7F8FC;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #4F46E5 0%,
        #6D28D9 50%,
        #2563EB 100%
    );
    border-right: 1px solid rgba(255,255,255,0.15);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #E0E7FF;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.2);
}

[data-testid="stSidebar"] .stRadio label {
    padding: 9px 12px;
    border-radius: 10px;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,0.16);
}

.main-title {
    color: #172554;
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1px;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 24px;
}

.section-title {
    color: #172554;
    font-size: 21px;
    font-weight: 700;
    margin-top: 15px;
}

[data-testid="stMain"] {
    color: #1E293B;
}

h1, h2, h3 {
    color: #172554;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.72);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255,255,255,0.9);
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(31,41,55,0.06);
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,0.8);
    border: 2px dashed #A78BFA;
    border-radius: 16px;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #312E81 !important;
}

[data-testid="stDownloadButton"] button,
.stButton > button {
    background: linear-gradient(110deg, #6366F1, #7C3AED);
    color: #FFFFFF !important;
    border: 1px solid transparent;
    border-radius: 11px;
    font-weight: 600;
    padding: 10px 18px;
    transition: all 0.2s ease;
}

.stButton > button:hover,
[data-testid="stDownloadButton"] button:hover {
    background: linear-gradient(110deg, #4F46E5, #6D28D9);
    color: #FFFFFF !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(99,102,241,0.22);
}

.stTabs [data-baseweb="tab"] {
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #5B21B6;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: rgba(148,163,184,0.25);
}

.tool-card {
    background: rgba(255,255,255,0.68);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.9);
    border-radius: 18px;
    padding: 22px;
    min-height: 155px;
    box-shadow: 0 8px 28px rgba(31,41,55,0.06);
    transition: all 0.25s ease;
}

.tool-card:hover {
    border-color: #C4B5FD;
    box-shadow: 0 14px 32px rgba(79,70,229,0.12);
    transform: translateY(-3px);
}

.tool-card h3 {
    color: #312E81;
    font-size: 17px;
    margin-bottom: 8px;
}

.tool-card p {
    color: #64748B;
    font-size: 13px;
    line-height: 1.7;
}

.small-muted {
    color: #64748B;
    font-size: 13px;
}

/* Dashboard workspace cards */

.st-key-workspace_data_cleaning button,
.st-key-workspace_photo_resizer button,
.st-key-workspace_pdf_optimizer button,
.st-key-workspace_excel_optimizer button,
.st-key-workspace_file_size button,
.st-key-workspace_about button {
    min-height: 155px;
    height: auto;
    padding: 20px;
    white-space: pre-wrap;
    text-align: left;
    line-height: 1.7;
    background: rgba(255,255,255,0.72);
    color: #312E81 !important;
    border: 1px solid rgba(196,181,253,0.55);
    border-radius: 18px;
    box-shadow: 0 8px 25px rgba(31,41,55,0.06);
}

.st-key-workspace_data_cleaning button:hover,
.st-key-workspace_photo_resizer button:hover,
.st-key-workspace_pdf_optimizer button:hover,
.st-key-workspace_excel_optimizer button:hover,
.st-key-workspace_file_size button:hover,
.st-key-workspace_about button:hover {
    background: rgba(255,255,255,0.95);
    color: #4F46E5 !important;
    border-color: #8B5CF6;
    box-shadow: 0 12px 28px rgba(79,70,229,0.12);
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }

    .main-title {
        font-size: 25px;
    }

    .subtitle {
        font-size: 14px;
    }

    .tool-card {
        min-height: auto;
    }

    div[data-testid="stMetric"] {
        padding: 12px;
    }
}
</style>
""", unsafe_allow_html=True)


# REUSABLE PAGE HEADER
# --------------------------------------------------

def page_header(title, description):
    st.markdown(
        f'<div class="main-title">{title}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="subtitle">{description}</div>',
        unsafe_allow_html=True,
    )


def tool_card(icon, title, description):
    st.markdown(
        f"""
        <div class="tool-card">
            <h3>{icon} &nbsp; {title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

def navigate_to(page_name):
    st.session_state["page_navigation"] = page_name


with st.sidebar:

    st.markdown(
        """
        <div style="padding: 12px 0 18px 0;">
            <div style="font-size:25px;font-weight:800;color:white;">
                🛠️ File Tools
            </div>
            <div style="font-size:12px;color:#94A3B8;">
                PROFESSIONAL WORKSPACE
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Data Cleaning",
            "Photo Resizer",
            "PDF Optimizer",
            "Excel Optimizer",
            "File Size Calculator",
            "About Project",
        ],
        label_visibility="collapsed",
        key="page_navigation",
    )

    st.divider()

    st.caption("POWERED BY")
    st.write("🐍 Python")
    st.write("📊 Pandas")
    st.write("⚡ Streamlit")

    st.divider()

    st.caption("File Tools Studio | Version 3.0")

    st.caption("File Tools Studio | Version 3.0")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    # Premium welcome banner
    st.html("""
    <div style="
        background: linear-gradient(115deg, #4338CA 0%, #6D28D9 52%, #2563EB 100%);
        padding: 38px 36px;
        border-radius: 24px;
        color: white;
        margin-bottom: 28px;
        box-shadow: 0 15px 35px rgba(79,70,229,0.20);
    ">
        <div style="
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
            color: #DDD6FE;
            margin-bottom: 12px;
        ">YOUR CREATIVE FILE WORKSPACE</div>

        <div style="
            font-size: 34px;
            font-weight: 800;
            line-height: 1.2;
            margin-bottom: 12px;
        ">Make your files better. ✨</div>

        <div style="
            font-size: 15px;
            color: #E0E7FF;
            line-height: 1.7;
            max-width: 650px;
        ">
            Clean datasets, resize images and optimize documents
            with simple, powerful tools — all in one workspace.
        </div>

        <div style="
            margin-top: 22px;
            font-size: 12px;
            color: #E0E7FF;
            font-weight: 600;
        ">SIMPLE  •  FAST  •  PROFESSIONAL</div>
    </div>
    """)

    st.html("""
    <div style="margin-bottom: 5px;">
        <div style="
            color: #64748B;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.5px;
        ">WORKSPACE</div>
        <div style="
            color: #172554;
            font-size: 25px;
            font-weight: 800;
            margin-top: 4px;
        ">Explore your tools</div>
        <div style="
            color: #64748B;
            font-size: 14px;
            margin-top: 5px;
        ">Choose a workspace to get started.</div>
    </div>
    """)

    st.write("")

    row1 = st.columns(3)

    with row1[0]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-clean">🧹📊</div>')
            st.markdown("### Data Cleaning")
            st.caption("Clean and organize your datasets.")
            st.markdown("**CSV · XLSX**")
            st.button(
                "Open workspace →",
                key="workspace_data_cleaning",
                use_container_width=True,
                on_click=navigate_to,
                args=("Data Cleaning",),
            )

    with row1[1]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-photo">🖼️✨</div>')
            st.markdown("### Photo Resizer")
            st.caption("Resize and compress your images.")
            st.markdown("**JPG · PNG · WEBP**")
            st.button(
                "Open workspace →",
                key="workspace_photo_resizer",
                use_container_width=True,
                on_click=navigate_to,
                args=("Photo Resizer",),
            )

    with row1[2]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-pdf">📄⚡</div>')
            st.markdown("### PDF Optimizer")
            st.caption("Optimize PDF documents and file sizes.")
            st.markdown("**PDF DOCUMENTS**")
            st.button(
                "Open workspace →",
                key="workspace_pdf_optimizer",
                use_container_width=True,
                on_click=navigate_to,
                args=("PDF Optimizer",),
            )

    st.write("")

    row2 = st.columns(3)

    with row2[0]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-excel">📊📈</div>')
            st.markdown("### Excel Optimizer")
            st.caption("Optimize workbooks and remove empty rows.")
            st.markdown("**EXCEL WORKBOOKS**")
            st.button(
                "Open workspace →",
                key="workspace_excel_optimizer",
                use_container_width=True,
                on_click=navigate_to,
                args=("Excel Optimizer",),
            )

    with row2[1]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-size">📐💾</div>')
            st.markdown("### File Size Calculator")
            st.caption("Convert file sizes and calculate reductions.")
            st.markdown("**KB · MB · GB**")
            st.button(
                "Open workspace →",
                key="workspace_file_size",
                use_container_width=True,
                on_click=navigate_to,
                args=("File Size Calculator",),
            )

    with row2[2]:
        with st.container(border=True):
            st.html('<div class="tool-visual visual-about">✨🚀</div>')
            st.markdown("### About Project")
            st.caption("Discover the tools and technology behind the app.")
            st.markdown("**PROJECT OVERVIEW**")
            st.button(
                "Explore project →",
                key="workspace_about",
                use_container_width=True,
                on_click=navigate_to,
                args=("About Project",),
            )

    st.write("")
    st.write("")

    st.html("""
    <div style="
        background: rgba(255,255,255,0.78);
        border: 1px solid #E2E8F0;
        border-radius: 20px;
        padding: 24px;
        margin-top: 8px;
    ">
        <div style="
            color: #172554;
            font-size: 20px;
            font-weight: 750;
            margin-bottom: 8px;
        ">🚀 Get started in four simple steps</div>
        <div style="
            color: #64748B;
            font-size: 14px;
            line-height: 1.9;
        ">
            <b>01</b> &nbsp; Choose your tool<br>
            <b>02</b> &nbsp; Upload your file<br>
            <b>03</b> &nbsp; Configure and process<br>
            <b>04</b> &nbsp; Download your result
        </div>
    </div>
    """)


elif page == "Data Cleaning":

    page_header(
        "Data Cleaning Studio",
        "Upload, inspect, clean and download your datasets.",
    )

    st.caption("Supported formats: CSV and XLSX")

    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv", "xlsx"],
        key="data_cleaner_upload",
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

            st.markdown("### Dataset Statistics")

            missing_values = int(
                (
                    df.isna()
                    | df.apply(
                        lambda col: col.astype("string").str.strip().eq("")
                    )
                ).sum().sum()
            )

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Rows", f"{len(df):,}")
            c2.metric("Total Columns", f"{len(df.columns):,}")
            c3.metric("Missing Values", f"{missing_values:,}")

            st.divider()

            st.markdown("### Original Dataset")

            st.dataframe(
                df.head(100),
                use_container_width=True,
                height=300,
            )

            if st.button(
                "Clean My Data",
                type="primary",
                use_container_width=True,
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
                st.markdown("### Cleaning Results")

                c1, c2, c3 = st.columns(3)

                c1.metric("Original Rows", len(df))
                c2.metric("Cleaned Rows", len(cleaned_df))
                c3.metric(
                    "Rows Removed",
                    len(df) - len(cleaned_df),
                )

                tab1, tab2 = st.tabs(
                    ["Cleaned Data", "Cleaning Report"]
                )

                with tab1:
                    st.dataframe(
                        cleaned_df.head(100),
                        use_container_width=True,
                        height=350,
                    )

                with tab2:
                    if report:
                        for item in report:
                            st.write("✅", item)
                    else:
                        st.success("No cleaning changes were required.")

                st.divider()

                st.markdown("### Download Cleaned Dataset")

                c1, c2 = st.columns(2)

                csv_data = cleaned_df.to_csv(
                    index=False
                ).encode("utf-8")

                with c1:
                    st.download_button(
                        "Download CSV",
                        data=csv_data,
                        file_name="cleaned_data.csv",
                        mime="text/csv",
                        use_container_width=True,
                    )

                excel_buffer = io.BytesIO()

                cleaned_df.to_excel(
                    excel_buffer,
                    index=False,
                    engine="openpyxl",
                )

                with c2:
                    st.download_button(
                        "Download Excel",
                        data=excel_buffer.getvalue(),
                        file_name="cleaned_data.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        use_container_width=True,
                    )

        except Exception as exc:
            st.error(f"Unable to process this file: {exc}")


# --------------------------------------------------
# PHOTO RESIZER
# --------------------------------------------------

elif page == "Photo Resizer":

    page_header(
        "Photo Resizer & Compressor",
        "Resize and compress images while preserving their aspect ratio.",
    )

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "webp"],
        key="photo_upload",
    )

    if uploaded_file is not None:

        st.markdown("### Original Image")

        st.image(
            uploaded_file,
            use_container_width=True,
        )

        st.caption(
            f"Original file size: {format_file_size(uploaded_file.size)}"
        )

        st.divider()

        st.markdown("### Compression Settings")

        c1, c2 = st.columns(2)

        with c1:
            max_width = st.number_input(
                "Maximum width (pixels)",
                min_value=100,
                max_value=10000,
                value=1920,
            )

            quality = st.slider(
                "Image quality",
                min_value=10,
                max_value=100,
                value=80,
            )

        with c2:
            max_height = st.number_input(
                "Maximum height (pixels)",
                min_value=100,
                max_value=10000,
                value=1080,
            )

            output_format = st.selectbox(
                "Output format",
                ["JPEG", "WEBP", "PNG"],
            )

        if st.button(
            "Resize & Compress Photo",
            type="primary",
            use_container_width=True,
        ):

            try:
                with st.spinner("Processing your image..."):

                    output, new_dimensions = resize_photo(
                        uploaded_file,
                        max_width=int(max_width),
                        max_height=int(max_height),
                        quality=quality,
                        output_format=output_format,
                    )

                    result_data = output.getvalue()

                    st.session_state["photo_result"] = result_data
                    st.session_state["photo_dimensions"] = new_dimensions
                    st.session_state["photo_name"] = uploaded_file.name
                    st.session_state["photo_original_size"] = uploaded_file.size

                st.success("Photo processed successfully!")

            except Exception as exc:
                st.error(f"Unable to process photo: {exc}")

        if "photo_result" in st.session_state:

            result_data = st.session_state["photo_result"]
            original_size = st.session_state["photo_original_size"]
            compressed_size = len(result_data)

            st.divider()
            st.markdown("### Processing Results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Original Size",
                format_file_size(original_size),
            )

            c2.metric(
                "Processed Size",
                format_file_size(compressed_size),
            )

            c3.metric(
                "Size Reduction",
                f"{calculate_savings(original_size, compressed_size):.1f}%",
            )

            st.caption(
                f"New dimensions: {st.session_state['photo_dimensions'][0]} × "
                f"{st.session_state['photo_dimensions'][1]} pixels"
            )

            st.download_button(
                "Download Resized Photo",
                data=result_data,
                file_name=f"resized_photo.{output_format.lower()}",
                mime=f"image/{output_format.lower()}",
                use_container_width=True,
            )


# --------------------------------------------------
# PDF OPTIMIZER
# --------------------------------------------------

elif page == "PDF Optimizer":

    page_header(
        "PDF Optimizer",
        "Process PDF files and compare their original and processed sizes.",
    )

    st.info(
        "This tool performs basic PDF rewriting. It does not guarantee "
        "a smaller file size. Some PDFs may become larger."
    )

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"],
        key="pdf_upload",
    )

    if uploaded_file is not None:

        st.caption(
            f"Original size: {format_file_size(uploaded_file.size)}"
        )

        if st.button(
            "Process PDF",
            type="primary",
            use_container_width=True,
        ):

            try:
                with st.spinner("Processing your PDF..."):

                    output = optimize_pdf(uploaded_file)
                    result_data = output.getvalue()

                    st.session_state["pdf_result"] = result_data
                    st.session_state["pdf_original_size"] = uploaded_file.size

                st.success("PDF processing completed!")

            except Exception as exc:
                st.error(f"Unable to process this PDF: {exc}")

        if "pdf_result" in st.session_state:

            result_data = st.session_state["pdf_result"]
            original_size = st.session_state["pdf_original_size"]
            processed_size = len(result_data)

            st.divider()
            st.markdown("### Processing Results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Original Size",
                format_file_size(original_size),
            )

            c2.metric(
                "Processed Size",
                format_file_size(processed_size),
            )

            c3.metric(
                "Size Reduction",
                f"{calculate_savings(original_size, processed_size):.1f}%",
            )

            st.download_button(
                "Download Processed PDF",
                data=result_data,
                file_name="processed_document.pdf",
                mime="application/pdf",
                use_container_width=True,
            )


# --------------------------------------------------
# EXCEL OPTIMIZER
# --------------------------------------------------

elif page == "Excel Optimizer":

    page_header(
        "Excel Optimizer",
        "Process Excel workbooks and optionally remove empty rows.",
    )

    st.info(
        "Saving a workbook again does not guarantee a smaller file size. "
        "It may affect unsupported Excel features."
    )

    uploaded_file = st.file_uploader(
        "Upload your Excel workbook",
        type=["xlsx"],
        key="excel_upload",
    )

    if uploaded_file is not None:

        st.caption(
            f"Original size: {format_file_size(uploaded_file.size)}"
        )

        remove_empty_rows = st.checkbox(
            "Remove completely empty rows",
            value=False,
        )

        if st.button(
            "Optimize Excel",
            type="primary",
            use_container_width=True,
        ):

            try:
                with st.spinner("Processing your workbook..."):

                    output = optimize_excel(
                        uploaded_file,
                        remove_empty_rows=remove_empty_rows,
                    )

                    result_data = output.getvalue()

                    st.session_state["excel_result"] = result_data
                    st.session_state["excel_original_size"] = uploaded_file.size

                st.success("Excel processing completed!")

            except Exception as exc:
                st.error(f"Unable to process workbook: {exc}")

        if "excel_result" in st.session_state:

            result_data = st.session_state["excel_result"]
            original_size = st.session_state["excel_original_size"]
            processed_size = len(result_data)

            st.divider()
            st.markdown("### Processing Results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Original Size",
                format_file_size(original_size),
            )

            c2.metric(
                "Processed Size",
                format_file_size(processed_size),
            )

            c3.metric(
                "Size Reduction",
                f"{calculate_savings(original_size, processed_size):.1f}%",
            )

            st.download_button(
                "Download Processed Excel",
                data=result_data,
                file_name="optimized_workbook.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )


# --------------------------------------------------
# FILE SIZE CALCULATOR
# --------------------------------------------------

elif page == "File Size Calculator":

    page_header(
        "File Size Calculator",
        "Convert file sizes and calculate the reduction needed to reach a target size.",
    )

    tab1, tab2 = st.tabs(
        ["Unit Converter", "Target Size Calculator"]
    )

    with tab1:

        st.markdown("### Convert File Size")

        c1, c2, c3 = st.columns(3)

        with c1:
            value = st.number_input(
                "Enter value",
                min_value=0.0,
                value=1.0,
            )

        with c2:
            from_unit = st.selectbox(
                "From",
                ["KB", "MB", "GB"],
            )

        with c3:
            to_unit = st.selectbox(
                "To",
                ["KB", "MB", "GB"],
                index=1,
            )

        if st.button(
            "Convert Size",
            type="primary",
            use_container_width=True,
        ):

            result = convert_file_size(
                value,
                from_unit,
                to_unit,
            )

            st.success(
                f"{value:g} {from_unit} = {result:,.4f} {to_unit}"
            )

    with tab2:

        st.markdown("### Calculate Required Reduction")

        c1, c2 = st.columns(2)

        with c1:
            original_mb = st.number_input(
                "Original file size (MB)",
                min_value=0.01,
                value=20.0,
            )

        with c2:
            target_mb = st.number_input(
                "Target file size (MB)",
                min_value=0.0,
                value=5.0,
            )

        if st.button(
            "Calculate Reduction",
            type="primary",
            use_container_width=True,
        ):

            if target_mb > original_mb:
                st.warning(
                    "Your target size is larger than the original size. "
                    "No size reduction is required."
                )

            else:
                reduction_mb, percentage = target_size_savings(
                    original_mb,
                    target_mb,
                )

                c1, c2 = st.columns(2)

                c1.metric(
                    "Required Reduction",
                    f"{reduction_mb:.2f} MB",
                )

                c2.metric(
                    "Reduction Percentage",
                    f"{percentage:.1f}%",
                )


# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    page_header(
        "About File Tools Studio",
        "A collection of practical tools for everyday file management.",
    )

    st.markdown("### Project Overview")

    st.write(
        "File Tools Studio is a Python-based application designed to "
        "clean datasets, resize images, process PDFs, process Excel "
        "workbooks and calculate file sizes."
    )

    st.divider()

    st.markdown("### Available Features")

    features = [
        "CSV and Excel data cleaning",
        "Photo resizing and compression",
        "Basic PDF rewriting",
        "Excel workbook processing",
        "File size conversion",
        "Target size calculations",
    ]

    for feature in features:
        st.write("✓", feature)

    st.divider()

    st.markdown("### Technologies Used")

    st.write(
        "Python · Streamlit · Pandas · Pillow · PyPDF · OpenPyXL · Unittest"
    )

    st.divider()

    st.markdown("### Developer")

    st.write("Developed as a Python portfolio project.")


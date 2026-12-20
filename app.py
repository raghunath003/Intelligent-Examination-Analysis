
import os
import streamlit as st
import pandas as pd

from modules.pdf_extractor import extract_text_from_pdf
from modules.question_extractor import extract_questions
from modules.difficulty_analysis import analyze_difficulty
from modules.cognitive_analysis import analyze_bloom
from modules.quality_analysis import analyze_quality
from modules.duplicate_detection import detect_duplicates
from modules.report_generator import generate_report


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Intelligent Examination Analysis",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None

if "duplicates" not in st.session_state:
    st.session_state.duplicates = []

if "quality_data" not in st.session_state:
    st.session_state.quality_data = []

if "extracted_text" not in st.session_state:
    st.session_state.extracted_text = ""


# ==========================================
# MAIN TITLE
# ==========================================

st.title("📚 Intelligent Examination Analysis System")

st.write(
    "AI-Based Examination Question Paper Analysis"
)

st.divider()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Home",
        "Upload Question Paper",
        "Analysis Dashboard",
        "Quality Analysis",
        "Duplicate Detection",
        "Reports"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if menu == "Home":

    st.header("Welcome!")

    st.write(
        """
        This system analyses examination question papers
        using automated PDF extraction and question analysis.
        """
    )

    st.subheader("Project Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📄 PDF Question Paper Extraction")
        st.info("🔍 Automatic Question Detection")
        st.info("📊 Difficulty Level Analysis")

    with col2:
        st.info("🧠 Bloom's Taxonomy Classification")
        st.info("✅ Question Quality Analysis")
        st.info("🔁 Duplicate Question Detection")

    st.success(
        "Upload a question paper to start the analysis."
    )


# ==========================================
# PDF UPLOAD PAGE
# ==========================================

elif menu == "Upload Question Paper":

    st.header("📄 Upload PDF Question Paper")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("PDF uploaded successfully!")

        if st.button("Analyse Question Paper"):

            try:

                with st.spinner("Extracting PDF text..."):

                    extracted_text = extract_text_from_pdf(
                        uploaded_file
                    )

                if not isinstance(extracted_text, str):
                    extracted_text = str(extracted_text)

                if extracted_text.startswith("ERROR:"):
                    st.error(extracted_text)

                elif not extracted_text.strip():

                    st.warning(
                        "No text found. This PDF may be scanned "
                        "and require OCR."
                    )

                else:

                    st.session_state.extracted_text = extracted_text

                    st.success(
                        "PDF text extracted successfully!"
                    )

                    with st.expander("View Extracted Text"):
                        st.text_area(
                            "Extracted PDF Content",
                            extracted_text,
                            height=250
                        )

                    with st.spinner("Analysing questions..."):

                        questions = extract_questions(
                            extracted_text
                        )

                        if not questions:

                            st.warning(
                                "No questions detected in this PDF."
                            )

                        else:

                            results = []
                            quality_results = []

                            for question in questions:

                                difficulty = analyze_difficulty(
                                    question
                                )

                                bloom = analyze_bloom(
                                    question
                                )

                                quality = analyze_quality(
                                    question
                                )

                                results.append({
                                    "Question": question,
                                    "Difficulty": difficulty,
                                    "Bloom Level": bloom,
                                    "Quality Score": quality["score"],
                                    "Quality": quality["quality"]
                                })

                                quality_results.append({
                                    "Question": question,
                                    **quality
                                })

                            df = pd.DataFrame(results)

                            duplicates = detect_duplicates(
                                questions
                            )

                            # Save analysis results
                            st.session_state.analysis_data = df

                            st.session_state.quality_data = quality_results

                            st.session_state.duplicates = duplicates

                    st.success(
                        f"Successfully detected {len(questions)} questions!"
                    )

            except Exception as e:

                st.error(
                    f"Analysis Error: {str(e)}"
                )


    # Display previous analysis in this session
    if st.session_state.analysis_data is not None:

        st.divider()

        st.header("Automatic Question Detection")

        df = st.session_state.analysis_data

        st.success(
            f"Detected {len(df)} questions!"
        )

        for i, row in df.iterrows():

            with st.expander(
                f"Question {i + 1}"
            ):

                st.write(row["Question"])

                st.write(
                    "**Difficulty:**",
                    row["Difficulty"]
                )

                st.write(
                    "**Bloom's Taxonomy:**",
                    row["Bloom Level"]
                )

                st.write(
                    "**Quality:**",
                    row["Quality"],
                    f"({row['Quality Score']}/100)"
                )

        st.subheader("Question Analysis Table")

        st.dataframe(
            df,
            use_container_width=True
        )


# ==========================================
# ANALYSIS DASHBOARD
# ==========================================

elif menu == "Analysis Dashboard":

    st.header("📊 Examination Analysis Dashboard")

    df = st.session_state.analysis_data

    if df is not None and not df.empty:

        total = len(df)

        easy = int(
            (df["Difficulty"] == "Easy").sum()
        )

        medium = int(
            (df["Difficulty"] == "Medium").sum()
        )

        hard = int(
            (df["Difficulty"] == "Hard").sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Questions", total)

        col2.metric("Easy", easy)

        col3.metric("Medium", medium)

        col4.metric("Hard", hard)

        st.divider()

        st.subheader("Difficulty Distribution")

        difficulty_counts = df["Difficulty"].value_counts()

        st.bar_chart(
            difficulty_counts.reindex(
                ["Easy", "Medium", "Hard"],
                fill_value=0
            )
        )

        st.subheader("Bloom's Taxonomy Distribution")

        bloom_order = [
            "Remember",
            "Understand",
            "Apply",
            "Analyze",
            "Evaluate",
            "Create"
        ]

        bloom_counts = df["Bloom Level"].value_counts()

        st.bar_chart(
            bloom_counts.reindex(
                bloom_order,
                fill_value=0
            )
        )

        st.subheader("Question Quality")

        average_score = df["Quality Score"].mean()

        st.metric(
            "Average Quality Score",
            f"{average_score:.1f}/100"
        )

    else:

        st.info(
            "Please upload and analyse a question paper first."
        )


# ==========================================
# QUESTION QUALITY ANALYSIS
# ==========================================

elif menu == "Quality Analysis":

    st.header("✅ Question Quality Analysis")

    quality_data = st.session_state.quality_data

    if quality_data:

        for i, item in enumerate(quality_data, 1):

            with st.expander(
                f"Question {i}"
            ):

                st.write(item["Question"])

                st.metric(
                    "Quality Score",
                    f"{item['score']}/100"
                )

                st.write(
                    "**Quality Level:**",
                    item["quality"]
                )

                st.write("**Observations:**")

                for issue in item["issues"]:

                    st.write("- " + issue)

    else:

        st.info(
            "Upload a question paper first."
        )


# ==========================================
# DUPLICATE QUESTION DETECTION
# ==========================================

elif menu == "Duplicate Detection":

    st.header("🔍 Duplicate Question Detection")

    duplicates = st.session_state.duplicates

    if st.session_state.analysis_data is None:

        st.info(
            "Please upload a question paper first."
        )

    elif duplicates:

        st.warning(
            f"Found {len(duplicates)} possible duplicate pairs."
        )

        for i, item in enumerate(duplicates, 1):

            st.subheader(
                f"Duplicate Pair {i}"
            )

            st.write(
                "**Question 1:**",
                item["Question 1"]
            )

            st.write(
                "**Question 2:**",
                item["Question 2"]
            )

            st.metric(
                "Similarity",
                f"{item['Similarity']}%"
            )

            st.divider()

    else:

        st.success(
            "No possible duplicate questions found."
        )


# ==========================================
# REPORT GENERATION
# ==========================================

elif menu == "Reports":

    st.header("📄 Examination Analysis Reports")

    df = st.session_state.analysis_data

    if df is not None and not df.empty:

        st.success(
            "Analysis data is available!"
        )

        st.subheader("Report Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Questions",
            len(df)
        )

        col2.metric(
            "Average Quality",
            f"{df['Quality Score'].mean():.1f}/100"
        )

        col3.metric(
            "Possible Duplicates",
            len(st.session_state.duplicates)
        )

        st.divider()

        st.subheader("Difficulty Distribution")

        st.bar_chart(
            df["Difficulty"].value_counts()
        )

        st.subheader("Bloom's Taxonomy Distribution")

        st.bar_chart(
            df["Bloom Level"].value_counts()
        )

        st.subheader("Question Analysis Table")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.divider()

        st.subheader("Download Reports")

        # CSV REPORT
        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download CSV Report",
            data=csv_data,
            file_name="examination_analysis.csv",
            mime="text/csv"
        )

        # PDF REPORT
        if st.button("📄 Generate PDF Report"):

            try:

                os.makedirs(
                    "reports",
                    exist_ok=True
                )

                output_path = os.path.join(
                    "reports",
                    "examination_analysis_report.pdf"
                )

                generate_report(
                    df,
                    st.session_state.duplicates,
                    output_path
                )

                with open(
                    output_path,
                    "rb"
                ) as pdf_file:

                    pdf_data = pdf_file.read()

                st.session_state.pdf_report = pdf_data

                st.success(
                    "PDF report generated successfully!"
                )

            except Exception as e:

                st.error(
                    f"PDF generation failed: {str(e)}"
                )

        # DOWNLOAD GENERATED PDF
        if "pdf_report" in st.session_state:

            st.download_button(
                label="⬇️ Download PDF Report",
                data=st.session_state.pdf_report,
                file_name="Examination_Analysis_Report.pdf",
                mime="application/pdf"
            )

    else:

        st.warning(
            "Please upload and analyse a question paper first."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Intelligent Examination Analysis System | "
    "Academic Project Prototype"
)

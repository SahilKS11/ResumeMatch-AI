
import streamlit as st

from pypdf import PdfReader

from src.skill_extractor import extract_skills
from src.job_matcher import compare_resume_to_job
from src.semantic_matcher import calculate_semantic_similarity
from src.recommendations import generate_recommendations


# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="ResumeMatch AI",
    page_icon="📄",
    layout="wide"
)


# =========================================
# 2. CUSTOM CSS
# =========================================

st.markdown("""
<style>

.stApp {
    background-color: #0e1117;
    color: #ffffff;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(135deg, #172554, #312e81);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 30px;
    border: 1px solid #4338ca;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 12px;
}

.hero p {
    color: #c7d2fe;
    font-size: 16px;
}

.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

div[data-testid="stMetric"] {
    background: #1c2333;
    border: 1px solid #303b52;
    padding: 20px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #a5b4fc;
}

div[data-testid="stMetricValue"] {
    color: white;
}

div.stButton > button {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: bold;
}

div.stButton > button:hover {
    border: 1px solid #a5b4fc;
    color: white;
}

div[data-testid="stFileUploader"] {
    background-color: #1c2333;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# 3. SIDEBAR
# =========================================

with st.sidebar:

    st.title("📄 ResumeMatch AI")

    st.caption("AI-Powered Career Assistant")

    st.divider()

    st.markdown("### Navigation")

    st.markdown("🏠 Resume Analyzer")
    st.markdown("📊 Match Dashboard")
    st.markdown("🎯 Skill Recommendations")

    st.divider()

    st.info(
        "Upload your resume and discover "
        "how well it matches a job."
    )

    st.caption("Version 1.0")


# =========================================
# 4. HERO SECTION
# =========================================

st.markdown("""
<div class="hero">
<h1>🚀 ResumeMatch AI</h1>
<p>Smart Resume Analysis & Job Matching Platform</p>
<p>
Discover your strengths. Identify skill gaps.
Move closer to your dream job.
</p>
</div>
""", unsafe_allow_html=True)


# =========================================
# 5. RESUME UPLOAD
# =========================================

st.markdown(
    '<div class="section-title">📄 Upload Your Resume</div>',
    unsafe_allow_html=True
)

upload_col, info_col = st.columns([2, 1])

with upload_col:

    uploaded_file = st.file_uploader(
        "Choose your resume (PDF)",
        type=["pdf"]
    )

with info_col:

    st.info(
        "Supported format: PDF\n\n"
        "Upload a text-based PDF for best results."
    )


# =========================================
# 6. PROCESS RESUME
# =========================================

if uploaded_file is not None:

    try:

        pdf_reader = PdfReader(uploaded_file)

        resume_text = ""

        for page in pdf_reader.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        if resume_text.strip():

            st.success("✅ Resume uploaded successfully!")

            # Extract skills

            detected_skills = extract_skills(resume_text)

            # Resume overview

            st.markdown(
                '<div class="section-title">🧠 Resume Overview</div>',
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "📄 Total Pages",
                len(pdf_reader.pages)
            )

            col2.metric(
                "🧠 Skills Detected",
                len(detected_skills)
            )

            col3.metric(
                "📝 Extracted Characters",
                len(resume_text)
            )

            # Detected skills

            with st.expander("🔍 View Detected Skills"):

                if detected_skills:
                    st.write(", ".join(detected_skills))
                else:
                    st.warning("No recognized skills found.")

            # Resume text

            with st.expander("📋 View Extracted Resume Text"):

                st.text_area(
                    "Resume Content",
                    resume_text,
                    height=250
                )

            # =================================
            # 7. JOB DESCRIPTION
            # =================================

            st.divider()

            st.markdown(
                '<div class="section-title">💼 Job Description</div>',
                unsafe_allow_html=True
            )

            job_description = st.text_area(
                "Paste the job description below",
                height=200,
                placeholder=(
                    "Example: We are looking for a Python "
                    "Developer with SQL, Machine Learning, "
                    "and Data Analysis skills..."
                ),
                key="job_description"
            )

            # =================================
            # 8. ANALYZE JOB MATCH
            # =================================

            if st.button(
                "🔍 Analyze My Resume",
                use_container_width=True
            ):

                if job_description.strip():

                    with st.spinner(
                        "AI is analyzing your resume..."
                    ):

                        # Keyword-based skill comparison

                        result = compare_resume_to_job(
                            resume_text,
                            job_description
                        )

                        # Semantic AI similarity

                        semantic_score = calculate_semantic_similarity(
                            resume_text,
                            job_description
                        )

                        # Save results

                        st.session_state["analysis_result"] = result

                        st.session_state["semantic_score"] = semantic_score

                        st.session_state["analyzed_resume"] = uploaded_file.name

                    st.success("Analysis completed successfully!")

                else:

                    st.warning(
                        "Please enter a job description first."
                    )

            # =================================
            # 9. MATCH ANALYSIS DASHBOARD
            # =================================

            if (
                "analysis_result" in st.session_state
                and st.session_state.get("analyzed_resume") == uploaded_file.name
            ):

                result = st.session_state["analysis_result"]

                score = result["match_percentage"]

                semantic_score = st.session_state["semantic_score"]

                matched = result["matched_skills"]

                missing = result["missing_skills"]

                total = len(result["job_skills"])

                st.divider()

                st.markdown(
                    '<div class="section-title">📊 Match Analysis Dashboard</div>',
                    unsafe_allow_html=True
                )

                # Metric cards

                c1, c2, c3, c4 = st.columns(4)

                c1.metric(
                    "🎯 Skill Match",
                    f"{score}%"
                )

                c2.metric(
                    "🤖 AI Similarity",
                    f"{semantic_score}%"
                )

                c3.metric(
                    "✅ Matched Skills",
                    len(matched)
                )

                c4.metric(
                    "❌ Missing Skills",
                    len(missing)
                )

                # Skill match progress

                st.subheader("Overall Skill Match")

                st.progress(
                    max(0.0, min(1.0, score / 100))
                )

                st.caption(
                    f"You matched {len(matched)} out of "
                    f"{total} identified job skills."
                )

                # AI similarity progress

                st.subheader("AI Semantic Similarity")

                st.progress(
                    max(0.0, min(1.0, semantic_score / 100))
                )

                st.caption(
                    "This score measures text similarity using "
                    "Sentence Transformers. It is not a hiring "
                    "probability or a job suitability guarantee."
                )

                # =================================
                # 10. MATCHED AND MISSING SKILLS
                # =================================

                st.divider()

                left, right = st.columns(2)

                with left:

                    st.subheader("✅ Matched Skills")

                    if matched:

                        for skill in matched:
                            st.success(f"✓ {skill}")

                    else:

                        st.info("No matching skills found.")

                with right:

                    st.subheader("❌ Missing Skills")

                    if missing:

                        for skill in missing:
                            st.warning(f"• {skill}")

                    else:

                        st.success(
                            "All identified skills matched!"
                        )

                # =================================
                # 11. SKILL IMPROVEMENT RECOMMENDATIONS
                # =================================

                st.divider()

                st.markdown(
                    '<div class="section-title">🎯 Skill Improvement Recommendations</div>',
                    unsafe_allow_html=True
                )

                suggestions = generate_recommendations(missing)

                if suggestions:

                    st.write(
                        "Here are some recommendations to improve your skills:"
                    )

                    for skill, recommendation in suggestions.items():

                        with st.expander(f"📚 Learn {skill}"):

                            st.write(recommendation)

                else:

                    st.success(
                        "🎉 Great! No missing skills. "
                        "Your resume matches all identified job skills."
                    )

                # =================================
                # 12. FINAL INFORMATION
                # =================================

                st.divider()

                if total == 0:

                    st.warning(
                        "No recognized skills were found "
                        "in the job description. "
                        "Please provide a relevant job description."
                    )

                st.caption(
                    "Skill Match is based on identified technical "
                    "skills. AI Similarity measures semantic text "
                    "similarity. Both scores have different meanings."
                )

        else:

            st.warning(
                "No readable text found. "
                "This PDF may be scanned or image-based."
            )

    except Exception as e:

        st.error(f"Error reading resume: {e}")


else:

    st.info(
        "👆 Upload your PDF resume to get started."
    )


# =========================================
# 13. FOOTER
# =========================================

st.divider()

st.markdown(
    "<p style='text-align:center;color:#94a3b8;'>"
    "ResumeMatch AI | Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)

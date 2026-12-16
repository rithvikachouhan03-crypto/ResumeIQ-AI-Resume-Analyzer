
import streamlit as st
import plotly.graph_objects as go

from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from analyzer import calculate_match, find_missing_skills
from recommendations import generate_recommendations
from report_generator import generate_pdf_report
from resume_quality import check_resume_quality
from job_recommender import recommend_job_roles


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ResumeIQ | AI Career Assistant",
    page_icon="💜",
    layout="wide"
)


# ==========================================
# PURPLE & LAVENDER THEME
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(
        135deg,
        #faf8ff 0%,
        #f2edff 50%,
        #ffffff 100%
    );
    color: #30234a;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

header {
    background: transparent !important;
}

.main-title {
    font-size: 43px;
    font-weight: 800;
    color: #5636a8;
    letter-spacing: -1.5px;
}

.subtitle {
    color: #786b91;
    font-size: 16px;
    line-height: 1.7;
}

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: #5636a8;
    margin-bottom: 10px;
}

div[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #eee6ff 0%,
        #f8f5ff 100%
    );
    border-right: 1px solid #e3d7ff;
}

div[data-testid="stSidebar"] h1 {
    color: #5935a8;
}

div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e8ddff;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(91, 57, 165, 0.06);
}

div[data-testid="stMetricValue"] {
    color: #6843bc;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(
        90deg,
        #7651d5,
        #a17be9
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #5836a8;
    color: white;
    border: none;
    transform: translateY(-2px);
}

.stDownloadButton > button {
    background: #eee6ff;
    color: #5935a8;
    border: 1px solid #d8c8ff;
    border-radius: 12px;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #dfd0ff;
    color: #5935a8;
}

.stTextArea textarea,
.stTextInput input {
    background-color: white;
    border: 1px solid #dfd2fa;
    border-radius: 12px;
}

div[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #a88ae6;
    border-radius: 14px;
    padding: 15px;
}

div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #e8ddff;
    border-radius: 12px;
}

.stProgress > div > div > div > div {
    background-color: #8b68d7;
}

hr {
    border-color: #e6dcf8;
}

.small-caption {
    color: #827495;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("💜 ResumeIQ")

    st.caption("YOUR AI CAREER COMPANION")

    st.divider()

    st.markdown("### ✨ Dashboard")

    st.markdown("""
    - 🏠 Resume Analyzer
    - 📊 Skills Analytics
    - 🔍 Resume Quality
    - 💼 Job Suggestions
    - 💡 Learning Roadmap
    - 📥 Download Report
    """)

    st.divider()

    st.markdown("### About ResumeIQ")

    st.write(
        "ResumeIQ helps students and job seekers "
        "understand their resume, discover skill gaps "
        "and explore career opportunities."
    )

    st.divider()

    st.caption("Made with Python & Streamlit 💜")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">ResumeIQ ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent career companion. '
    'Analyze your resume, discover your strengths '
    'and unlock new career opportunities.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

st.info(
    "💜 Upload your resume and a job description "
    "to get your personalized career analysis."
)


# ==========================================
# INPUT SECTION
# ==========================================

st.markdown(
    '<div class="section-title">📂 Upload Your Documents</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        help="Upload a text-based PDF resume."
    )

with col2:

    job_description = st.text_area(
        "Paste your target job description",
        height=150,
        placeholder="Paste the job requirements here..."
    )

st.write("")


# ==========================================
# ANALYZE BUTTON
# ==========================================

analyze_button = st.button(
    "✨ Analyze My Resume",
    use_container_width=True
)


# ==========================================
# ANALYSIS
# ==========================================

if analyze_button:

    if uploaded_file is None:

        st.warning("Please upload your resume first.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        with st.spinner("✨ Your resume is being analyzed..."):

            resume_text = extract_text_from_pdf(uploaded_file)

            if resume_text.startswith("Error reading PDF:"):

                st.error(resume_text)

            elif not resume_text.strip():

                st.error(
                    "No readable text found. "
                    "Please upload a text-based PDF."
                )

            else:

                # ==================================
                # DATA ANALYSIS
                # ==================================

                resume_skills = extract_skills(resume_text)

                required_skills = extract_skills(
                    job_description
                )

                match = calculate_match(
                    resume_text,
                    job_description
                )

                missing_skills = find_missing_skills(
                    resume_skills,
                    required_skills
                )

                recommendations = generate_recommendations(
                    missing_skills
                )

                quality_results = check_resume_quality(
                    resume_text
                )

                job_roles = recommend_job_roles(
                    resume_skills
                )


                # ==================================
                # DASHBOARD
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '📊 Your Analysis Dashboard'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.write("")


                # ==================================
                # METRIC CARDS
                # ==================================

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "Resume Match",
                        f"{match}%"
                    )

                with c2:
                    st.metric(
                        "Skills Identified",
                        len(resume_skills)
                    )

                with c3:
                    st.metric(
                        "Missing Skills",
                        len(missing_skills)
                    )


                # ==================================
                # SKILL ANALYTICS
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '📈 Interactive Skill Analytics'
                    '</div>',
                    unsafe_allow_html=True
                )

                fig_gauge = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=match,
                        title={
                            "text": "Resume Match Score",
                            "font": {
                                "color": "#5935a8",
                                "size": 18
                            }
                        },
                        number={
                            "suffix": "%",
                            "font": {
                                "color": "#7651d5"
                            }
                        },
                        gauge={
                            "axis": {
                                "range": [0, 100]
                            },
                            "bar": {
                                "color": "#8b68d7"
                            },
                            "bgcolor": "#f5efff",
                            "steps": [
                                {
                                    "range": [0, 40],
                                    "color": "#fce4ec"
                                },
                                {
                                    "range": [40, 70],
                                    "color": "#fff0cc"
                                },
                                {
                                    "range": [70, 100],
                                    "color": "#e5d9ff"
                                }
                            ]
                        }
                    )
                )

                fig_gauge.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    height=300,
                    margin=dict(
                        l=30, r=30, t=50, b=20
                    )
                )

                st.plotly_chart(
                    fig_gauge,
                    use_container_width=True
                )


                # ==================================
                # SKILLS BAR CHART
                # ==================================

                fig_skills = go.Figure(
                    data=[
                        go.Bar(
                            x=[
                                "Skills Found",
                                "Missing Skills"
                            ],
                            y=[
                                len(resume_skills),
                                len(missing_skills)
                            ],
                            text=[
                                len(resume_skills),
                                len(missing_skills)
                            ],
                            textposition="auto",
                            marker_color=[
                                "#8b68d7",
                                "#e6a2c4"
                            ]
                        )
                    ]
                )

                fig_skills.update_layout(
                    title="Skills Overview",
                    yaxis_title="Number of Skills",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#5935a8",
                    showlegend=False
                )

                st.plotly_chart(
                    fig_skills,
                    use_container_width=True
                )


                # ==================================
                # SKILL GAP DOUGHNUT
                # ==================================

                if resume_skills or missing_skills:

                    fig_pie = go.Figure(
                        data=[
                            go.Pie(
                                labels=[
                                    "Skills Found",
                                    "Missing Skills"
                                ],
                                values=[
                                    len(resume_skills),
                                    len(missing_skills)
                                ],
                                hole=0.55,
                                marker=dict(
                                    colors=[
                                        "#8b68d7",
                                        "#e6a2c4"
                                    ]
                                )
                            )
                        ]
                    )

                    fig_pie.update_layout(
                        title="Skill Gap Analysis",
                        paper_bgcolor="rgba(0,0,0,0)",
                        font_color="#5935a8"
                    )

                    st.plotly_chart(
                        fig_pie,
                        use_container_width=True
                    )


                # ==================================
                # RESUME QUALITY CHECKER
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '🔍 Resume Quality Checker'
                    '</div>',
                    unsafe_allow_html=True
                )

                quality_score = quality_results[
                    "Quality Score"
                ]

                st.metric(
                    "Resume Quality Score",
                    f"{quality_score}%"
                )

                st.progress(
                    quality_score / 100
                )

                if quality_score >= 80:

                    st.success(
                        "Excellent! Your resume contains most "
                        "of the sections checked."
                    )

                elif quality_score >= 50:

                    st.warning(
                        "Your resume has room for improvement."
                    )

                else:

                    st.info(
                        "Consider adding more important "
                        "resume sections."
                    )

                st.markdown("#### Resume Checklist")

                for section, status in quality_results.items():

                    if section in [
                        "Quality Score",
                        "Word Count"
                    ]:
                        continue

                    if section == "Length Check":

                        label = (
                            "Recommended word count range "
                            "(200–1000)"
                        )

                    else:

                        label = section

                    if status:
                        st.success(f"✓ {label}")
                    else:
                        st.error(f"✗ {label}")

                st.caption(
                    f"Total words detected: "
                    f"{quality_results['Word Count']}"
                )


                # ==================================
                # JOB ROLE SUGGESTIONS
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '💼 Recommended Career Roles'
                    '</div>',
                    unsafe_allow_html=True
                )

                if job_roles:

                    for role in job_roles:

                        with st.expander(
                            f"✨ {role['role']} "
                            f"— {role['score']}% skill overlap"
                        ):

                            st.markdown("**Matching Skills**")

                            st.write(
                                ", ".join(
                                    role["matched_skills"]
                                )
                            )

                            st.markdown("**Skills to Develop**")

                            if role["missing_skills"]:

                                st.write(
                                    ", ".join(
                                        role["missing_skills"]
                                    )
                                )

                            else:

                                st.success(
                                    "All listed skills for this "
                                    "role were detected!"
                                )

                            st.progress(
                                role["score"] / 100
                            )

                else:

                    st.info(
                        "Not enough recognized skills to "
                        "suggest a role yet."
                    )


                # ==================================
                # COMPATIBILITY STATUS
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '🎯 Resume Compatibility'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.progress(
                    max(0.0, min(match / 100, 1.0))
                )

                if match >= 70:

                    st.success(
                        "Strong text similarity with "
                        "the job description!"
                    )

                elif match >= 40:

                    st.warning(
                        "Moderate text similarity. "
                        "Consider improving skill alignment."
                    )

                else:

                    st.info(
                        "Low text similarity. "
                        "Review the job requirements."
                    )


                # ==================================
                # SKILLS FOUND
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '✅ Skills Found in Your Resume'
                    '</div>',
                    unsafe_allow_html=True
                )

                if resume_skills:

                    st.write(
                        ", ".join(resume_skills)
                    )

                else:

                    st.info(
                        "No recognized skills found."
                    )


                # ==================================
                # MISSING SKILLS
                # ==================================

                st.markdown(
                    '<div class="section-title">'
                    '⚠️ Skills to Improve'
                    '</div>',
                    unsafe_allow_html=True
                )

                if missing_skills:

                    for skill in missing_skills:

                        st.markdown(f"- {skill}")

                else:

                    st.success(
                        "All recognized required skills "
                        "were found!"
                    )


                # ==================================
                # LEARNING RECOMMENDATIONS
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '💡 Personalized Learning Roadmap'
                    '</div>',
                    unsafe_allow_html=True
                )

                if recommendations:

                    for item in recommendations:

                        with st.expander(
                            f"📚 {item['skill']}"
                        ):

                            st.write(
                                item["suggestion"]
                            )

                else:

                    st.success(
                        "No additional skill recommendations "
                        "right now."
                    )


                # ==================================
                # PDF REPORT
                # ==================================

                st.divider()

                st.markdown(
                    '<div class="section-title">'
                    '📥 Download Your Analysis Report'
                    '</div>',
                    unsafe_allow_html=True
                )

                pdf_report = generate_pdf_report(
                    match,
                    resume_skills,
                    missing_skills,
                    recommendations
                )

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_report,
                    file_name="ResumeIQ_Analysis_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )


                # ==================================
                # DISCLAIMER
                # ==================================

                st.divider()

                st.caption(
                    "ResumeIQ uses keyword-based skill detection, "
                    "basic text similarity and rule-based checks. "
                    "Career role suggestions indicate skill overlap, "
                    "not guaranteed job suitability. "
                    "Always review the results yourself."
                )

                st.success(
                    "💜 Resume analysis completed successfully!"
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#88799f; padding:15px;">
        <b>ResumeIQ 💜</b><br>
        Your AI-Powered Career Companion<br>
        Built with Python and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)

import streamlit as st
import pandas as pd

# ────────────────────────────────────────────────
st.set_page_config(
    page_title="Kanyisa Tunyiswa | Computer Science Graduate",
    page_icon="👨‍💻",
    layout="wide"
)

# Hide Streamlit extras
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)

# ────────────────────────────────────────────────
st.title("Kanyisa Tunyiswa")

col1, col2 = st.columns([3, 2])

with col1:
    st.markdown("**Mthatha, Eastern Cape** • **083 964 2202** • **tunyiswak@gmail.com**")

    st.subheader("Professional Summary")
    st.markdown("""
    Recent BSc Computer Science graduate with hands-on experience in data management, student support, and administrative roles.  
    Strong in analytical thinking, database tools, IT troubleshooting, and user assistance.  
    Excellent communicator and team player, eager to contribute in tech-driven, service-oriented environments.
    """)

with col2:
    st.image("photo.jpg", caption="Kanyisa Tunyiswa", use_column_width=True)

# ────────────────────────────────────────────────
st.subheader("Education")

st.markdown("""
**BSc Computer Science**  
Walter Sisulu University • 2025  
• Key courses: Database Systems, Human-Computer Interaction, Software Engineering  
• Honours eligibility; pursuing BSc Honours (2027)

**Matric (Grade 12)**  
Nyangilizwe Senior Secondary School • 2015
""")

# ────────────────────────────────────────────────
st.subheader("Experience")

st.markdown("**Admissions & Registration Assistant** • Walter Sisulu University • 2025")
st.markdown("- Guided students through registration systems\n- Handled data verification, updates & electronic filing")

st.markdown("**Fieldwork Supervisor – Data Collection** • Statistics South Africa • 2022")
st.markdown("- Led field teams and ensured high data accuracy\n- Trained staff on capturing protocols")

st.markdown("**Educator Assistant (Maths & Social Sciences)** • Dept of Education • 2020–2021")
st.markdown("- Supported teaching, student guidance & grading\n- Assisted with lesson prep and admin tasks")

# ────────────────────────────────────────────────
st.subheader("Skills")

col_skills1, col_skills2 = st.columns(2)

with col_skills1:
    st.markdown("**Technical**")
    st.markdown("""
    • Microsoft Office (Word, Excel, PowerPoint)  
    • Database navigation & data retrieval  
    • IT troubleshooting & computer literacy  
    • Basic programming (Java, C++, HTML, C#, MATLAB)
    """)

with col_skills2:
    st.markdown("**Professional**")
    st.markdown("""
    • Communication & interpersonal skills  
    • User/student support & guidance  
    • Time management & attention to detail  
    • Teamwork & ability to work under pressure
    """)

st.markdown("**Languages** • isiXhosa (Native) • English (Fluent) • isiZulu (Conversational) • Sotho (Basic)")

# ────────────────────────────────────────────────
st.subheader("Projects & Portfolio")

st.caption("Add your projects here (CSV or describe below)")

uploaded = st.file_uploader("Upload CSV of projects (optional)", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)
    st.dataframe(df)
    kw = st.text_input("Quick filter", "")
    if kw:
        filtered = df[df.apply(lambda r: kw.lower() in ' '.join(r.astype(str)).lower(), axis=1)]
        st.dataframe(filtered)
else:
    st.info("No projects uploaded yet.:")
    sample = pd.DataFrame({
        "Project": ["Student Registration Tool", "Data Collection Dashboard", "Personal Portfolio"],
        "Tools": ["Python + Excel", "Pandas", "Streamlit"],
        "Year": ["2025", "2022", "2026"]
    })
    st.dataframe(sample)

# ────────────────────────────────────────────────
st.caption("Online Portfolio • Built with Streamlit • Updated 2026")
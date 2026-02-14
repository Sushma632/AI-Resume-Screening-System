# import streamlit as st
# import pdfplumber
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# st.title("AI Resume Screening System")

# uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
# job_desc = st.text_area("Paste Job Description")

# def extract_text_from_pdf(file):
#     text = ""
#     with pdfplumber.open(file) as pdf:
#         for page in pdf.pages:
#             text += page.extract_text()
#     return text

# if uploaded_file is not None and job_desc:
#     resume_text = extract_text_from_pdf(uploaded_file)

#     documents = [resume_text, job_desc]

#     tfidf = TfidfVectorizer()
#     tfidf_matrix = tfidf.fit_transform(documents)

#     similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
#     match_percentage = round(similarity[0][0] * 100, 2)

#     st.subheader(f"Match Percentage: {match_percentage}%")

#     if match_percentage > 70:
#         st.success("Great Match!")
#     elif match_percentage > 40:
#         st.warning("Average Match")
#     else:
#         st.error("Low Match")
import streamlit as st
import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Resume Screening System", page_icon="📄")

st.title("📄 AI Resume Screening System")
st.write("Upload your resume and compare it with a job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
job_desc = st.text_area("Paste Job Description Here")

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text

if uploaded_file is not None and job_desc:
    with st.spinner("Analyzing Resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)

        documents = [resume_text, job_desc]

        tfidf = TfidfVectorizer()
        tfidf_matrix = tfidf.fit_transform(documents)

        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        match_percentage = round(similarity[0][0] * 100, 2)

    st.subheader(f"Match Percentage: {match_percentage}%")

    if match_percentage > 70:
        st.success("Excellent Match!")
    elif match_percentage > 40:
        st.warning("Moderate Match")
    else:
        st.error("Low Match")
    skills = ["python", "machine learning", "sql", "data analysis", "deep learning", "django"]

    found_skills = []
    for skill in skills:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    st.subheader("🛠 Skills Found in Resume:")
    st.write(found_skills)


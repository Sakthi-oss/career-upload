import streamlit as st
import PyPDF2

# ========== PAGE CONFIG ==========
st.set_page_config(page_title="Career Launchpad", layout="wide")

# ========== SESSION STATE ==========
if 'analyzed' not in st.session_state:
    st.session_state.analyzed = False

# ========== DATA ==========
ALL_SKILLS = ['Python', 'Java', 'SQL', 'Git', 'JavaScript', 'HTML', 'CSS', 'Docker', 'React', 'C++', 'C']

ROADMAPS = {
    "Python": "📅 Day1: Variables → Day2: If/Else → Day3: Loops → Day4: Functions → Day5: Lists → Day6: Project → Day7: Practice",
    "SQL": "📅 Day1: SELECT → Day2: WHERE → Day3: JOIN → Day4: GROUP BY → Day5: INSERT/UPDATE → Day6: Subqueries → Day7: Real Queries",
    "Git": "📅 Day1: init → Day2: add → Day3: commit → Day4: push → Day5: pull → Day6: Branches → Day7: GitHub",
    "Java": "📅 Day1: Syntax → Day2: OOP → Day3: Inheritance → Day4: Polymorphism → Day5: Collections → Day6: Exception → Day7: Project",
    "JavaScript": "📅 Day1: Variables → Day2: Functions → Day3: DOM → Day4: Events → Day5: Arrays → Day6: Objects → Day7: Project"
}

QUESTIONS = [
    "Tell me about your project",
    "Explain OOP concepts",
    "What is SQL JOIN?",
    "Why do you want this job?",
    "Describe a problem you solved"
]

COMPANY_TIPS = {
    "Jio": "📡 Learn Networking basics (CCNA)",
    "TCS": "🗄️ Practice SQL queries daily",
    "Infosys": "🐍 Improve Python problem solving",
    "Wipro": "📋 Learn Agile methodology",
    "Amazon": "📚 Focus on DSA",
    "Google": "💡 Practice problem solving"
}

ROLE_MAPPING = {
    "Python Developer": ["Python", "SQL", "Git"],
    "Java Developer": ["Java", "SQL"],
    "Frontend Developer": ["JavaScript", "HTML", "CSS"],
    "Full Stack Developer": ["Python", "JavaScript", "SQL", "HTML", "CSS"],
    "Data Analyst": ["Python", "SQL"],
    "Web Developer": ["HTML", "CSS", "JavaScript"]
}

# ========== FUNCTIONS ==========
def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

def find_skills(text):
    found = []
    text = text.lower()
    for skill in ALL_SKILLS:
        if skill.lower() in text:
            found.append(skill)
    return found

def recommend_roles(resume_skills):
    scores = []
    for role, required in ROLE_MAPPING.items():
        match = len(set(resume_skills) & set(required))
        total = len(required)
        score = int((match / total) * 100) if total > 0 else 0
        scores.append((role, score, match, total))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:3]

def improve_resume_line(line):
    """Simple resume line improver"""
    if not line:
        return ""
    improved = "Developed " + line.lower() + " successfully"
    improved = improved[0].upper() + improved[1:]
    return improved

def confidence_level(score, missing_count):
    if score >= 70 and missing_count <= 2:
        return "🎯 READY FOR INTERVIEW"
    elif score >= 50:
        return "📚 INTERMEDIATE - Keep learning"
    else:
        return "🌱 BEGINNER - Follow roadmap"

# ========== MAIN UI ==========
st.title("🚀 AI Fresher Career Launchpad")
st.markdown("*Your Personal Career Assistant*")
st.markdown("---")

# Upload section
st.subheader("📄 Upload Your Resume & Job Description")

col1, col2 = st.columns(2)

with col1:
    uploaded = st.file_uploader("Choose PDF file", type="pdf")

with col2:
    jd = st.text_area("Paste Job Description", height=150)

analyze = st.button("🔍 ANALYZE MY PROFILE", type="primary", use_container_width=True)

# ========== PROCESS ==========
if analyze and uploaded and jd:
    with st.spinner("Analyzing your resume..."):
        resume_text = read_pdf(uploaded)
        resume_skills = find_skills(resume_text)
        jd_skills = find_skills(jd)
        
        if len(jd_skills) > 0:
            matches = len(set(resume_skills) & set(jd_skills))
            score = int((matches / len(jd_skills)) * 100)
        else:
            score = 50
        
        missing = [s for s in jd_skills if s not in resume_skills]
        level = confidence_level(score, len(missing))
        role_recommendations = recommend_roles(resume_skills)
        
        st.session_state.analyzed = True
        st.session_state.score = score
        st.session_state.resume_skills = resume_skills
        st.session_state.missing = missing
        st.session_state.level = level
        st.session_state.role_recommendations = role_recommendations

# ========== RESULTS ==========
if st.session_state.analyzed:
    st.markdown("---")
    st.subheader("📊 Your Analysis Results")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📊 ATS SCORE", f"{st.session_state.score}%")
    with col2:
        st.metric("✅ SKILLS YOU HAVE", len(st.session_state.resume_skills))
    with col3:
        st.metric("📚 SKILLS TO LEARN", len(st.session_state.missing))
    with col4:
        st.metric("🎯 CONFIDENCE", st.session_state.level.split()[0])
    
    st.markdown("---")
    
    # ========== TABS ==========
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🎯 MISSING SKILLS", 
        "🗺️ LEARNING ROADMAP", 
        "🎤 INTERVIEW QUESTIONS", 
        "💼 COMPANY TIPS",
        "🎯 ROLE SUGGESTIONS",
        "✏️ RESUME REWRITER"
    ])
    
    with tab1:
        if st.session_state.missing:
            for s in st.session_state.missing:
                st.warning(f"❌ {s}")
        else:
            st.success("🎉 You have all required skills!")
    
    with tab2:
        if st.session_state.missing:
            selected = st.selectbox("Select skill:", st.session_state.missing)
            if selected in ROADMAPS:
                st.success(ROADMAPS[selected])
            else:
                st.info("Search YouTube for tutorials")
        else:
            st.info("No missing skills!")
    
    with tab3:
        for i, q in enumerate(QUESTIONS, 1):
            st.write(f"{i}. {q}")
        st.info("💡 Use STAR method")
    
    with tab4:
        company = st.selectbox("Select company:", list(COMPANY_TIPS.keys()))
        st.success(COMPANY_TIPS[company])
    
    with tab5:
        for role, score, match, total in st.session_state.role_recommendations:
            if score > 0:
                st.write(f"**{role}** - {score}% match ({match}/{total} skills)")
                st.progress(score/100)
    
    # ========== RESUME REWRITER TAB (FIXED) ==========
    with tab6:
        st.subheader("✏️ Improve Your Resume Lines")
        st.write("Paste a weak bullet point from your resume:")
        
        # Simple input and button
        weak_line = st.text_input("Enter your resume line:", key="rewriter_input")
        
        if st.button("✨ Improve This Line", key="rewriter_btn"):
            if weak_line:
                improved = improve_resume_line(weak_line)
                st.markdown("---")
                st.error(f"**Before:** {weak_line}")
                st.success(f"**After:** {improved}")
            else:
                st.warning("Please enter a line to improve")
        
        st.markdown("---")
        st.caption("💡 **Example:** 'worked on a database project' → 'Developed a database project successfully'")
    
    # Reset button
    if st.button("🔄 Analyze New Resume"):
        st.session_state.analyzed = False
        st.rerun()

elif analyze and (not uploaded or not jd):
    st.warning("⚠️ Please upload resume AND paste job description")

else:
    st.info("👆 Upload your resume and paste a job description, then click ANALYZE")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Features:**")
        st.markdown("- ATS Score")
        st.markdown("- Missing Skills")
        st.markdown("- Learning Roadmap")
    with col2:
        st.markdown("**More:**")
        st.markdown("- Interview Questions")
        st.markdown("- Company Tips")
        st.markdown("- Role Suggestions")
    with col3:
        st.markdown("**Plus:**")
        st.markdown("- Resume Rewriter")
        st.markdown("- Confidence Meter")
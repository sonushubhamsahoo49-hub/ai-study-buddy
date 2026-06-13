import streamlit as st
import google.generativeai as genai

# --- PAGE CONFIGURATION ---
# This sets up the browser tab title, icon, and layout
st.set_page_config(
    page_title="AI Study Buddy 🎓",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS ---
# Adding some basic styling to make the app look premium
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #4A90E2;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #7f8c8d;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# --- API KEY CONFIGURATION ---
st.sidebar.title("⚙️ Settings")
st.sidebar.write("To use this app, you need a free Google Gemini API Key.")

# Create an input box in the sidebar for the user to enter their API key securely
api_key = st.sidebar.text_input("Enter Google Gemini API Key:", type="password")

if api_key:
    # Configure the Gemini API with the provided key
    genai.configure(api_key=api_key)
    # Using the fast and efficient flash model
    model = genai.GenerativeModel('gemini-2.5-flash')
else:
    st.sidebar.warning("Please enter your Gemini API Key to unlock AI features.")
    st.sidebar.markdown("[Get your free API key here](https://aistudio.google.com/app/apikey)")

# --- APP NAVIGATION ---
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to:", [
    "🏠 Dashboard", 
    "🧠 Concept Explainer", 
    "📝 Notes Summarizer", 
    "❓ Quiz Generator", 
    "📅 Study Planner"
])

# --- HELPER FUNCTION ---
def generate_response(prompt):
    """Function to send a prompt to Gemini and get the text response."""
    if not api_key:
        st.error("Please enter your API key in the sidebar first.")
        return None
    try:
        with st.spinner("AI is thinking..."):
            response = model.generate_content(prompt)
            return response.text
    except Exception as e:
        st.error(f"An error occurred: {e}")
        return None

# --- DASHBOARD (HOME PAGE) ---
if page == "🏠 Dashboard":
    st.markdown('<p class="main-header">Welcome to your AI Study Buddy! 🎓</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Your intelligent assistant for learning, summarizing, and planning.</p>', unsafe_allow_html=True)
    
    # Create two columns for a nice dashboard layout
    col1, col2 = st.columns(2)
    with col1:
        st.info("🧠 **Concept Explainer**\n\nStuck on a complex topic? Get it explained simply using analogies and easy-to-understand language.")
        st.success("📝 **Notes Summarizer**\n\nPaste your long notes or textbook paragraphs and get instant summaries and key bullet points.")
    with col2:
        st.warning("❓ **Quiz Generator**\n\nTest your knowledge! Generate multiple-choice questions on any subject to see how well you understand it.")
        st.error("📅 **Study Planner**\n\nOrganize your time. Create a customized study schedule based on your subjects and available time.")

# --- CONCEPT EXPLAINER PAGE ---
elif page == "🧠 Concept Explainer":
    st.title("🧠 Concept Explainer")
    st.write("Enter a difficult concept, and the AI will break it down for you.")
    
    topic = st.text_input("What do you want to learn today?", placeholder="e.g., Quantum Computing, Photosynthesis, Machine Learning")
    target_audience = st.selectbox("Explain it to me like I am:", ["A 5-year old", "A High School Student", "A College Student"])
    
    if st.button("Explain Concept"):
        if topic:
            # Craft the prompt to send to the AI
            prompt = f"Explain the concept of '{topic}' as if I am {target_audience.lower()}. Use analogies, bullet points, and keep it engaging but highly educational."
            result = generate_response(prompt)
            if result:
                st.markdown("### 💡 Explanation")
                st.write(result)
        else:
            st.warning("Please enter a topic.")

# --- NOTES SUMMARIZER PAGE ---
elif page == "📝 Notes Summarizer":
    st.title("📝 Notes Summarizer")
    st.write("Paste your long study notes, and the AI will extract the most important information.")
    
    notes = st.text_area("Paste your notes here:", height=200)
    
    if st.button("Summarize Notes"):
        if notes:
            prompt = f"Please summarize the following educational notes. Provide a brief overview, a list of the most critical bullet points, and highlight any key terms/dates/formulas. Here are the notes:\n\n{notes}"
            result = generate_response(prompt)
            if result:
                st.markdown("### 📋 Summary")
                st.write(result)
        else:
            st.warning("Please paste some notes to summarize.")

# --- QUIZ GENERATOR PAGE ---
elif page == "❓ Quiz Generator":
    st.title("❓ Quiz Generator")
    st.write("Generate a quick quiz to test your knowledge on any topic.")
    
    col1, col2 = st.columns(2)
    with col1:
        quiz_topic = st.text_input("Quiz Topic:", placeholder="e.g., Python Basics, World War II")
    with col2:
        num_questions = st.slider("Number of Questions", min_value=1, max_value=10, value=3)
        
    if st.button("Generate Quiz"):
        if quiz_topic:
            prompt = f"Create a {num_questions}-question multiple-choice quiz about '{quiz_topic}'. For each question, provide 4 options (A, B, C, D). Put all the correct answers at the very end of the response so I can test myself first."
            result = generate_response(prompt)
            if result:
                st.markdown("### 🎯 Your Quiz")
                st.write(result)
        else:
            st.warning("Please enter a topic for the quiz.")

# --- STUDY PLANNER PAGE ---
elif page == "📅 Study Planner":
    st.title("📅 Study Planner")
    st.write("Create a customized daily study schedule.")
    
    subjects = st.text_input("What subjects do you need to study?", placeholder="e.g., Math, Physics, English Literature")
    days = st.slider("How many days is this plan for?", 1, 14, 7)
    hours = st.slider("How many hours per day can you study?", 1, 12, 4)
    
    if st.button("Generate Study Plan"):
        if subjects:
            prompt = f"Create a structured {days}-day study plan for the following subjects: {subjects}. I can commit to studying {hours} hours per day. Break down each day into specific, actionable study tasks and include short breaks using the Pomodoro technique."
            result = generate_response(prompt)
            if result:
                st.markdown("### 🗓️ Your Custom Study Plan")
                st.write(result)
        else:
            st.warning("Please enter the subjects you need to study.")
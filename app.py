import streamlit as st
import groq as Groq
st.set_page_config(page_tittle = "myapp_llm",layout = "centered")
st.title("AI Interview Assistant")
st.caption("launched by charan")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("Difficulty",["beginner","intermediate","Advancer"])
mymodel = st.selectbox("model",["qwen/qwen3.8-27b","openai/gpt-oss-20b"])
key = st.secrets['GROQ_API_KEY']
prompt = "Give 5 Frequently asked Interview Question with Answers for the job role + role + "with" + difficulty + "difficulty level"
client = Groq(api_key = key)
response = client.chat.completions.create(
model = mymodel,
messages = [
{
"role" : "system",
"content" : "you are an experience Technical Interviewer"
},
{
"role" : "user",
"content" : prompt
}],
temperature = 0.3
)

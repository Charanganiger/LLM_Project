import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by charan")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","software engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("Difficulty",["begineer","intermediate","advanced"])
mymodel = st.selectbox("Model", ["openai/gpt-oss-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b"])
nq = st.slider("numbers of questions",1,10,1)
key = st.secrets['GROQ_API_KEY']
prompt = "give" + str(nq) + "frequently asked interview questions with answers for the job role"  + role + " with " + difficulty + "Difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
    model = mymodel,
    messages = [
      {
        "role" : "system",
        "content" : "you are an expert and experienced technical interviewer"
      },
      {
        "role" : "user",
        "content" : prompt
      } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
  st.caption("powered by github and streamlit")

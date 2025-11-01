""""
import streamlit as st
from agent_core import run_agent

st.title("Personal Productivity Agent 🚀")

task_input = st.text_area("Enter the task you want to plan:")
research_input = st.text_area("Paste research text to summarize:")

if st.button("Run Agent"):
    if not task_input and not research_input:
        st.warning("Please enter a task or research text!")
    else:
        plan, summary = run_agent(task_input, research_input)
        st.subheader("Task Plan")
        st.write(plan)
        st.subheader("Research Summary")
        st.write(summary)
""" 
import streamlit as st
import ollama  # Ollama Python SDK

st.set_page_config(page_title="Personal Productivity Agent 🚀")
st.title("Personal Productivity Agent 🚀")

# Inputs
task = st.text_input("Enter the task you want to plan:")
research_text = st.text_area("Paste research text to summarize:")

# Function to generate response using Ollama
def generate_ollama_response(prompt):
    response = ollama.chat(
        model="llama3:latest",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response['message']['content']

if st.button("Generate Task Plan and Summary"):

    # Task Plan
    if task:
        task_prompt = f"Break down the task '{task}' into a detailed, step-by-step actionable plan."
        task_plan = generate_ollama_response(task_prompt)
        st.subheader("✅ Task Plan")
        st.write(task_plan)

    # Research Summary
    if research_text:
        summary_prompt = f"Summarize the following research text into concise bullet points:\n\n{research_text}"
        research_summary = generate_ollama_response(summary_prompt)
        st.subheader("📝 Research Summary")
        st.write(research_summary)

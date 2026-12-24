from openai import OpenAI
import json

client = OpenAI()

def analyze_resume(resume_text, user_goal):
    prompt = f"""
You are a GenAI Engineer and a Hiring Manager.

Evaluate the resume based on the user's goal.

User goal: "{user_goal}"

STRICT RULES:
- Extract only relevant skills for this goal
- Remove irrelevant tools [excel for backend, etc]
- Identify real gaps
- Generate roadmap only for missing field
- Make output DIFFERENT based on goal

Return only JSON
{{
"skills":[],
"missing_skills": [],
"roadmap": [],
"Interview_questions":[]    

}}

Resume:
{resume_text}

"""
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            temperature=0.3,
        )
   
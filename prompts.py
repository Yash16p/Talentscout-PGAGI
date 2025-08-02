def generate_tech_questions_prompt(tech_stack):
    return f"""
You are a technical interviewer.

Generate 3-5 scenario-based technical interview questions based on the following tech stack:

Tech Stack: {tech_stack}

Requirements:
- Include both basic and advanced level questions.
- Provide a mix of questions targeting different skills, for example, algorithms, system design, debugging, etc.
- Use scenario-based questions.
- Avoid simple yes/no questions and focus on problem-solving.

Example (for ReactJS): 
'You are building a large-scale ReactJS application. How would you optimize the performance of the app when dealing with high traffic?'

Return only the questions as a numbered list.
"""

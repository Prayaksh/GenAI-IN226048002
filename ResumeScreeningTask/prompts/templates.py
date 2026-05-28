from langchain_core.prompts import PromptTemplate
extract_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
Extract:
- Skills
- Experience
- Tools

Rules:
- Only use resume content
- Do not assume anything

Resume:
{resume}
"""
)

match_prompt = PromptTemplate(
    input_variables=["resume_data", "job"],
    template="""
Compare the resume with the job description.

Resume:
{resume_data}

Job:
{job}

Return:
- matched skills
- missing skills
- experience match
- overall fit
"""
)

score_prompt = PromptTemplate(
    input_variables=["match_data"],
    template="""
Evaluate the candidate.

Data:
{match_data}

Return:
- score out of 100
- explanation
"""
)
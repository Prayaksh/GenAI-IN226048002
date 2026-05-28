from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq

from prompts.templates import (
    extract_prompt,
    match_prompt,
    score_prompt
)

model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

extract_chain = extract_prompt | model
match_chain = match_prompt | model
score_chain = score_prompt | model


def screen(resume, job):

    extracted = extract_chain.invoke({
        "resume": resume
    })

    matched = match_chain.invoke({
        "resume_data": extracted.content,
        "job": job
    })

    scored = score_chain.invoke({
        "match_data": matched.content
    })

    return {
        "extract": extracted.content,
        "match": matched.content,
        "score": scored.content
    }
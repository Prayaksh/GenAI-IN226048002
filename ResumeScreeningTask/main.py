from dotenv import load_dotenv
import os

from chains.pipeline import screen

from data.resumes import (
    job_description,
    strong_resume,
    average_resume,
    weak_resume
)

load_dotenv()
def run(name, resume):

    result = screen(resume, job_description)

    print(f"\n{name}")

    print("\nEXTRACTED\n")
    print(result["extract"])

    print("\nMATCHED\n")
    print(result["match"])

    print("\nSCORE\n")
    print(result["score"])


run("STRONG CANDIDATE", strong_resume)

run("AVERAGE CANDIDATE", average_resume)

run("WEAK CANDIDATE", weak_resume)
from dotenv import load_dotenv

load_dotenv()

class Parameters:

    QUESTIONS_PROMPT = "Job description: {job_description}\nBased on the given job description, kindly formulate five relevant interview questions with max 20 words each. These questions should aim to assess the candidate's competency for the job role. Ask one question at a time. Do not generate unnecessary texts except the questions. "

    EVALUATION_PROMPT = """
    Job description: {job_description}

    Question-Answers:\n{interview_text}

    As an AI interview assistant, your task is to evaluate the quality and depth of the candidate's responses. Consider the following:

    Does the candidate provide detailed answers that demonstrate their understanding and expertise?
    Can you find tangible examples in their responses that relate to the job description?
    Does the candidate elaborate on how they have used necessary skills or experiences to overcome challenges?
    Do the responses suggest the candidate has the ability to perform well in the role?

    If responses are inadequate, say: "Thank you for your responses. However, based on the answers provided, it appears there may be a misalignment with the requirements of the role. At this time, we cannot extend an offer. We appreciate your time and wish you the best."

    If responses indicate a strong fit, say: "Thank you for your thoughtful responses. Based on your answers, your skills and experience align well with the role. We will be in touch with the next steps."
    """

    JOB_DESCRIPTION = """
    AI/ML Developer Internship

    TASKS:
    - Build and implement ML/AI models for real-world applications
    - Work with NLP and computer vision use cases
    - Collaborate with the team from ideation to deployment

    QUALIFICATIONS:
    - Knowledge of Python and machine learning concepts
    - Familiarity with LLMs and AI APIs
    - Strong problem-solving and communication skills
    """
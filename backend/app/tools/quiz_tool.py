from langchain_core.tools import tool


@tool
def generate_quiz(topics: list[str], document_content: str, num_questions: int = 5) -> str:
    """
    Generate quiz questions based on learned topics.

    Use this tool to create assessment questions after the user has learned topics.

    Args:
        topics: List of topic titles that have been learned
        document_content: The document content for context
        num_questions: Number of questions to generate

    Returns:
        A prompt to generate quiz questions
    """
    topics_str = "\n".join(f"- {topic}" for topic in topics)

    quiz_prompt = f"""Generate {num_questions} quiz questions based on the following topics:

Topics covered:
{topics_str}

Reference content:
{document_content[:3000]}

Create a mix of question types:
1. Multiple choice questions (3-4 options each)
2. Fill in the blank questions
3. Code understanding questions

For each question, provide:
- question_id: A unique identifier
- question_type: "multiple_choice", "fill_blank", or "code_understanding"
- question: The question text
- options: For multiple choice, list 4 options (for other types, null)
- correct_answer: The correct answer
- explanation: Brief explanation of why this is correct
- related_topic: Which topic this tests

Return as a JSON array.
"""
    return quiz_prompt


@tool
def evaluate_answer(question: str, user_answer: str, correct_answer: str, topic: str) -> str:
    """
    Evaluate a user's answer and provide feedback.

    Use this tool to check if an answer is correct and provide helpful feedback.

    Args:
        question: The original question
        user_answer: The user's submitted answer
        correct_answer: The correct answer
        topic: The related topic

    Returns:
        Evaluation result with feedback
    """
    eval_prompt = f"""Evaluate the following answer:

Question: {question}
User's Answer: {user_answer}
Correct Answer: {correct_answer}
Related Topic: {topic}

Provide:
1. Whether the answer is correct (yes/no/partially)
2. A brief explanation
3. If incorrect, explain the correct answer
4. A tip for remembering this concept
"""
    return eval_prompt

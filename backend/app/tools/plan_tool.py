import json
import uuid
from langchain_core.tools import tool


@tool
def generate_learning_plan(document_content: str, title: str) -> str:
    """
    Analyze document content and generate a structured learning plan.

    Use this tool after crawling a document to create a learning plan.
    The plan will include topics in logical order with difficulty levels.

    Args:
        document_content: The markdown content of the document
        title: The title of the document

    Returns:
        A JSON string containing the structured learning plan
    """
    plan_prompt = f"""Based on the following document content, create a structured learning plan.

Document Title: {title}

Document Content (first 5000 chars):
{document_content[:5000]}

Create a learning plan with 5-10 topics. For each topic, provide:
1. A clear title
2. A brief description (1-2 sentences)
3. Difficulty level (beginner/medium/advanced)
4. Logical order for learning

Return the plan as a JSON array with the following structure:
[
  {{
    "id": "topic_1",
    "title": "Topic Title",
    "description": "Brief description of what will be learned",
    "difficulty": "beginner|medium|advanced",
    "order": 1
  }}
]
"""
    return plan_prompt

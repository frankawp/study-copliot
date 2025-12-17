from langchain_core.tools import tool


@tool
def teach_topic(topic_title: str, topic_description: str, document_content: str) -> str:
    """
    Generate teaching content for a specific topic.

    Use this tool to explain a topic to the user with examples and code.

    Args:
        topic_title: The title of the topic to teach
        topic_description: Brief description of the topic
        document_content: The relevant document content for context

    Returns:
        Detailed teaching content with explanations and examples
    """
    teach_prompt = f"""You are teaching the following topic to a learner:

Topic: {topic_title}
Description: {topic_description}

Reference Content:
{document_content[:3000]}

Please provide a comprehensive lesson that includes:
1. Clear explanation of the concept
2. Why this is important
3. Practical code examples with comments
4. Common use cases
5. Tips and best practices
6. A brief summary

Make the explanation engaging and easy to understand.
Use code blocks with proper syntax highlighting.
"""
    return teach_prompt


@tool
def answer_question(question: str, topic_context: str, document_content: str) -> str:
    """
    Answer a question from the learner about the current topic.

    Use this tool when the user asks a question during learning.

    Args:
        question: The user's question
        topic_context: The current topic being learned
        document_content: Relevant document content for context

    Returns:
        A helpful answer to the question
    """
    answer_prompt = f"""The learner is studying: {topic_context}

They asked: {question}

Reference content:
{document_content[:2000]}

Please provide a clear and helpful answer. If the question is about something
that will be covered later in the learning plan, briefly mention that and
provide a short preview.
"""
    return answer_prompt

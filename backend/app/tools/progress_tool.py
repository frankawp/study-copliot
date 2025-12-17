from langchain_core.tools import tool


@tool
def update_progress(session_id: str, topic_id: str, status: str) -> str:
    """
    Update the learning progress for a topic.

    Use this tool to mark topics as started, in progress, or completed.

    Args:
        session_id: The learning session ID
        topic_id: The topic ID to update
        status: New status ("not_started", "in_progress", "completed")

    Returns:
        Confirmation message
    """
    return f"Progress updated: Session {session_id}, Topic {topic_id} -> {status}"


@tool
def get_progress_summary(session_id: str) -> str:
    """
    Get a summary of learning progress for a session.

    Use this tool to check overall progress and identify next steps.

    Args:
        session_id: The learning session ID

    Returns:
        A prompt to generate progress summary
    """
    summary_prompt = f"""Generate a progress summary for learning session {session_id}.

Include:
1. Overall completion percentage
2. Topics completed
3. Topics in progress
4. Recommended next topic to study
5. Estimated time to complete remaining topics
"""
    return summary_prompt


@tool
def identify_weak_areas(session_id: str, quiz_results: str) -> str:
    """
    Analyze quiz results to identify weak areas.

    Use this tool after a quiz to find topics that need more review.

    Args:
        session_id: The learning session ID
        quiz_results: JSON string of quiz results

    Returns:
        Analysis of weak areas and recommendations
    """
    analysis_prompt = f"""Analyze the following quiz results for session {session_id}:

{quiz_results}

Identify:
1. Topics where the user scored poorly
2. Common types of mistakes
3. Specific areas that need review
4. Recommended study approach for improvement
"""
    return analysis_prompt

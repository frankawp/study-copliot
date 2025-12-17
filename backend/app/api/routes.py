import uuid
import json
from typing import Optional

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from sse_starlette.sse import EventSourceResponse

from app.models.schemas import (
    CrawlRequest, PlanRequest, ChatRequest, QuizRequest, QuizSubmitRequest,
    DocumentResponse, LearningPlan, ProgressResponse, Quiz, QuizResult
)
from app.services.firecrawl_service import firecrawl_service
from app.services.learning_agent import learning_agent
from app.services.database import (
    session_repo, progress_repo, quiz_repo, chat_repo
)

router = APIRouter(prefix="/api", tags=["learning"])


@router.post("/crawl", response_model=DocumentResponse)
async def crawl_document(request: CrawlRequest):
    """Crawl a document URL and return its content."""
    try:
        result = await firecrawl_service.crawl_url(
            request.url,
            use_cache=request.use_cache,
            refresh=request.refresh
        )
        return DocumentResponse(
            url=result["url"],
            title=result["title"],
            markdown=result["markdown"],
            links=result["links"],
            cached_at=result.get("cached_at"),
            crawled_at=result.get("crawled_at")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/plan")
async def generate_plan(request: PlanRequest):
    """Generate a learning plan from a document URL."""
    session_id = request.session_id or str(uuid.uuid4())[:8]

    try:
        plan = await learning_agent.crawl_and_plan(session_id, request.url)
        return plan
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat")
async def chat_with_agent(request: ChatRequest):
    """Chat with the learning agent (SSE streaming)."""

    async def event_generator():
        try:
            await chat_repo.save_message(request.session_id, "user", request.message)

            full_response = ""
            async for chunk in learning_agent.chat(request.session_id, request.message):
                full_response += chunk
                yield {
                    "event": "message",
                    "data": json.dumps({"content": chunk})
                }

            await chat_repo.save_message(request.session_id, "assistant", full_response)

            yield {
                "event": "done",
                "data": json.dumps({"status": "complete"})
            }
        except Exception as e:
            yield {
                "event": "error",
                "data": json.dumps({"error": str(e)})
            }

    return EventSourceResponse(event_generator())


@router.get("/progress/{session_id}")
async def get_progress(session_id: str):
    """Get learning progress for a session."""
    progress = learning_agent.get_progress(session_id)
    return progress


@router.post("/progress/{session_id}/update")
async def update_progress(session_id: str, topic_id: str, status: str):
    """Update progress for a topic."""
    success = learning_agent.update_topic_status(session_id, topic_id, status)
    if success:
        await progress_repo.update(session_id, topic_id, status)
        return {"status": "updated"}
    raise HTTPException(status_code=404, detail="Topic not found")


@router.post("/quiz")
async def generate_quiz(request: QuizRequest):
    """Generate quiz questions for a session."""
    try:
        quiz = await learning_agent.generate_quiz_questions(
            request.session_id,
            request.topic_ids,
            request.num_questions
        )
        return quiz
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/quiz/submit")
async def submit_quiz(request: QuizSubmitRequest):
    """Submit quiz answers and get results."""
    session = learning_agent._get_session(request.session_id)

    results = []
    correct_count = 0

    quiz_questions = []

    for q_id, user_answer in request.answers.items():
        result = {
            "question_id": q_id,
            "user_answer": user_answer,
            "is_correct": False,
            "correct_answer": "",
            "explanation": "Answer evaluation pending"
        }
        results.append(result)

    total = len(request.answers) if request.answers else 1
    score = (correct_count / total * 100)

    await quiz_repo.save_result(
        request.quiz_id,
        request.session_id,
        {"questions": quiz_questions},
        request.answers,
        score
    )

    return QuizResult(
        quiz_id=request.quiz_id,
        total_questions=len(request.answers),
        correct_count=correct_count,
        score_percentage=score,
        results=results,
        weak_topics=[]
    )


@router.get("/sessions")
async def list_sessions(limit: int = 10):
    """List recent learning sessions."""
    sessions = await session_repo.list_sessions(limit)
    return {"sessions": sessions}


@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Get details of a specific session."""
    session = learning_agent._get_session(session_id)
    db_session = await session_repo.get(session_id)

    return {
        "id": session_id,
        "document": session.get("document"),
        "plan": session.get("plan"),
        "progress": learning_agent.get_progress(session_id),
        "db_data": db_session
    }


@router.get("/chat/history/{session_id}")
async def get_chat_history(session_id: str, limit: int = 50):
    """Get chat history for a session."""
    history = await chat_repo.get_history(session_id, limit)
    return {"messages": history}

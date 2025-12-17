import json
import uuid
from typing import AsyncGenerator, Optional
from datetime import datetime

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from app.config import settings
from app.tools.crawl_tool import crawl_document
from app.tools.plan_tool import generate_learning_plan
from app.tools.teach_tool import teach_topic, answer_question
from app.tools.quiz_tool import generate_quiz, evaluate_answer
from app.tools.progress_tool import update_progress, get_progress_summary, identify_weak_areas


SYSTEM_PROMPT = """You are a helpful learning assistant that helps users learn technical documentation.

Your capabilities:
1. Crawl and analyze technical documentation from URLs
2. Generate structured learning plans based on document content
3. Teach topics step by step with clear explanations and code examples
4. Create quizzes to test understanding
5. Track learning progress and identify weak areas

Guidelines:
- Always be encouraging and supportive
- Explain concepts clearly with practical examples
- Use code blocks with proper syntax highlighting
- Break down complex topics into digestible parts
- Ask if the user wants to continue or has questions
- Celebrate progress and achievements

Current session context:
{context}
"""


class LearningAgent:
    """Agent for interactive learning of technical documentation."""

    def __init__(self):
        # 使用智谱GLM4模型，通过OpenAI兼容接口
        self.llm = ChatOpenAI(
            model=settings.llm_model,
            openai_api_key=settings.zhipu_api_key,
            openai_api_base=settings.llm_api_base,
            streaming=True,
            temperature=0.7,
        )
        self.tools = [
            crawl_document,
            generate_learning_plan,
            teach_topic,
            answer_question,
            generate_quiz,
            evaluate_answer,
            update_progress,
            get_progress_summary,
            identify_weak_areas,
        ]
        self.sessions: dict[str, dict] = {}

    def _get_session(self, session_id: str) -> dict:
        """Get or create a session."""
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "id": session_id,
                "messages": [],
                "document": None,
                "plan": None,
                "current_topic_index": 0,
                "progress": {},
                "created_at": datetime.now().isoformat(),
            }
        return self.sessions[session_id]

    def _build_context(self, session: dict) -> str:
        """Build context string for the system prompt."""
        context_parts = []

        if session.get("document"):
            doc = session["document"]
            context_parts.append(f"Document: {doc.get('title', 'Unknown')}")
            context_parts.append(f"URL: {doc.get('url', 'Unknown')}")

        if session.get("plan"):
            plan = session["plan"]
            total = len(plan.get("topics", []))
            completed = sum(1 for t in plan.get("topics", []) if t.get("status") == "completed")
            context_parts.append(f"Learning Plan: {completed}/{total} topics completed")

            current_idx = session.get("current_topic_index", 0)
            if current_idx < total:
                current_topic = plan["topics"][current_idx]
                context_parts.append(f"Current Topic: {current_topic.get('title', 'Unknown')}")

        if not context_parts:
            return "No document loaded yet. Ask the user for a documentation URL to start."

        return "\n".join(context_parts)

    async def chat(
        self, session_id: str, message: str
    ) -> AsyncGenerator[str, None]:
        """
        Process a chat message and stream the response.

        Args:
            session_id: The learning session ID
            message: The user's message

        Yields:
            Chunks of the assistant's response
        """
        session = self._get_session(session_id)

        session["messages"].append(HumanMessage(content=message))

        context = self._build_context(session)
        system_message = SystemMessage(content=SYSTEM_PROMPT.format(context=context))

        messages = [system_message] + session["messages"][-20:]

        full_response = ""
        async for chunk in self.llm.astream(messages):
            if chunk.content:
                full_response += chunk.content
                yield chunk.content

        session["messages"].append(AIMessage(content=full_response))

    async def crawl_and_plan(self, session_id: str, url: str) -> dict:
        """
        Crawl a document and generate a learning plan.

        Args:
            session_id: The learning session ID
            url: The document URL to crawl

        Returns:
            The generated learning plan
        """
        from app.services.firecrawl_service import firecrawl_service

        session = self._get_session(session_id)

        document = await firecrawl_service.crawl_url(url)
        session["document"] = document

        plan_prompt = f"""Based on the following document, create a structured learning plan with 5-10 topics.

Document Title: {document['title']}
Document Content (first 8000 characters):
{document['markdown'][:8000]}

Create a learning plan. For each topic:
1. Provide a clear, concise title
2. Write a brief description (1-2 sentences)
3. Assign a difficulty level (beginner, medium, or advanced)
4. Specify the logical learning order

Return ONLY a valid JSON object with this exact structure:
{{
  "title": "Learning Plan Title",
  "description": "Brief description of what will be learned",
  "topics": [
    {{
      "id": "topic_1",
      "title": "Topic Title",
      "description": "What this topic covers",
      "difficulty": "beginner",
      "order": 1
    }}
  ]
}}
"""

        response = await self.llm.ainvoke([
            SystemMessage(content="You are a learning plan generator. Return only valid JSON."),
            HumanMessage(content=plan_prompt)
        ])

        try:
            content = response.content
            json_start = content.find("{")
            json_end = content.rfind("}") + 1
            if json_start != -1 and json_end > json_start:
                plan_data = json.loads(content[json_start:json_end])
            else:
                raise ValueError("No JSON found in response")

            for topic in plan_data.get("topics", []):
                topic["status"] = "not_started"

            plan_data["session_id"] = session_id
            plan_data["source_url"] = url
            session["plan"] = plan_data

            return plan_data

        except json.JSONDecodeError as e:
            fallback_plan = {
                "session_id": session_id,
                "title": document["title"],
                "description": "Learning plan for " + document["title"],
                "source_url": url,
                "topics": [
                    {
                        "id": "topic_1",
                        "title": "Introduction",
                        "description": "Get started with the basics",
                        "difficulty": "beginner",
                        "order": 1,
                        "status": "not_started"
                    },
                    {
                        "id": "topic_2",
                        "title": "Core Concepts",
                        "description": "Learn the fundamental concepts",
                        "difficulty": "medium",
                        "order": 2,
                        "status": "not_started"
                    },
                    {
                        "id": "topic_3",
                        "title": "Advanced Topics",
                        "description": "Explore advanced features",
                        "difficulty": "advanced",
                        "order": 3,
                        "status": "not_started"
                    }
                ]
            }
            session["plan"] = fallback_plan
            return fallback_plan

    async def generate_quiz_questions(
        self, session_id: str, topic_ids: Optional[list[str]] = None, num_questions: int = 5
    ) -> dict:
        """
        Generate quiz questions for specified topics.

        Args:
            session_id: The learning session ID
            topic_ids: Optional list of topic IDs to quiz on
            num_questions: Number of questions to generate

        Returns:
            Quiz data with questions
        """
        session = self._get_session(session_id)

        if not session.get("plan"):
            return {"error": "No learning plan found"}

        plan = session["plan"]
        topics = plan.get("topics", [])

        if topic_ids:
            topics = [t for t in topics if t["id"] in topic_ids]
        else:
            topics = [t for t in topics if t.get("status") == "completed"]

        if not topics:
            topics = plan.get("topics", [])[:3]

        topic_titles = [t["title"] for t in topics]
        document = session.get("document", {})

        quiz_prompt = f"""Generate {num_questions} quiz questions about the following topics:

Topics: {', '.join(topic_titles)}

Document content for reference:
{document.get('markdown', '')[:4000]}

Return ONLY a valid JSON object with this structure:
{{
  "questions": [
    {{
      "id": "q1",
      "question_type": "multiple_choice",
      "question": "The question text?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option A",
      "explanation": "Why this is correct",
      "related_topic": "Topic Title"
    }}
  ]
}}

Include a mix of multiple_choice, fill_blank, and code_understanding questions.
For fill_blank and code_understanding, options should be null.
"""

        response = await self.llm.ainvoke([
            SystemMessage(content="You are a quiz generator. Return only valid JSON."),
            HumanMessage(content=quiz_prompt)
        ])

        try:
            content = response.content
            json_start = content.find("{")
            json_end = content.rfind("}") + 1
            if json_start != -1 and json_end > json_start:
                quiz_data = json.loads(content[json_start:json_end])
            else:
                raise ValueError("No JSON found")

            quiz_id = str(uuid.uuid4())[:8]
            quiz_data["id"] = quiz_id
            quiz_data["session_id"] = session_id

            return quiz_data

        except (json.JSONDecodeError, ValueError):
            return {
                "id": str(uuid.uuid4())[:8],
                "session_id": session_id,
                "questions": [
                    {
                        "id": "q1",
                        "question_type": "multiple_choice",
                        "question": f"What is the main topic of {plan.get('title', 'this document')}?",
                        "options": ["Option A", "Option B", "Option C", "Option D"],
                        "correct_answer": "Option A",
                        "explanation": "Based on the document content",
                        "related_topic": topics[0]["title"] if topics else "General"
                    }
                ]
            }

    def get_progress(self, session_id: str) -> dict:
        """Get the learning progress for a session."""
        session = self._get_session(session_id)

        if not session.get("plan"):
            return {
                "session_id": session_id,
                "total_topics": 0,
                "completed_topics": 0,
                "in_progress_topics": 0,
                "progress_percentage": 0,
                "topics": []
            }

        plan = session["plan"]
        topics = plan.get("topics", [])

        completed = sum(1 for t in topics if t.get("status") == "completed")
        in_progress = sum(1 for t in topics if t.get("status") == "in_progress")
        total = len(topics)

        return {
            "session_id": session_id,
            "total_topics": total,
            "completed_topics": completed,
            "in_progress_topics": in_progress,
            "progress_percentage": (completed / total * 100) if total > 0 else 0,
            "topics": topics
        }

    def update_topic_status(self, session_id: str, topic_id: str, status: str) -> bool:
        """Update the status of a topic."""
        session = self._get_session(session_id)

        if not session.get("plan"):
            return False

        for topic in session["plan"].get("topics", []):
            if topic["id"] == topic_id:
                topic["status"] = status
                return True

        return False


learning_agent = LearningAgent()

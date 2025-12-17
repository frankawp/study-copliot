from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class TopicStatus(str, Enum):
    """Status of a learning topic."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class QuestionType(str, Enum):
    """Type of quiz question."""
    MULTIPLE_CHOICE = "multiple_choice"
    FILL_BLANK = "fill_blank"
    CODE_UNDERSTANDING = "code_understanding"


# Request schemas
class CrawlRequest(BaseModel):
    """Request to crawl a document URL."""
    url: str
    use_cache: bool = True
    refresh: bool = False


class PlanRequest(BaseModel):
    """Request to generate a learning plan."""
    url: str
    session_id: Optional[str] = None


class ChatRequest(BaseModel):
    """Request to chat with the learning agent."""
    message: str
    session_id: str


class QuizRequest(BaseModel):
    """Request to generate quiz questions."""
    session_id: str
    topic_ids: Optional[list[str]] = None
    num_questions: int = 5


class QuizSubmitRequest(BaseModel):
    """Request to submit quiz answers."""
    session_id: str
    quiz_id: str
    answers: dict[str, str]


# Response schemas
class DocumentResponse(BaseModel):
    """Response from crawling a document."""
    url: str
    title: str
    markdown: str
    links: list[str]
    cached_at: Optional[str] = None
    crawled_at: Optional[str] = None


class LearningTopic(BaseModel):
    """A topic in the learning plan."""
    id: str
    title: str
    description: str
    difficulty: str = "medium"
    status: TopicStatus = TopicStatus.NOT_STARTED
    order: int


class LearningPlan(BaseModel):
    """A complete learning plan."""
    session_id: str
    title: str
    description: str
    source_url: str
    topics: list[LearningTopic]
    created_at: datetime = Field(default_factory=datetime.now)


class QuizQuestion(BaseModel):
    """A quiz question."""
    id: str
    question: str
    question_type: QuestionType
    options: Optional[list[str]] = None
    related_topic_id: str


class Quiz(BaseModel):
    """A quiz with multiple questions."""
    id: str
    session_id: str
    questions: list[QuizQuestion]
    created_at: datetime = Field(default_factory=datetime.now)


class QuizResult(BaseModel):
    """Result of a quiz submission."""
    quiz_id: str
    total_questions: int
    correct_count: int
    score_percentage: float
    results: list[dict]
    weak_topics: list[str]


class ProgressResponse(BaseModel):
    """Learning progress response."""
    session_id: str
    total_topics: int
    completed_topics: int
    in_progress_topics: int
    progress_percentage: float
    topics: list[LearningTopic]
    total_time_spent_minutes: int = 0


class ChatMessage(BaseModel):
    """A chat message."""
    role: str
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)


class ErrorResponse(BaseModel):
    """Error response."""
    error: str
    detail: Optional[str] = None

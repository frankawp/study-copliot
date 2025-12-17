export interface LearningTopic {
  id: string;
  title: string;
  description: string;
  difficulty: 'beginner' | 'medium' | 'advanced';
  status: 'not_started' | 'in_progress' | 'completed';
  order: number;
}

export interface LearningPlan {
  session_id: string;
  title: string;
  description: string;
  source_url: string;
  topics: LearningTopic[];
}

export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp?: string;
}

export interface Progress {
  session_id: string;
  total_topics: number;
  completed_topics: number;
  in_progress_topics: number;
  progress_percentage: number;
  topics: LearningTopic[];
}

export interface QuizQuestion {
  id: string;
  question: string;
  question_type: 'multiple_choice' | 'fill_blank' | 'code_understanding';
  options: string[] | null;
  related_topic: string;
}

export interface Quiz {
  id: string;
  session_id: string;
  questions: QuizQuestion[];
}

export interface QuizResult {
  quiz_id: string;
  total_questions: number;
  correct_count: number;
  score_percentage: number;
  results: {
    question_id: string;
    user_answer: string;
    is_correct: boolean;
    correct_answer: string;
    explanation: string;
  }[];
  weak_topics: string[];
}

export interface Document {
  url: string;
  title: string;
  markdown: string;
  links: string[];
}

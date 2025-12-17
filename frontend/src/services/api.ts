import type { LearningPlan, Progress, Quiz, QuizResult, Document } from '../types';

const API_BASE = '/api';

export async function crawlDocument(url: string, useCache = true, refresh = false): Promise<Document> {
  const response = await fetch(`${API_BASE}/crawl`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url, use_cache: useCache, refresh }),
  });
  if (!response.ok) {
    throw new Error('Failed to crawl document');
  }
  return response.json();
}

export async function generatePlan(url: string, sessionId?: string): Promise<LearningPlan> {
  const response = await fetch(`${API_BASE}/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url, session_id: sessionId }),
  });
  if (!response.ok) {
    throw new Error('Failed to generate plan');
  }
  return response.json();
}

export async function* streamChat(sessionId: string, message: string): AsyncGenerator<string> {
  const response = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ session_id: sessionId, message }),
  });

  if (!response.ok) {
    throw new Error('Failed to start chat');
  }

  const reader = response.body?.getReader();
  if (!reader) {
    throw new Error('No response body');
  }

  const decoder = new TextDecoder();
  let buffer = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const lines = buffer.split('\n');
    buffer = lines.pop() || '';

    for (const line of lines) {
      if (line.startsWith('data: ')) {
        try {
          const data = JSON.parse(line.slice(6));
          if (data.content) {
            yield data.content;
          }
        } catch {
          // Ignore parse errors
        }
      }
    }
  }
}

export async function getProgress(sessionId: string): Promise<Progress> {
  const response = await fetch(`${API_BASE}/progress/${sessionId}`);
  if (!response.ok) {
    throw new Error('Failed to get progress');
  }
  return response.json();
}

export async function updateProgress(sessionId: string, topicId: string, status: string): Promise<void> {
  const response = await fetch(`${API_BASE}/progress/${sessionId}/update?topic_id=${topicId}&status=${status}`, {
    method: 'POST',
  });
  if (!response.ok) {
    throw new Error('Failed to update progress');
  }
}

export async function generateQuiz(sessionId: string, topicIds?: string[], numQuestions = 5): Promise<Quiz> {
  const response = await fetch(`${API_BASE}/quiz`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      session_id: sessionId,
      topic_ids: topicIds,
      num_questions: numQuestions,
    }),
  });
  if (!response.ok) {
    throw new Error('Failed to generate quiz');
  }
  return response.json();
}

export async function submitQuiz(sessionId: string, quizId: string, answers: Record<string, string>): Promise<QuizResult> {
  const response = await fetch(`${API_BASE}/quiz/submit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      session_id: sessionId,
      quiz_id: quizId,
      answers,
    }),
  });
  if (!response.ok) {
    throw new Error('Failed to submit quiz');
  }
  return response.json();
}

export async function getChatHistory(sessionId: string): Promise<{ messages: { role: string; content: string; created_at: string }[] }> {
  const response = await fetch(`${API_BASE}/chat/history/${sessionId}`);
  if (!response.ok) {
    throw new Error('Failed to get chat history');
  }
  return response.json();
}

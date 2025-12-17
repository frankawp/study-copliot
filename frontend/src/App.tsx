import { useState, useCallback } from 'react';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import DocInput from './components/DocInput';
import ChatView from './components/ChatView';
import ProgressDashboard from './components/ProgressDashboard';
import type { LearningPlan, ChatMessage, Progress } from './types';
import { generatePlan, streamChat, getProgress } from './services/api';

type View = 'input' | 'learning' | 'progress';

function App() {
  const [currentView, setCurrentView] = useState<View>('input');
  const [sessionId, setSessionId] = useState<string>('');
  const [plan, setPlan] = useState<LearningPlan | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [progress, setProgress] = useState<Progress | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleStartLearning = useCallback(async (url: string) => {
    setLoading(true);
    setError(null);
    try {
      const newPlan = await generatePlan(url);
      setPlan(newPlan);
      setSessionId(newPlan.session_id);
      setMessages([
        {
          role: 'assistant',
          content: `欢迎开始学习 **${newPlan.title}**！\n\n我已为您生成了学习计划，包含 ${newPlan.topics.length} 个主题。\n\n您可以：\n- 点击左侧的主题开始学习\n- 直接在这里提问\n- 让我为您讲解第一个主题\n\n准备好了吗？输入"开始"或选择一个主题开始学习！`,
        },
      ]);
      setCurrentView('learning');
    } catch (err) {
      setError(err instanceof Error ? err.message : '生成学习计划失败');
    } finally {
      setLoading(false);
    }
  }, []);

  const handleSendMessage = useCallback(async (message: string) => {
    if (!sessionId) return;

    const userMessage: ChatMessage = { role: 'user', content: message };
    setMessages(prev => [...prev, userMessage]);

    const assistantMessage: ChatMessage = { role: 'assistant', content: '' };
    setMessages(prev => [...prev, assistantMessage]);

    try {
      for await (const chunk of streamChat(sessionId, message)) {
        setMessages(prev => {
          const updated = [...prev];
          const lastIndex = updated.length - 1;
          updated[lastIndex] = {
            ...updated[lastIndex],
            content: updated[lastIndex].content + chunk,
          };
          return updated;
        });
      }
    } catch (err) {
      setMessages(prev => {
        const updated = [...prev];
        const lastIndex = updated.length - 1;
        updated[lastIndex] = {
          ...updated[lastIndex],
          content: '抱歉，发生错误。请重试。',
        };
        return updated;
      });
    }
  }, [sessionId]);

  const handleViewProgress = useCallback(async () => {
    if (!sessionId) return;
    try {
      const prog = await getProgress(sessionId);
      setProgress(prog);
      setCurrentView('progress');
    } catch (err) {
      setError('获取进度失败');
    }
  }, [sessionId]);

  const handleTopicSelect = useCallback((topicId: string, topicTitle: string) => {
    handleSendMessage(`请教我关于"${topicTitle}"的内容`);
    setCurrentView('learning');
  }, [handleSendMessage]);

  return (
    <div className="flex h-screen bg-gray-50">
      {plan && (
        <Sidebar
          plan={plan}
          onTopicSelect={handleTopicSelect}
          onViewProgress={handleViewProgress}
          currentView={currentView}
        />
      )}

      <div className="flex flex-col flex-1">
        <Header
          title={plan?.title || '学习助手'}
          onBack={plan ? () => setCurrentView('input') : undefined}
        />

        <main className="flex-1 overflow-hidden">
          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 m-4 rounded">
              {error}
              <button
                onClick={() => setError(null)}
                className="float-right font-bold"
              >
                &times;
              </button>
            </div>
          )}

          {currentView === 'input' && (
            <DocInput onSubmit={handleStartLearning} loading={loading} />
          )}

          {currentView === 'learning' && (
            <ChatView
              messages={messages}
              onSendMessage={handleSendMessage}
              loading={loading}
            />
          )}

          {currentView === 'progress' && progress && (
            <ProgressDashboard
              progress={progress}
              onBack={() => setCurrentView('learning')}
            />
          )}
        </main>
      </div>
    </div>
  );
}

export default App;

import { CheckCircle, Circle, PlayCircle, BarChart3 } from 'lucide-react';
import type { LearningPlan } from '../types';

interface SidebarProps {
  plan: LearningPlan;
  onTopicSelect: (topicId: string, topicTitle: string) => void;
  onViewProgress: () => void;
  currentView: string;
}

export default function Sidebar({ plan, onTopicSelect, onViewProgress, currentView }: SidebarProps) {
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'in_progress':
        return <PlayCircle className="w-5 h-5 text-blue-500" />;
      default:
        return <Circle className="w-5 h-5 text-gray-300" />;
    }
  };

  const getDifficultyBadge = (difficulty: string) => {
    const colors = {
      beginner: 'bg-green-100 text-green-700',
      medium: 'bg-yellow-100 text-yellow-700',
      advanced: 'bg-red-100 text-red-700',
    };
    const labels = {
      beginner: '入门',
      medium: '中级',
      advanced: '高级',
    };
    return (
      <span className={`px-2 py-0.5 rounded text-xs ${colors[difficulty as keyof typeof colors] || colors.medium}`}>
        {labels[difficulty as keyof typeof labels] || difficulty}
      </span>
    );
  };

  return (
    <aside className="w-72 bg-white border-r border-gray-200 flex flex-col">
      <div className="p-4 border-b border-gray-200">
        <h2 className="font-semibold text-gray-800">学习计划</h2>
        <p className="text-sm text-gray-500 mt-1">{plan.description}</p>
      </div>

      <nav className="flex-1 overflow-y-auto p-2">
        <ul className="space-y-1">
          {plan.topics.map((topic) => (
            <li key={topic.id}>
              <button
                onClick={() => onTopicSelect(topic.id, topic.title)}
                className="w-full flex items-start gap-3 p-3 rounded-lg hover:bg-gray-50 transition-colors text-left"
              >
                {getStatusIcon(topic.status)}
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="font-medium text-gray-800 text-sm">
                      {topic.order}. {topic.title}
                    </span>
                  </div>
                  <p className="text-xs text-gray-500 mt-1 line-clamp-2">
                    {topic.description}
                  </p>
                  <div className="mt-1">
                    {getDifficultyBadge(topic.difficulty)}
                  </div>
                </div>
              </button>
            </li>
          ))}
        </ul>
      </nav>

      <div className="p-4 border-t border-gray-200">
        <button
          onClick={onViewProgress}
          className={`w-full flex items-center justify-center gap-2 px-4 py-2 rounded-lg transition-colors ${
            currentView === 'progress'
              ? 'bg-blue-600 text-white'
              : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
          }`}
        >
          <BarChart3 className="w-5 h-5" />
          <span>学习进度</span>
        </button>
      </div>
    </aside>
  );
}

import { ArrowLeft, CheckCircle, Circle, PlayCircle, Trophy } from 'lucide-react';
import type { Progress } from '../types';

interface ProgressDashboardProps {
  progress: Progress;
  onBack: () => void;
}

export default function ProgressDashboard({ progress, onBack }: ProgressDashboardProps) {
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="w-6 h-6 text-green-500" />;
      case 'in_progress':
        return <PlayCircle className="w-6 h-6 text-blue-500" />;
      default:
        return <Circle className="w-6 h-6 text-gray-300" />;
    }
  };

  const getStatusText = (status: string) => {
    switch (status) {
      case 'completed':
        return '已完成';
      case 'in_progress':
        return '进行中';
      default:
        return '未开始';
    }
  };

  return (
    <div className="h-full overflow-y-auto p-6">
      <div className="max-w-3xl mx-auto">
        {/* Header */}
        <div className="flex items-center gap-4 mb-8">
          <button
            onClick={onBack}
            className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <ArrowLeft className="w-5 h-5 text-gray-600" />
          </button>
          <h2 className="text-2xl font-bold text-gray-800">学习进度</h2>
        </div>

        {/* Progress Overview */}
        <div className="bg-white rounded-xl border border-gray-200 p-6 mb-6">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="text-lg font-semibold text-gray-800">总体进度</h3>
              <p className="text-gray-500 text-sm">
                {progress.completed_topics} / {progress.total_topics} 个主题已完成
              </p>
            </div>
            {progress.progress_percentage >= 100 && (
              <div className="flex items-center gap-2 text-yellow-600">
                <Trophy className="w-8 h-8" />
                <span className="font-bold">完成！</span>
              </div>
            )}
          </div>

          {/* Progress Bar */}
          <div className="w-full h-4 bg-gray-200 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-blue-500 to-blue-600 transition-all duration-500"
              style={{ width: `${Math.min(progress.progress_percentage, 100)}%` }}
            />
          </div>
          <div className="flex justify-between mt-2 text-sm text-gray-500">
            <span>{Math.round(progress.progress_percentage)}% 完成</span>
            <span>
              {progress.in_progress_topics > 0 && `${progress.in_progress_topics} 个进行中`}
            </span>
          </div>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-3 gap-4 mb-6">
          <div className="bg-green-50 rounded-xl p-4 border border-green-100">
            <div className="text-3xl font-bold text-green-600">
              {progress.completed_topics}
            </div>
            <div className="text-green-700 text-sm">已完成</div>
          </div>
          <div className="bg-blue-50 rounded-xl p-4 border border-blue-100">
            <div className="text-3xl font-bold text-blue-600">
              {progress.in_progress_topics}
            </div>
            <div className="text-blue-700 text-sm">进行中</div>
          </div>
          <div className="bg-gray-50 rounded-xl p-4 border border-gray-200">
            <div className="text-3xl font-bold text-gray-600">
              {progress.total_topics - progress.completed_topics - progress.in_progress_topics}
            </div>
            <div className="text-gray-700 text-sm">待学习</div>
          </div>
        </div>

        {/* Topics List */}
        <div className="bg-white rounded-xl border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="font-semibold text-gray-800">学习主题</h3>
          </div>
          <ul className="divide-y divide-gray-100">
            {progress.topics.map((topic) => (
              <li key={topic.id} className="px-6 py-4 flex items-center gap-4">
                {getStatusIcon(topic.status)}
                <div className="flex-1">
                  <div className="font-medium text-gray-800">
                    {topic.order}. {topic.title}
                  </div>
                  <div className="text-sm text-gray-500">{topic.description}</div>
                </div>
                <span
                  className={`px-3 py-1 rounded-full text-xs font-medium ${
                    topic.status === 'completed'
                      ? 'bg-green-100 text-green-700'
                      : topic.status === 'in_progress'
                      ? 'bg-blue-100 text-blue-700'
                      : 'bg-gray-100 text-gray-600'
                  }`}
                >
                  {getStatusText(topic.status)}
                </span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}

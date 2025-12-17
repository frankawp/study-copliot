import { useState } from 'react';
import { Link2, Loader2, BookOpen } from 'lucide-react';

interface DocInputProps {
  onSubmit: (url: string) => void;
  loading: boolean;
}

const QUICK_LINKS = [
  {
    name: 'Pandas 10分钟入门',
    url: 'https://pandas.pydata.org/docs/user_guide/10min.html',
    icon: '🐼',
  },
  {
    name: 'NumPy 快速入门',
    url: 'https://numpy.org/doc/stable/user/quickstart.html',
    icon: '🔢',
  },
  {
    name: 'React 官方教程',
    url: 'https://react.dev/learn',
    icon: '⚛️',
  },
  {
    name: 'Python 官方教程',
    url: 'https://docs.python.org/zh-cn/3/tutorial/',
    icon: '🐍',
  },
];

export default function DocInput({ onSubmit, loading }: DocInputProps) {
  const [url, setUrl] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (url.trim()) {
      onSubmit(url.trim());
    }
  };

  const handleQuickLink = (linkUrl: string) => {
    setUrl(linkUrl);
    onSubmit(linkUrl);
  };

  return (
    <div className="flex-1 flex items-center justify-center p-8">
      <div className="max-w-2xl w-full">
        <div className="text-center mb-8">
          <div className="inline-flex items-center justify-center w-16 h-16 bg-blue-100 rounded-full mb-4">
            <BookOpen className="w-8 h-8 text-blue-600" />
          </div>
          <h2 className="text-2xl font-bold text-gray-800 mb-2">
            开始学习技术文档
          </h2>
          <p className="text-gray-600">
            输入任意技术文档的URL，AI将为您生成学习计划并引导学习
          </p>
        </div>

        <form onSubmit={handleSubmit} className="mb-8">
          <div className="flex gap-3">
            <div className="flex-1 relative">
              <Link2 className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
              <input
                type="url"
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                placeholder="https://docs.example.com/getting-started"
                className="w-full pl-12 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none"
                disabled={loading}
              />
            </div>
            <button
              type="submit"
              disabled={loading || !url.trim()}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
            >
              {loading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>加载中...</span>
                </>
              ) : (
                <span>开始学习</span>
              )}
            </button>
          </div>
        </form>

        <div>
          <h3 className="text-sm font-medium text-gray-500 mb-3">快速开始</h3>
          <div className="grid grid-cols-2 gap-3">
            {QUICK_LINKS.map((link) => (
              <button
                key={link.url}
                onClick={() => handleQuickLink(link.url)}
                disabled={loading}
                className="flex items-center gap-3 p-4 bg-white border border-gray-200 rounded-lg hover:border-blue-300 hover:bg-blue-50 transition-colors text-left disabled:opacity-50"
              >
                <span className="text-2xl">{link.icon}</span>
                <div>
                  <div className="font-medium text-gray-800">{link.name}</div>
                  <div className="text-xs text-gray-500 truncate max-w-[200px]">
                    {link.url}
                  </div>
                </div>
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

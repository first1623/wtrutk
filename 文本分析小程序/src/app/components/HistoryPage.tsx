import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { ArrowLeft, Trash2, Search, UserCircle } from 'lucide-react';
import { toast } from 'sonner';
import { useTheme } from './ThemeProvider';

interface HistoryEntry {
  id: number;
  text: string;
  result: {
    core: {
      archetype: string;
      motivation: string[];
    };
  };
  timestamp: string;
}

export default function HistoryPage() {
  const navigate = useNavigate();
  const [history, setHistory] = useState<HistoryEntry[]>([]);
  const [searchQuery, setSearchQuery] = useState('');
  const { theme } = useTheme();

  useEffect(() => {
    const saved = JSON.parse(localStorage.getItem('analysisHistory') || '[]');
    setHistory(saved);
  }, []);

  const handleDelete = (id: number) => {
    const updated = history.filter(item => item.id !== id);
    setHistory(updated);
    localStorage.setItem('analysisHistory', JSON.stringify(updated));
    toast.success('已删除');
  };

  const handleClearAll = () => {
    if (window.confirm('确定要清除所有历史记录吗？')) {
      setHistory([]);
      localStorage.removeItem('analysisHistory');
      toast.success('已清除所有记录');
    }
  };

  const filteredHistory = history.filter(item =>
    item.text.toLowerCase().includes(searchQuery.toLowerCase()) ||
    item.result.core.archetype.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const formatDate = (timestamp: string) => {
    const date = new Date(timestamp);
    const now = new Date();
    const diffInHours = (now.getTime() - date.getTime()) / (1000 * 60 * 60);

    if (diffInHours < 24) {
      return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' });
    }
    return date.toLocaleDateString('zh-CN', { month: 'numeric', day: 'numeric' });
  };

  return (
    <div className="min-h-screen bg-background pb-20" style={theme === 'purple' ? {
      backgroundImage: 'radial-gradient(circle at 50% 0%, rgba(147, 51, 234, 0.15) 0%, transparent 50%)'
    } : {}}>
      <div className="max-w-3xl mx-auto px-4 py-6">
        <div className="flex items-center justify-between mb-6">
          <button
            onClick={() => navigate('/')}
            className={`flex items-center gap-2 text-muted-foreground hover:text-foreground transition-all ${
              theme === 'purple' ? 'hover:drop-shadow-[0_0_8px_rgba(147,51,234,0.6)]' : ''
            }`}
          >
            <ArrowLeft className="w-4 h-4" />
            返回
          </button>
          {history.length > 0 && (
            <button
              onClick={handleClearAll}
              className={`text-sm text-destructive hover:underline transition-all ${
                theme === 'purple' ? 'hover:drop-shadow-[0_0_8px_rgba(220,38,38,0.6)]' : ''
              }`}
            >
              清除所有
            </button>
          )}
        </div>

        <h2 className="mb-6">历史记录</h2>

        <div className="mb-6">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="搜索历史记录..."
              className={`w-full pl-10 pr-4 py-3 rounded-xl border border-border bg-input-background focus:outline-none focus:ring-2 focus:ring-primary/20 ${
                theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)]' : ''
              }`}
            />
          </div>
        </div>

        {filteredHistory.length === 0 ? (
          <div className="text-center py-16">
            <div className="w-16 h-16 rounded-full bg-muted/30 flex items-center justify-center mx-auto mb-4">
              <UserCircle className="w-8 h-8 text-muted-foreground" />
            </div>
            <p className="text-muted-foreground">
              {searchQuery ? '没有找到匹配的记录' : '还没有分析记录'}
            </p>
          </div>
        ) : (
          <div className="space-y-3">
            {filteredHistory.map((item) => (
              <div
                key={item.id}
                className={`p-4 rounded-xl border border-border bg-card hover:border-primary/50 transition-all ${
                  theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)] hover:shadow-[0_8px_30px_rgba(217,70,239,0.3)]' : ''
                }`}
              >
                <div className="flex items-start gap-3">
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-xs text-muted-foreground">
                        {formatDate(item.timestamp)}
                      </span>
                      <span className={`px-2 py-0.5 rounded text-xs bg-primary/10 text-primary ${
                        theme === 'purple' ? 'shadow-[0_0_12px_rgba(147,51,234,0.4)]' : ''
                      }`}>
                        {item.result.core.archetype.split(' ')[0]}
                      </span>
                    </div>
                    <p className="text-sm line-clamp-2 mb-2">{item.text}</p>
                    <div className="flex flex-wrap gap-1">
                      {item.result.core.motivation.slice(0, 2).map((m, i) => (
                        <span key={i} className="text-xs text-muted-foreground">
                          {m}
                          {i < Math.min(item.result.core.motivation.length - 1, 1) && ' • '}
                        </span>
                      ))}
                    </div>
                  </div>
                  <button
                    onClick={() => handleDelete(item.id)}
                    className="p-2 hover:bg-destructive/10 rounded-lg text-destructive"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

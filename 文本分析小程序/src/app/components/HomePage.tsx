import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { ArrowRight, Sparkles } from 'lucide-react';
import { useTheme } from './ThemeProvider';

const examples = [
  {
    id: 1,
    title: '职场沟通',
    text: '我觉得这个项目我做了很多,但是好像没有人看到...'
  },
  {
    id: 2,
    title: '亲密关系',
    text: '随便你吧,你想怎么样就怎么样'
  },
  {
    id: 3,
    title: '团队反馈',
    text: '这次做得还行,不过下次可以更细心一点'
  }
];

export default function HomePage() {
  const [text, setText] = useState('');
  const navigate = useNavigate();
  const { theme, toggleTheme } = useTheme();

  const handleAnalyze = (mode: 'standard' | 'deep') => {
    if (text.trim()) {
      navigate('/result', { state: { text, mode } });
    }
  };

  const handleExampleClick = (exampleText: string) => {
    setText(exampleText);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const charCount = text.length;
  const maxChars = 500;

  return (
    <div className="min-h-screen bg-background pb-20" style={theme === 'purple' ? {
      backgroundImage: 'radial-gradient(circle at 50% 0%, rgba(147, 51, 234, 0.15) 0%, transparent 50%)'
    } : {}}>
      <div className="max-w-2xl mx-auto px-4 py-8">
        <div className="text-center mb-12">
          <h1
            onClick={toggleTheme}
            className={`mb-2 cursor-pointer transition-all duration-300 hover:scale-105 ${
              theme === 'purple'
                ? 'bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent drop-shadow-[0_0_30px_rgba(147,51,234,0.5)]'
                : ''
            }`}
            style={theme === 'purple' ? {
              filter: 'drop-shadow(0 0 20px rgba(217,70,239,0.4)) drop-shadow(0 4px 20px rgba(147,51,234,0.6))'
            } : {}}
            title="点击切换主题"
          >
            言外之意
          </h1>
          <p className="text-muted-foreground text-sm">
            {theme === 'purple' ? 'Elegant Health Luxury' : '读懂字里行间'}
          </p>
        </div>

        <div className="mb-6">
          <div className="relative">
            <textarea
              value={text}
              onChange={(e) => setText(e.target.value.slice(0, maxChars))}
              placeholder="粘贴或输入待分析的文本..."
              className={`w-full h-40 p-4 rounded-2xl border border-border bg-input-background resize-none focus:outline-none focus:ring-2 focus:ring-primary/20 ${
                theme === 'purple' ? 'shadow-[0_8px_30px_rgba(147,51,234,0.15)]' : ''
              }`}
            />
            <div className="absolute bottom-3 right-3 text-xs text-muted-foreground">
              {charCount}/{maxChars}
            </div>
          </div>
        </div>

        <div className="flex gap-3 mb-12">
          <button
            onClick={() => handleAnalyze('standard')}
            disabled={!text.trim()}
            className={`flex-1 py-3 px-6 rounded-xl border-2 border-primary text-primary hover:bg-primary/5 disabled:opacity-40 disabled:cursor-not-allowed transition-all ${
              theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.25)] hover:shadow-[0_8px_30px_rgba(147,51,234,0.4)]' : ''
            }`}
          >
            标准分析
          </button>
          <button
            onClick={() => handleAnalyze('deep')}
            disabled={!text.trim()}
            className={`flex-1 py-3 px-6 rounded-xl bg-primary text-primary-foreground hover:bg-primary/90 disabled:opacity-40 disabled:cursor-not-allowed transition-all flex items-center justify-center gap-2 ${
              theme === 'purple' ? 'shadow-[0_8px_30px_rgba(147,51,234,0.5)] hover:shadow-[0_12px_40px_rgba(217,70,239,0.6)] hover:scale-105' : ''
            }`}
          >
            <Sparkles className={`w-4 h-4 ${theme === 'purple' ? 'drop-shadow-[0_0_4px_rgba(255,255,255,0.8)]' : ''}`} />
            深度分析
          </button>
        </div>

        <div>
          <h3 className="mb-4 text-muted-foreground">试试示例</h3>
          <div className="flex gap-3 overflow-x-auto pb-2">
            {examples.map((example) => (
              <button
                key={example.id}
                onClick={() => handleExampleClick(example.text)}
                className={`flex-shrink-0 w-64 p-4 rounded-xl border border-border bg-card hover:border-primary/50 transition-all text-left ${
                  theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)] hover:shadow-[0_8px_30px_rgba(217,70,239,0.3)]' : ''
                }`}
              >
                <div className="font-medium mb-2">{example.title}</div>
                <div className="text-sm text-muted-foreground line-clamp-2">
                  {example.text}
                </div>
                <ArrowRight className="w-4 h-4 mt-2 text-primary" />
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

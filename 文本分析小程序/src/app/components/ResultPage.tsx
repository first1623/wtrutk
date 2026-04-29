import { useLocation, useNavigate } from 'react-router-dom';
import { useState, useEffect } from 'react';
import {
  ChevronDown,
  ChevronUp,
  Copy,
  Share2,
  Save,
  ArrowLeft,
  UserCircle,
  Target,
  MessageCircle,
  AlertCircle,
  Scale,
  Brain,
  Zap
} from 'lucide-react';
import { toast } from 'sonner';
import { useTheme } from './ThemeProvider';

interface AnalysisResult {
  core: {
    archetype: string;
    motivation: string[];
    actualMeaning: string;
  };
  extended?: {
    cognitiveBiases: string[];
    powerStance: string;
    hiddenDemand: string;
    defaultAssumptions: string[];
  };
}

export default function ResultPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const { text, mode } = location.state || {};
  const [isAnalyzing, setIsAnalyzing] = useState(true);
  const [showExtended, setShowExtended] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const { theme } = useTheme();

  useEffect(() => {
    if (!text) {
      navigate('/');
      return;
    }

    setTimeout(() => {
      const mockResult: AnalysisResult = {
        core: {
          archetype: '受害者 + 被低估的贡献者',
          motivation: ['宣泄挫折情绪', '寻求认同与支持', '表达不公平感受'],
          actualMeaning: '我在这个项目中付出了很多努力,但感觉没有得到应有的认可和重视。这让我感到沮丧和不被理解。'
        },
        extended: mode === 'deep' ? {
          cognitiveBiases: ['过度概括', '读心术', '情绪化推理'],
          powerStance: '下位 - 期待他人认可',
          hiddenDemand: '请对方认同我的不公感受,并给予支持',
          defaultAssumptions: [
            '认为努力应当被看见',
            '默认他人理解自己的付出',
            '期望获得明确的认可反馈'
          ]
        } : undefined
      };

      setResult(mockResult);
      setIsAnalyzing(false);
    }, 2000);
  }, [text, mode, navigate]);

  const handleCopy = () => {
    if (result) {
      const content = `原型: ${result.core.archetype}\n动机: ${result.core.motivation.join(', ')}\n实际传达: ${result.core.actualMeaning}`;
      navigator.clipboard.writeText(content);
      toast.success('已复制到剪贴板');
    }
  };

  const handleSave = () => {
    const history = JSON.parse(localStorage.getItem('analysisHistory') || '[]');
    const newEntry = {
      id: Date.now(),
      text,
      result,
      timestamp: new Date().toISOString()
    };
    history.unshift(newEntry);
    localStorage.setItem('analysisHistory', JSON.stringify(history.slice(0, 20)));
    toast.success('已保存到历史记录');
  };

  if (isAnalyzing) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center">
        <div className="text-center">
          <div className={`w-16 h-16 border-4 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-4 ${
            theme === 'purple' ? 'drop-shadow-[0_0_20px_rgba(147,51,234,0.6)]' : ''
          }`}></div>
          <p className="text-muted-foreground">正在深度理解中...</p>
        </div>
      </div>
    );
  }

  if (!result) return null;

  return (
    <div className="min-h-screen bg-background pb-24" style={theme === 'purple' ? {
      backgroundImage: 'radial-gradient(circle at 50% 0%, rgba(147, 51, 234, 0.15) 0%, transparent 50%)'
    } : {}}>
      <div className="max-w-3xl mx-auto px-4 py-6">
        <button
          onClick={() => navigate('/')}
          className={`flex items-center gap-2 text-muted-foreground hover:text-foreground mb-6 transition-all ${
            theme === 'purple' ? 'hover:drop-shadow-[0_0_8px_rgba(147,51,234,0.6)]' : ''
          }`}
        >
          <ArrowLeft className="w-4 h-4" />
          返回
        </button>

        <h2 className="mb-6">分析完成</h2>

        <div className={`mb-6 p-4 rounded-xl bg-muted/30 border border-border ${
          theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.15)]' : ''
        }`}>
          <div className="text-sm text-muted-foreground mb-1">原始文本</div>
          <p className="text-sm">{text}</p>
        </div>

        <div className="space-y-4 mb-6">
          <div className={`p-6 rounded-2xl border-2 border-primary/30 bg-card ${
            theme === 'purple' ? 'shadow-[0_12px_40px_rgba(147,51,234,0.3)]' : ''
          }`}>
            <div className="grid gap-6">
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <UserCircle className={`w-5 h-5 text-primary ${
                    theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(147,51,234,0.6)]' : ''
                  }`} />
                  <h4>原型识别</h4>
                </div>
                <p className="text-foreground">{result.core.archetype}</p>
              </div>

              <div>
                <div className="flex items-center gap-2 mb-3">
                  <Target className={`w-5 h-5 text-primary ${
                    theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(147,51,234,0.6)]' : ''
                  }`} />
                  <h4>潜在动机</h4>
                </div>
                <ul className="space-y-2">
                  {result.core.motivation.map((item, index) => (
                    <li key={index} className="flex items-start gap-2">
                      <span className="w-1.5 h-1.5 rounded-full bg-primary mt-2 flex-shrink-0"></span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-2 mb-3">
                  <MessageCircle className={`w-5 h-5 text-primary ${
                    theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(147,51,234,0.6)]' : ''
                  }`} />
                  <h4>实际传达</h4>
                </div>
                <p className="text-foreground">{result.core.actualMeaning}</p>
              </div>
            </div>
          </div>

          {result.extended && (
            <div className={`border border-border rounded-2xl overflow-hidden ${
              theme === 'purple' ? 'shadow-[0_8px_30px_rgba(217,70,239,0.25)]' : ''
            }`}>
              <button
                onClick={() => setShowExtended(!showExtended)}
                className={`w-full p-4 flex items-center justify-between bg-muted/20 hover:bg-muted/40 transition-all ${
                  theme === 'purple' ? 'hover:shadow-[inset_0_0_20px_rgba(147,51,234,0.1)]' : ''
                }`}
              >
                <span className="font-medium">扩展维度分析</span>
                {showExtended ? (
                  <ChevronUp className="w-5 h-5" />
                ) : (
                  <ChevronDown className="w-5 h-5" />
                )}
              </button>

              {showExtended && (
                <div className="p-6 space-y-6">
                  <div>
                    <div className="flex items-center gap-2 mb-3">
                      <Brain className={`w-5 h-5 text-accent ${
                        theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(217,70,239,0.6)]' : ''
                      }`} />
                      <h4>认知扭曲</h4>
                    </div>
                    <div className="flex flex-wrap gap-2">
                      {result.extended.cognitiveBiases.map((bias, index) => (
                        <span
                          key={index}
                          className={`px-3 py-1 rounded-full bg-accent/10 text-accent border border-accent/30 text-sm ${
                            theme === 'purple' ? 'shadow-[0_0_15px_rgba(217,70,239,0.3)]' : ''
                          }`}
                        >
                          {bias}
                        </span>
                      ))}
                    </div>
                  </div>

                  <div>
                    <div className="flex items-center gap-2 mb-3">
                      <Scale className={`w-5 h-5 text-accent ${
                        theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(217,70,239,0.6)]' : ''
                      }`} />
                      <h4>权力姿态</h4>
                    </div>
                    <div className="flex items-center gap-3">
                      <div className={`flex-1 h-2 bg-muted rounded-full overflow-hidden ${
                        theme === 'purple' ? 'shadow-[inset_0_0_8px_rgba(147,51,234,0.3)]' : ''
                      }`}>
                        <div className={`h-full w-1/3 bg-accent ${
                          theme === 'purple' ? 'shadow-[0_0_12px_rgba(217,70,239,0.8)]' : ''
                        }`}></div>
                      </div>
                      <span className="text-sm text-muted-foreground">
                        {result.extended.powerStance}
                      </span>
                    </div>
                  </div>

                  <div>
                    <div className="flex items-center gap-2 mb-3">
                      <Zap className={`w-5 h-5 text-accent ${
                        theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(217,70,239,0.6)]' : ''
                      }`} />
                      <h4>隐含指令</h4>
                    </div>
                    <div className={`p-4 rounded-xl bg-accent/5 border border-accent/20 ${
                      theme === 'purple' ? 'shadow-[0_0_20px_rgba(217,70,239,0.2)]' : ''
                    }`}>
                      <p className="text-sm">{result.extended.hiddenDemand}</p>
                    </div>
                  </div>

                  <div>
                    <div className="flex items-center gap-2 mb-3">
                      <AlertCircle className={`w-5 h-5 text-accent ${
                        theme === 'purple' ? 'drop-shadow-[0_0_8px_rgba(217,70,239,0.6)]' : ''
                      }`} />
                      <h4>缺省前提</h4>
                    </div>
                    <ul className="space-y-2">
                      {result.extended.defaultAssumptions.map((item, index) => (
                        <li key={index} className="flex items-start gap-2 text-sm">
                          <span className="w-1.5 h-1.5 rounded-full bg-accent mt-1.5 flex-shrink-0"></span>
                          <span>{item}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              )}
            </div>
          )}
        </div>

        <div
          className={`fixed bottom-0 left-0 right-0 bg-background/95 backdrop-blur-md border-t border-border p-4 ${
            theme === 'purple' ? 'shadow-[0_-8px_30px_rgba(147,51,234,0.2)]' : ''
          }`}
          style={theme === 'purple' ? {
            backgroundImage: 'linear-gradient(to top, rgba(147, 51, 234, 0.05), transparent)'
          } : {}}
        >
          <div className="max-w-3xl mx-auto flex gap-3">
            <button
              onClick={handleCopy}
              className={`flex-1 py-3 px-6 rounded-xl border border-border hover:bg-muted/20 flex items-center justify-center gap-2 transition-all ${
                theme === 'purple' ? 'hover:shadow-[0_4px_20px_rgba(147,51,234,0.3)]' : ''
              }`}
            >
              <Copy className="w-4 h-4" />
              复制结果
            </button>
            <button
              onClick={handleSave}
              className={`flex-1 py-3 px-6 rounded-xl border border-border hover:bg-muted/20 flex items-center justify-center gap-2 transition-all ${
                theme === 'purple' ? 'hover:shadow-[0_4px_20px_rgba(147,51,234,0.3)]' : ''
              }`}
            >
              <Save className="w-4 h-4" />
              保存
            </button>
            <button
              onClick={() => navigate('/')}
              className={`flex-1 py-3 px-6 rounded-xl bg-primary text-primary-foreground hover:bg-primary/90 flex items-center justify-center gap-2 transition-all ${
                theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.4)] hover:shadow-[0_8px_30px_rgba(217,70,239,0.5)]' : ''
              }`}
            >
              继续分析
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

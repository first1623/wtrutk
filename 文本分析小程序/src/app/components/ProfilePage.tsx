import { useNavigate } from 'react-router-dom';
import { ArrowLeft, Shield, MessageSquare, Settings } from 'lucide-react';
import { useTheme } from './ThemeProvider';

export default function ProfilePage() {
  const navigate = useNavigate();
  const { theme } = useTheme();

  return (
    <div className="min-h-screen bg-background pb-20" style={theme === 'purple' ? {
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

        <h2 className="mb-6">个人中心</h2>

        <div className="space-y-3">
          <div className={`p-4 rounded-xl border border-border bg-card ${
            theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)]' : ''
          }`}>
            <div className="flex items-center gap-3">
              <div className={`w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center ${
                theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''
              }`}>
                <Settings className="w-6 h-6 text-primary" />
              </div>
              <div>
                <h4>维度偏好设置</h4>
                <p className="text-sm text-muted-foreground">自定义默认分析维度</p>
              </div>
            </div>
          </div>

          <div className={`p-4 rounded-xl border border-border bg-card ${
            theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)]' : ''
          }`}>
            <div className="flex items-center gap-3">
              <div className={`w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center ${
                theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''
              }`}>
                <Shield className="w-6 h-6 text-primary" />
              </div>
              <div className="flex-1">
                <h4>隐私说明</h4>
                <p className="text-sm text-muted-foreground mt-1">
                  所有文本分析仅在本地处理，不会上传至服务器。历史记录保存在您的设备上，不超过24小时自动清理。
                </p>
              </div>
            </div>
          </div>

          <div className={`p-4 rounded-xl border border-border bg-card ${
            theme === 'purple' ? 'shadow-[0_4px_20px_rgba(147,51,234,0.15)]' : ''
          }`}>
            <div className="flex items-center gap-3">
              <div className={`w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center ${
                theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''
              }`}>
                <MessageSquare className="w-6 h-6 text-primary" />
              </div>
              <div>
                <h4>反馈与建议</h4>
                <p className="text-sm text-muted-foreground">帮助我们改进产品</p>
              </div>
            </div>
          </div>
        </div>

        <div className="mt-8 p-4 rounded-xl bg-muted/20 text-center">
          <p className="text-sm text-muted-foreground">
            版本 1.0.0
          </p>
        </div>
      </div>
    </div>
  );
}

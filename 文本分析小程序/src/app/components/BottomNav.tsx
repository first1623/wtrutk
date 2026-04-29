import { useNavigate, useLocation } from 'react-router-dom';
import { Home, History, User } from 'lucide-react';
import { useTheme } from './ThemeProvider';

export default function BottomNav() {
  const navigate = useNavigate();
  const location = useLocation();
  const { theme } = useTheme();

  const isActive = (path: string) => location.pathname === path;

  return (
    <div
      className={`fixed bottom-0 left-0 right-0 bg-background/95 backdrop-blur-md border-t border-border ${
        theme === 'purple' ? 'shadow-[0_-8px_30px_rgba(147,51,234,0.2)]' : ''
      }`}
      style={theme === 'purple' ? {
        backgroundImage: 'linear-gradient(to top, rgba(147, 51, 234, 0.05), transparent)'
      } : {}}
    >
      <div className="max-w-3xl mx-auto px-4 py-3 flex justify-around">
        <button
          onClick={() => navigate('/')}
          className={`flex flex-col items-center gap-1 px-6 py-2 rounded-lg transition-all ${
            isActive('/')
              ? `text-primary bg-primary/10 ${theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''}`
              : 'text-muted-foreground hover:text-foreground'
          }`}
        >
          <Home className="w-5 h-5" />
          <span className="text-xs">首页</span>
        </button>
        <button
          onClick={() => navigate('/history')}
          className={`flex flex-col items-center gap-1 px-6 py-2 rounded-lg transition-all ${
            isActive('/history')
              ? `text-primary bg-primary/10 ${theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''}`
              : 'text-muted-foreground hover:text-foreground'
          }`}
        >
          <History className="w-5 h-5" />
          <span className="text-xs">历史</span>
        </button>
        <button
          onClick={() => navigate('/profile')}
          className={`flex flex-col items-center gap-1 px-6 py-2 rounded-lg transition-all ${
            isActive('/profile')
              ? `text-primary bg-primary/10 ${theme === 'purple' ? 'shadow-[0_0_20px_rgba(147,51,234,0.4)]' : ''}`
              : 'text-muted-foreground hover:text-foreground'
          }`}
        >
          <User className="w-5 h-5" />
          <span className="text-xs">我的</span>
        </button>
      </div>
    </div>
  );
}

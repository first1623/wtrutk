import {
  BrowserRouter,
  Routes,
  Route,
  useLocation,
} from "react-router-dom";
import { Toaster } from "sonner";
import { ThemeProvider } from "./components/ThemeProvider";
import HomePage from "./components/HomePage";
import ResultPage from "./components/ResultPage";
import HistoryPage from "./components/HistoryPage";
import ProfilePage from "./components/ProfilePage";
import BottomNav from "./components/BottomNav";

function AppContent() {
  const location = useLocation();
  const showBottomNav = location.pathname !== "/result";

  return (
    <>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/result" element={<ResultPage />} />
        <Route path="/history" element={<HistoryPage />} />
        <Route path="/profile" element={<ProfilePage />} />
      </Routes>
      {showBottomNav && <BottomNav />}
      <Toaster
        position="top-center"
        toastOptions={{
          style: {
            background: "var(--card)",
            color: "var(--foreground)",
            border: "1px solid var(--border)",
          },
        }}
      />
    </>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <ThemeProvider>
        <AppContent />
      </ThemeProvider>
    </BrowserRouter>
  );
}
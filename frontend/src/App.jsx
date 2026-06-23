import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './hooks/useAuth';
import Navbar from './components/Navbar';
import Landing from './pages/Landing';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import CropPredict from './pages/CropPredict';
import Fertilizer from './pages/Fertilizer';
import Disease from './pages/Disease';
import Insights from './pages/Insights';
import CropEncyclopedia from './pages/CropEncyclopedia';
import WeatherAdvisory from './pages/WeatherAdvisory';
import YieldEstimator from './pages/YieldEstimator';

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Navbar />
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/predict" element={<CropPredict />} />
          <Route path="/fertilizer" element={<Fertilizer />} />
          <Route path="/disease" element={<Disease />} />
          <Route path="/insights" element={<Insights />} />
          <Route path="/crops" element={<CropEncyclopedia />} />
          <Route path="/weather" element={<WeatherAdvisory />} />
          <Route path="/yield" element={<YieldEstimator />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

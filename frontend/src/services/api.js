import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('auth_token');
      window.location.href = '/login';
    }
    return Promise.reject(error.response?.data || error.message);
  }
);

export const apiService = {
  // Authentication
  login: (credentials) => api.post('/auth/login', credentials),
  register: (userData) => api.post('/auth/register', userData),
  
  // Upload endpoints
  uploadFinancialStatement: (formData) => {
    return api.post('/upload/financial-statements', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },
  
  integrateAPI: (apiData) => api.post('/upload/api-integration', apiData),
  
  // Analysis endpoints
  performHealthCheck: (data) => api.post('/analysis/health-check', data),
  assessRisks: (data) => api.post('/analysis/risk-assessment', data),
  calculateCreditScore: (data) => api.post('/analysis/credit-score', data),
  generateForecast: (data) => api.post('/analysis/forecast', data),
  
  // Insights endpoints
  getHealthScore: () => api.get('/insights/health-score'),
  getMetrics: () => api.get('/insights/metrics'),
  getInsights: () => api.get('/insights/summary'),
  getDetailedInsights: () => api.get('/insights/detailed'),
  getRecommendations: () => api.get('/insights/recommendations'),
  
  // Banking endpoints
  getEligibleProducts: () => api.get('/banking/products'),
  applyForProduct: (data) => api.post('/banking/apply', data),
  
  // Report generation
  generateReport: (data) => api.post('/reports/generate', data),
  downloadReport: (reportId) => api.get(`/reports/download/${reportId}`, { responseType: 'blob' }),
  
  // Settings
  updateProfile: (data) => api.put('/user/profile', data),
  updateSettings: (data) => api.put('/user/settings', data),
};

export default apiService;
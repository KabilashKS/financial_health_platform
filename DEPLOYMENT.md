# Financial Health Platform - Deployment Guide

## Project Overview
The Financial Health Platform is an AI-powered web application that provides comprehensive financial analysis for SMEs (Small and Medium Enterprises). It generates detailed PDF reports with financial metrics, analysis, and recommendations in both English and Hindi.

## Features
- **Financial Health Analysis**: Comprehensive analysis of financial metrics with detailed explanations
- **Investor Reports**: Professional investor-ready financial summaries
- **PDF Generation**: Automated PDF report generation with detailed insights
- **Multi-language Support**: English and Hindi language support
- **File Upload**: Support for CSV, Excel, and PDF file uploads
- **Real-time Analysis**: Instant financial health scoring and recommendations

## Deployment Options

### Option 1: Vercel (Recommended for Frontend)
1. **Frontend Deployment**:
   ```bash
   cd frontend
   npm install
   npm run build
   ```
   
2. **Deploy to Vercel**:
   - Install Vercel CLI: `npm i -g vercel`
   - Run: `vercel --prod`
   - Follow prompts to deploy

### Option 2: Netlify
1. **Build the frontend**:
   ```bash
   cd frontend
   npm run build
   ```

2. **Deploy to Netlify**:
   - Drag and drop the `build` folder to netlify.com
   - Or use Netlify CLI

### Option 3: Railway/Render (Full Stack)
1. **Backend Deployment**:
   ```bash
   cd backend
   # Update requirements.txt if needed
   # Deploy to Railway/Render with GitHub integration
   ```

2. **Environment Variables**:
   - Set up CORS origins
   - Configure any API keys

### Option 4: AWS/Azure/GCP
1. **Frontend**: Deploy as static site to S3/AWS Amplify
2. **Backend**: Deploy as container to ECS/AWS App Runner

## Quick Deployment (Vercel + Railway)

### Step 1: Deploy Frontend to Vercel
```bash
cd frontend
npm install
npm run build
vercel --prod
```

### Step 2: Deploy Backend to Railway
```bash
cd backend
# Create railway.toml
[build]
builder = "NIXPACKS"

[deploy]
startCommand = "python3 -m uvicorn api.main:app --host 0.0.0.0 --port $PORT"
restartPolicyType = "ON_FAILURE"
restartPolicyMaxRetries = 10
```

### Step 3: Update Frontend API URL
In `frontend/src/App.jsx`, update the backend URL:
```javascript
const API_BASE_URL = 'https://your-backend-url.railway.app';
```

## Environment Configuration

### Frontend Environment Variables
- `REACT_APP_API_URL`: Backend API URL

### Backend Environment Variables
- `CORS_ORIGINS`: Allowed frontend URLs
- `PORT`: Server port (default: 8000)

## Submission Checklist

### ✅ Live Deployed URL
- Frontend: Deployed on Vercel/Netlify
- Backend: Deployed on Railway/Render
- Both must be publicly accessible

### ✅ GitHub Repository
- Ensure code is pushed to GitHub
- Include README with setup instructions
- Add .gitignore for node_modules, build files

### ✅ Demo Video
- Record screen capture showing:
  - File upload functionality
  - Report generation
  - PDF download
  - Language switching
- Upload to YouTube (unlisted) or Google Drive

### ✅ Project Description
- Problem statement: SME financial analysis challenges
- Solution: AI-powered financial health platform
- Features and benefits
- Technical implementation details

## Troubleshooting

### Common Issues
1. **CORS Errors**: Update backend CORS settings
2. **Build Failures**: Check dependencies and versions
3. **API Connection**: Verify backend URL in frontend
4. **PDF Generation**: Ensure ReportLab is installed

### Performance Optimization
- Enable gzip compression
- Use CDN for static assets
- Optimize images and fonts
- Implement caching strategies

## Security Considerations
- Input validation for file uploads
- Rate limiting for API endpoints
- HTTPS enforcement
- Environment variable security

## Monitoring and Analytics
- Set up error tracking (Sentry)
- Implement analytics (Google Analytics)
- Monitor API performance
- Log user interactions

## Cost Optimization
- Use serverless for low traffic
- Implement caching
- Optimize database queries
- Monitor resource usage

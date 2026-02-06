#!/bin/bash

# Financial Health Platform - Deployment Script
# This script helps deploy the complete application to production

echo "🚀 Starting Financial Health Platform Deployment..."

# Check if required tools are installed
command -v node >/dev/null 2>&1 || { echo "❌ Node.js is required but not installed."; exit 1; }
command -v npm >/dev/null 2>&1 || { echo "❌ npm is required but not installed."; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "❌ Python3 is required but not installed."; exit 1; }

# Frontend Deployment to Vercel
echo "📦 Building frontend..."
cd frontend
npm install
npm run build

if [ $? -eq 0 ]; then
    echo "✅ Frontend build successful"
else
    echo "❌ Frontend build failed"
    exit 1
fi

echo "🌐 Deploying frontend to Vercel..."
npx vercel --prod

if [ $? -eq 0 ]; then
    echo "✅ Frontend deployed successfully"
    FRONTEND_URL=$(npx vercel ls | grep production | awk '{print $2}')
    echo "🔗 Frontend URL: $FRONTEND_URL"
else
    echo "❌ Frontend deployment failed"
    exit 1
fi

# Backend Deployment to Railway
echo "🔧 Deploying backend to Railway..."
cd ../backend

# Check if Railway CLI is installed
command -v railway >/dev/null 2>&1 || {
    echo "📦 Installing Railway CLI..."
    npm install -g @railway/cli
}

echo "🚀 Deploying to Railway..."
railway up

if [ $? -eq 0 ]; then
    echo "✅ Backend deployed successfully"
    BACKEND_URL=$(railway domain)
    echo "🔗 Backend URL: $BACKEND_URL"
else
    echo "❌ Backend deployment failed"
    exit 1
fi

# Update frontend with backend URL
echo "🔄 Updating frontend configuration..."
cd ../frontend
sed -i "s|http://localhost:8000|$BACKEND_URL|g" src/App.jsx

# Redeploy frontend with updated backend URL
echo "🔄 Redeploying frontend with updated backend URL..."
npm run build
npx vercel --prod --force

echo ""
echo "🎉 Deployment Complete!"
echo "🌐 Frontend: $FRONTEND_URL"
echo "🔧 Backend: $BACKEND_URL"
echo "📚 API Docs: $BACKEND_URL/docs"
echo ""
echo "📝 Don't forget to:"
echo "   1. Update README.md with actual URLs"
echo "   2. Record a demo video"
echo "   3. Test all functionality"
echo "   4. Submit your project!"

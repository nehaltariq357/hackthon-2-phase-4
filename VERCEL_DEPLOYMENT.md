# Phase III: Vercel Deployment Guide

## 🚀 Deploy to Vercel

### Prerequisites
- Vercel account (sign up at https://vercel.com)
- GitHub repository with your code
- Backend deployed and accessible (Railway, Render, or Fly.io)

### Step 1: Prepare Backend for Production

1. **Deploy Backend** (choose one):
   - **Railway**: https://railway.app
   - **Render**: https://render.com
   - **Fly.io**: https://fly.io

2. **Set Environment Variables** on your backend hosting:
   ```
   DATABASE_URL=your-neon-db-url
   SECRET_KEY=your-secret-key
   OPENAI_API_KEY=your-openai-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

3. **Note your backend URL** (e.g., `https://your-app.railway.app`)

### Step 2: Deploy Frontend to Vercel

#### Option A: Deploy via Vercel Dashboard

1. Go to https://vercel.com/new
2. Import your GitHub repository
3. Select the `frontend` directory as the root
4. Add environment variable:
   - **Name**: `NEXT_PUBLIC_API_BASE_URL`
   - **Value**: Your backend URL (e.g., `https://your-app.railway.app`)
5. Click "Deploy"

#### Option B: Deploy via Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend directory
cd frontend

# Login to Vercel
vercel login

# Deploy
vercel

# Follow prompts and set environment variable when asked
```

### Step 3: Configure Environment Variables

In Vercel Dashboard:
1. Go to your project settings
2. Navigate to "Environment Variables"
3. Add:
   - **NEXT_PUBLIC_API_BASE_URL**: Your backend URL

### Step 4: Update Backend CORS

Update your backend `main.py` to allow your Vercel domain:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-app.vercel.app",
        "http://localhost:3000"  # Keep for local development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Step 5: Test Your Deployment

1. Visit your Vercel URL (e.g., `https://your-app.vercel.app`)
2. Register a new user
3. Login
4. Navigate to `/chat`
5. Test the AI chatbot with commands like:
   - "Add a task to buy groceries"
   - "Show me all my tasks"

## 📋 Deployment Checklist

### Backend
- [ ] Backend deployed and accessible
- [ ] Environment variables configured
- [ ] Database connected (Neon DB)
- [ ] OpenAI API key set
- [ ] CORS configured for Vercel domain
- [ ] Health endpoint returns 200

### Frontend
- [ ] Repository pushed to GitHub
- [ ] Vercel project created
- [ ] NEXT_PUBLIC_API_BASE_URL set
- [ ] Build succeeds
- [ ] Chat page accessible
- [ ] Authentication works
- [ ] Chat functionality works

## 🔧 Troubleshooting

### Build Fails on Vercel
- Check build logs in Vercel dashboard
- Ensure all dependencies are in package.json
- Verify Next.js version compatibility

### API Calls Fail
- Verify NEXT_PUBLIC_API_BASE_URL is correct
- Check backend CORS settings
- Ensure backend is accessible from Vercel

### Authentication Issues
- Verify JWT tokens are being sent
- Check backend SECRET_KEY is set
- Ensure user_id matches token

## 🌐 Custom Domain (Optional)

1. Go to Vercel project settings
2. Navigate to "Domains"
3. Add your custom domain
4. Follow DNS configuration instructions
5. Update backend CORS to include custom domain

## 📊 Monitoring

### Vercel Analytics
- Enable in project settings
- Monitor page views and performance

### Backend Monitoring
- Use your hosting provider's monitoring
- Check logs for errors
- Monitor OpenAI API usage

## 🔄 Continuous Deployment

Vercel automatically deploys when you push to your main branch:

```bash
git add .
git commit -m "Update chat feature"
git push origin main
```

Vercel will automatically build and deploy your changes.

## 💡 Tips

1. **Environment Variables**: Never commit .env files to Git
2. **API Keys**: Rotate keys regularly
3. **CORS**: Only allow specific domains in production
4. **Monitoring**: Set up alerts for errors
5. **Backups**: Regular database backups

## 🎉 Success!

Your Phase III AI-powered todo chatbot is now deployed and accessible worldwide!

- **Frontend**: https://your-app.vercel.app
- **Backend**: https://your-backend.railway.app
- **Chat**: https://your-app.vercel.app/chat

Enjoy your production-ready AI task manager! 🚀

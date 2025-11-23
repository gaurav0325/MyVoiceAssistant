# Deployment Guide

This guide provides detailed instructions for deploying the Cloud AI Assistant Bridge to various free-tier cloud platforms.

## Prerequisites

- Git repository with your code
- Account on chosen cloud platform
- API keys configured

## Platform Comparison

| Platform | Free Tier | Deployment Time | Best For |
|----------|-----------|-----------------|----------|
| Railway | 500 hours/month | < 5 min | Fastest deployment |
| Render | 750 hours/month | < 10 min | Most generous free tier |
| Fly.io | 3 VMs (shared CPU) | < 10 min | Best performance |
| Google Cloud Run | 2M requests/month | < 15 min | Enterprise-ready |

## Railway Deployment (Easiest)

### Step 1: Install Railway CLI

```bash
npm i -g @railway/cli
```

### Step 2: Login

```bash
railway login
```

### Step 3: Initialize Project

```bash
cd MyVoiceAssistant
railway init
```

### Step 4: Set Environment Variables

```bash
railway variables set API_KEY=$(openssl rand -hex 32)
railway variables set SECRET_KEY=$(openssl rand -hex 32)
railway variables set STORAGE_TYPE=local
railway variables set STORAGE_PATH=/app/storage
```

### Step 5: Deploy

```bash
railway up
```

### Step 6: Get Your URL

```bash
railway domain
```

Your app will be available at: `https://your-app.railway.app`

## Render Deployment

### Step 1: Create Account

Visit [render.com](https://render.com) and sign up.

### Step 2: Connect GitHub

- Click "New +"
- Select "Web Service"
- Connect your GitHub repository

### Step 3: Configure Service

- **Name**: ai-assistant-bridge
- **Environment**: Python 3
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
- **Plan**: Free

### Step 4: Environment Variables

Add these environment variables in Render dashboard:

```
API_KEY: [Auto-generate or paste your key]
SECRET_KEY: [Auto-generate or paste your key]
STORAGE_TYPE: local
STORAGE_PATH: /opt/render/project/src/storage
PYTHON_VERSION: 3.11.0
```

### Step 5: Deploy

Click "Create Web Service" - Render will automatically deploy.

### Step 6: Monitor

Check the logs in Render dashboard. Your app will be at:
`https://your-app.onrender.com`

## Fly.io Deployment

### Step 1: Install Fly CLI

**macOS/Linux:**
```bash
curl -L https://fly.io/install.sh | sh
```

**Windows (PowerShell):**
```powershell
iwr https://fly.io/install.ps1 -useb | iex
```

### Step 2: Login

```bash
fly auth login
```

### Step 3: Launch App

```bash
cd MyVoiceAssistant
fly launch
```

Follow the prompts:
- Choose an app name (or leave blank for auto-generated)
- Select a region (closest to you)
- Don't deploy yet when asked

### Step 4: Set Secrets

```bash
fly secrets set API_KEY=$(openssl rand -hex 32)
fly secrets set SECRET_KEY=$(openssl rand -hex 32)
fly secrets set STORAGE_TYPE=local
```

### Step 5: Create Volume for Storage

```bash
fly volumes create storage_data --size 1
```

### Step 6: Deploy

```bash
fly deploy
```

### Step 7: Open Your App

```bash
fly open
```

Your app will be at: `https://your-app.fly.dev`

## Google Cloud Run Deployment

### Step 1: Install gcloud CLI

Download from: https://cloud.google.com/sdk/docs/install

### Step 2: Login and Set Project

```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

### Step 3: Build Container

```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/ai-assistant-bridge
```

### Step 4: Deploy to Cloud Run

```bash
gcloud run deploy ai-assistant-bridge \
  --image gcr.io/YOUR_PROJECT_ID/ai-assistant-bridge \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars API_KEY=your-api-key,SECRET_KEY=your-secret-key,STORAGE_TYPE=local
```

### Step 5: Get Service URL

```bash
gcloud run services describe ai-assistant-bridge --region us-central1 --format 'value(status.url)'
```

## Post-Deployment Steps

### 1. Test Your Deployment

```bash
# Replace with your actual URL
curl https://your-app.onrender.com/health
```

Expected response:
```json
{
  "status": "healthy",
  "storage": "local",
  "app": "AI Assistant Bridge",
  "version": "1.0.0"
}
```

### 2. Test Authentication

```bash
curl -H "X-API-Key: your-api-key" \
  https://your-app.onrender.com/api/files/list
```

### 3. Import Postman Collection

1. Open Postman
2. File → Import
3. Select `postman_collection.json`
4. Update the `base_url` variable to your deployed URL
5. Update the `api_key` variable
6. Test all endpoints

### 4. Configure ChatGPT Custom GPT

1. Go to ChatGPT
2. Create a new Custom GPT
3. Add your API URL
4. Configure authentication with your API key
5. Import API schema from: `https://your-app.onrender.com/openapi.json`

## Monitoring and Maintenance

### Check Logs

**Railway:**
```bash
railway logs
```

**Render:**
- View in dashboard at render.com

**Fly.io:**
```bash
fly logs
```

**Google Cloud Run:**
```bash
gcloud run services logs read ai-assistant-bridge --region us-central1
```

### Monitor Usage

Free tier limits:
- Railway: 500 hours/month, 512MB RAM
- Render: 750 hours/month, 512MB RAM
- Fly.io: 3 VMs (shared CPU), 256MB RAM each
- Google Cloud Run: 2M requests/month, 360K GB-seconds

### Scaling Considerations

If you exceed free tier:
1. Consider upgrading to paid tier ($5-10/month)
2. Implement caching
3. Optimize cold starts
4. Use CDN for static assets

## Troubleshooting

### Issue: Deployment fails

Check build logs:
- Ensure all dependencies in requirements.txt
- Verify Python version compatibility
- Check Dockerfile syntax

### Issue: App crashes on startup

Common causes:
- Missing environment variables
- Storage directory permissions
- Port binding issues

### Issue: API returns 401 Unauthorized

- Verify API key is set correctly
- Check header format: `X-API-Key: your-key`
- Ensure API key has no extra spaces/newlines

### Issue: Storage errors

- Ensure storage directory exists
- Check write permissions
- For S3, verify AWS credentials

### Issue: Cold starts are slow

Solutions:
- Use Railway or Render (faster cold starts)
- Implement health check pings
- Consider paid tier with no cold starts

## Updating Your Deployment

### Railway
```bash
railway up
```

### Render
- Push to GitHub main branch (auto-deploys)
- Or click "Manual Deploy" in dashboard

### Fly.io
```bash
fly deploy
```

### Google Cloud Run
```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/ai-assistant-bridge
gcloud run deploy ai-assistant-bridge --image gcr.io/YOUR_PROJECT_ID/ai-assistant-bridge
```

## Environment-Specific Configuration

### Development
```env
DEBUG=True
STORAGE_TYPE=local
STORAGE_PATH=./storage
```

### Production
```env
DEBUG=False
STORAGE_TYPE=s3  # or local
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
S3_BUCKET_NAME=your-bucket
```

## Security Checklist

- [ ] API keys are set and secure
- [ ] HTTPS is enabled (automatic on all platforms)
- [ ] CORS is properly configured
- [ ] Storage is not publicly accessible
- [ ] Environment variables are not in code
- [ ] Regular security updates applied

## Cost Optimization

1. Use local storage instead of S3 on free tier
2. Implement request caching
3. Optimize document processing
4. Monitor and limit file sizes
5. Use health checks sparingly to avoid billing

## Next Steps

1. Configure custom domain (optional)
2. Set up monitoring/alerts
3. Implement CI/CD pipeline
4. Add webhook notifications
5. Scale to paid tier if needed

---

Need help? Check the main README.md or open an issue on GitHub.

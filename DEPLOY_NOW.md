# Deploy to Cloud NOW - 5 Minute Guide

## Option 1: Railway (Fastest - Recommended)

### Prerequisites
- GitHub account
- Railway account (free)

### Step 1: Push to GitHub (2 minutes)

```bash
cd "C:\Gaurav\Gaurav CV et al\AI project\MyVoiceAssistant"

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - AI Assistant Bridge"

# Create a new repo on GitHub (github.com/new)
# Then connect and push:
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Railway (3 minutes)

1. **Go to Railway**: https://railway.app

2. **Sign up/Login** with GitHub

3. **Click "New Project"**

4. **Select "Deploy from GitHub repo"**

5. **Choose your repository** (the one you just pushed)

6. **Railway will automatically:**
   - Detect the Dockerfile
   - Start building
   - Deploy your app

7. **Add Environment Variables:**
   - Click on your service
   - Go to "Variables" tab
   - Click "New Variable"

   Add these:
   ```
   API_KEY = [click "Generate" or paste your own secure key]
   SECRET_KEY = [click "Generate" or paste your own secure key]
   STORAGE_TYPE = local
   STORAGE_PATH = /app/storage
   ```

8. **Generate Domain:**
   - Go to "Settings" tab
   - Scroll to "Networking"
   - Click "Generate Domain"
   - Copy your URL (like: `your-app.railway.app`)

### Step 3: Test Your Deployment (30 seconds)

```bash
# Test health endpoint
curl https://your-app.railway.app/health

# Should return:
# {"status":"healthy","storage":"local",...}
```

### Step 4: Save Your API Key (Important!)

Copy the API_KEY from Railway Variables tab - you'll need it for ChatGPT!

---

## Option 2: Render (Also Easy - Free Tier)

### Step 1: Push to GitHub (same as above)

### Step 2: Deploy on Render (3 minutes)

1. **Go to Render**: https://render.com

2. **Sign up/Login** with GitHub

3. **Click "New +"** → "Web Service"

4. **Connect your GitHub repository**

5. **Configure:**
   - **Name**: ai-assistant-bridge
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

6. **Add Environment Variables:**
   Click "Advanced" → "Add Environment Variable"

   ```
   API_KEY = [generate a random key]
   SECRET_KEY = [generate a random key]
   STORAGE_TYPE = local
   STORAGE_PATH = /opt/render/project/src/storage
   ```

7. **Click "Create Web Service"**

8. **Wait for deployment** (5-10 minutes first time)

9. **Get your URL**: `https://your-app.onrender.com`

### Step 3: Test

```bash
curl https://your-app.onrender.com/health
```

---

## Generate Secure API Keys

Use one of these methods:

**Option 1 - Online:**
- Go to https://www.random.org/strings/
- Generate a 32-character string

**Option 2 - Command Line:**
```bash
# PowerShell (Windows)
-join ((65..90) + (97..122) + (48..57) | Get-Random -Count 32 | % {[char]$_})

# Linux/Mac
openssl rand -hex 32
```

---

## Configure ChatGPT Custom GPT

Once deployed:

1. **Go to ChatGPT**: https://chat.openai.com
2. **My GPTs** → "Create a GPT"
3. **Configure** tab → Add these instructions:

```
You help users manage documents through a cloud API.

When asked to create, read, or edit documents (Word, PDF, PowerPoint),
search YouTube, or manage files, use the available API actions.

Always confirm actions and summarize results clearly.
```

4. **Actions** → "Create new action"

5. **Import from URL**:
   ```
   https://your-app.railway.app/openapi.json
   ```
   OR
   ```
   https://your-app.onrender.com/openapi.json
   ```

6. **Authentication:**
   - Type: **API Key**
   - API Key: **[YOUR API KEY FROM RAILWAY/RENDER]**
   - Auth Type: **Custom**
   - Custom Header Name: **X-API-Key**

7. **Save** your GPT

8. **Test it!**

---

## Test Your Live Deployment

### Test 1: Health Check
```bash
curl https://your-app.railway.app/health
```

### Test 2: List Files
```bash
curl -H "X-API-Key: YOUR-API-KEY" \
  https://your-app.railway.app/api/files/list
```

### Test 3: Create Document
```bash
curl -X POST https://your-app.railway.app/api/word/create \
  -H "X-API-Key: YOUR-API-KEY" \
  -H "Content-Type: application/json" \
  -d '{"file_name":"TestDoc","title":"My First Doc","content":"Hello from the cloud!"}'
```

### Test 4: Read Document
```bash
curl -H "X-API-Key: YOUR-API-KEY" \
  https://your-app.railway.app/api/word/read/TestDoc
```

---

## Use ChatGPT Voice Commands

Now you can use voice from your phone:

1. Open ChatGPT app
2. Go to your Custom GPT
3. Tap microphone 🎤
4. Say commands like:
   - "Create a Word document called MeetingNotes"
   - "What files do I have?"
   - "Add a paragraph to MeetingNotes about project deadlines"
   - "Create a PDF called Report"
   - "Search YouTube for Python tutorials"

---

## Monitoring Your Deployment

### Railway
- Dashboard: https://railway.app/dashboard
- View logs: Click your service → "Deployments" → "View Logs"
- Monitor usage: "Metrics" tab

### Render
- Dashboard: https://dashboard.render.com
- View logs: Click your service → "Logs" tab
- Monitor: "Metrics" tab

---

## Troubleshooting

### Build Failed on Railway

**Check:**
- `requirements.txt` is present
- `Dockerfile` is present
- All files are committed to Git

**Solution:**
```bash
# Check files are committed
git status

# If not, commit them
git add .
git commit -m "Add missing files"
git push
```

Railway will auto-deploy on push.

### Build Failed on Render

**Common Issues:**
- Build command incorrect
- Start command incorrect

**Fix:**
- Build: `pip install -r requirements.txt`
- Start: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`

### App Crashes

**Check logs** and verify:
- Environment variables are set
- API_KEY and SECRET_KEY are present
- STORAGE_TYPE is set to "local"

### 401 Errors from ChatGPT

**Solution:**
- Verify API key in ChatGPT matches Railway/Render
- Check header name is exactly: `X-API-Key`
- No extra spaces in the API key

---

## Free Tier Limits

### Railway
- ✅ 500 hours/month
- ✅ 512MB RAM
- ✅ Shared CPU
- ✅ Perfect for this app

### Render
- ✅ 750 hours/month
- ✅ 512MB RAM
- ✅ Sleeps after 15 min inactivity (wakes on request)
- ✅ Great for personal use

---

## Next Steps After Deployment

1. ✅ Bookmark your app URL
2. ✅ Save your API key securely
3. ✅ Test all endpoints with Postman (import `postman_collection.json`)
4. ✅ Configure ChatGPT Custom GPT
5. ✅ Start using voice commands!

---

## Updating Your Deployment

When you make changes:

```bash
git add .
git commit -m "Update: description of changes"
git push
```

**Railway**: Auto-deploys on git push
**Render**: Auto-deploys on git push to main branch

---

## Cost

Both Railway and Render are **100% FREE** for this application within their free tier limits.

You won't need to pay unless you exceed:
- Railway: 500 hours/month
- Render: 750 hours/month

This app uses minimal resources, so you'll stay well within limits.

---

## Summary Checklist

- [ ] Code pushed to GitHub
- [ ] Deployed on Railway or Render
- [ ] Environment variables set (API_KEY, SECRET_KEY)
- [ ] Domain/URL generated
- [ ] Health endpoint tested
- [ ] API key saved securely
- [ ] ChatGPT Custom GPT created
- [ ] Actions configured with your URL
- [ ] Authentication set up
- [ ] Voice commands tested

**Total Time: ~10 minutes**

---

## Quick Commands Reference

```bash
# Generate API key (Git Bash on Windows)
openssl rand -hex 32

# Test deployment
curl https://your-app.railway.app/health

# Test with API key
curl -H "X-API-Key: YOUR-KEY" https://your-app.railway.app/api/files/list

# Push updates
git add . && git commit -m "Update" && git push
```

---

## Support

- Railway docs: https://docs.railway.app
- Render docs: https://render.com/docs
- This project: See README.md and other docs

---

**You're now live in the cloud! 🚀**

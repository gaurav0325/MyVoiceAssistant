# Local Testing with ChatGPT Voice - Complete Guide

## Overview

To test locally with ChatGPT voice, you need to:
1. Run your API locally
2. Expose it to the internet (so ChatGPT can reach it)
3. Configure ChatGPT Custom GPT to use your local URL
4. Test with voice commands

## Prerequisites

- ChatGPT Plus or Enterprise account (for Custom GPTs)
- Your local machine
- Internet connection

## Option 1: Using ngrok (Recommended for Testing)

### Step 1: Start Your Local Server

```bash
# Windows
cd "C:\Gaurav\Gaurav CV et al\AI project\MyVoiceAssistant"
start.bat

# Linux/Mac
cd MyVoiceAssistant
./start.sh
```

Your server will start at `http://localhost:8000`

### Step 2: Install ngrok

**Download ngrok:**
- Go to https://ngrok.com/download
- Sign up for free account
- Download and install ngrok

**Windows:**
```powershell
# Download from ngrok.com and extract
# Or use chocolatey:
choco install ngrok
```

**Mac:**
```bash
brew install ngrok/ngrok/ngrok
```

**Linux:**
```bash
curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | \
  sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null && \
  echo "deb https://ngrok-agent.s3.amazonaws.com buster main" | \
  sudo tee /etc/apt/sources.list.d/ngrok.list && \
  sudo apt update && sudo apt install ngrok
```

### Step 3: Connect Your ngrok Account

```bash
# Get your authtoken from https://dashboard.ngrok.com/get-started/your-authtoken
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

### Step 4: Expose Your Local Server

Open a NEW terminal/command prompt (keep your server running in the first one):

```bash
ngrok http 8000
```

You'll see output like:
```
ngrok

Session Status                online
Account                       YourName (Plan: Free)
Version                       3.x.x
Region                        United States (us)
Latency                       -
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://abc123.ngrok-free.app -> http://localhost:8000

Connections                   ttl     opn     rt1     rt5     p50     p90
                              0       0       0.00    0.00    0.00    0.00
```

**IMPORTANT:** Copy the `https://abc123.ngrok-free.app` URL - this is your public URL!

### Step 5: Test Your Public URL

```bash
# Test health endpoint
curl https://abc123.ngrok-free.app/health

# Should return:
# {"status":"healthy","storage":"local","app":"AI Assistant Bridge","version":"1.0.0"}
```

### Step 6: Create ChatGPT Custom GPT

1. **Go to ChatGPT**
   - Visit https://chat.openai.com
   - Click your profile → "My GPTs"
   - Click "Create a GPT"

2. **Configure Basic Info**
   - **Name:** Document Assistant (Local)
   - **Description:** Manages my documents through my local API
   - **Instructions:** (paste the instructions below)

**Instructions to paste:**
```
You are a helpful assistant that manages documents through a local API.

When users ask to:
- Create, edit, or read Word documents
- Create or read PDF files
- Create or manage PowerPoint presentations
- Search YouTube
- List, download, or delete files

Make the appropriate API call to perform the action.

Always confirm what you're doing before executing, and summarize results clearly.

Available operations:
- Word: create, read, add paragraphs, add headings, update content, add tables
- PDF: create, read, extract text, merge
- PowerPoint: create, read, add/update slides, delete slides
- YouTube: video info, search, playlist info
- Files: list, download, delete, upload
```

3. **Configure Actions**

Click "Create new action" then "Import from URL"

Enter: `https://abc123.ngrok-free.app/openapi.json`
(Replace with YOUR ngrok URL)

Click "Import"

4. **Set Up Authentication**

In the Actions panel:
- Authentication: API Key
- API Key: `your-api-key-here` (from your .env file)
- Auth Type: Custom
- Custom Header Name: `X-API-Key`

5. **Configure Schema (if manual import needed)**

If automatic import fails, manually add:
- Server URL: `https://abc123.ngrok-free.app`

6. **Test the Actions**

Click "Test" in the actions panel and try:
```json
{
  "file_name": "TestDoc",
  "title": "My Test",
  "content": "Hello World"
}
```

### Step 7: Test with Voice!

Now you can use your Custom GPT with voice:

**On Mobile (iPhone/Android):**
1. Open ChatGPT app
2. Go to "Explore GPTs" or your saved GPTs
3. Select your "Document Assistant (Local)" GPT
4. Tap the microphone icon
5. Speak: "Create a Word document called MeetingNotes with title Team Standup"

**On Desktop:**
1. Go to your Custom GPT
2. Click the microphone icon (if available)
3. Or type naturally: "Create a new document called TestDoc"

### Example Voice Commands

Try these:

1. **"Create a document called TestDoc with some content"**
   - GPT will call POST /api/word/create

2. **"What files do I have?"**
   - GPT will call GET /api/files/list

3. **"Read the TestDoc document"**
   - GPT will call GET /api/word/read/TestDoc

4. **"Add a paragraph to TestDoc saying hello world"**
   - GPT will call POST /api/word/add-paragraph

5. **"Search YouTube for Python tutorials"**
   - GPT will call POST /api/youtube/search

## Option 2: Using localtunnel (Alternative)

If ngrok doesn't work, try localtunnel:

```bash
# Install
npm install -g localtunnel

# Expose your local server
lt --port 8000

# You'll get a URL like: https://random-name.loca.lt
```

Then follow the same ChatGPT setup steps with your localtunnel URL.

## Option 3: Using Cloudflare Tunnel (Free, No Account)

```bash
# Download cloudflared
# Windows: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/

# Run tunnel
cloudflared tunnel --url http://localhost:8000

# You'll get a URL like: https://random.trycloudflare.com
```

Then follow the same ChatGPT setup steps.

## Monitoring Your Requests

### Terminal 1: Your API Server
Watch the logs in your original terminal where you ran `start.bat` or `start.sh`

You'll see:
```
INFO:     127.0.0.1:xxxxx - "POST /api/word/create HTTP/1.1" 200 OK
INFO:     127.0.0.1:xxxxx - "GET /api/files/list HTTP/1.1" 200 OK
```

### Terminal 2: ngrok Dashboard
Visit http://127.0.0.1:4040 in your browser to see:
- All incoming requests
- Request/response details
- Timing information

## Troubleshooting

### Issue: ChatGPT says "Cannot reach the API"

**Solution:**
1. Check ngrok is still running (it stops after 2 hours on free tier)
2. Verify URL is correct in ChatGPT actions
3. Test URL manually: `curl https://your-ngrok-url.ngrok-free.app/health`

### Issue: 401 Unauthorized errors

**Solution:**
1. Check API key is correctly set in ChatGPT Custom GPT
2. Verify header name is exactly: `X-API-Key`
3. Check your .env file has the correct API_KEY

### Issue: ngrok URL changes

**Solution:**
- Free ngrok URLs are temporary and change each restart
- Either update ChatGPT each time, or upgrade to ngrok paid ($8/mo) for persistent URLs
- Or deploy to a real cloud platform (Railway/Render) for permanent URL

### Issue: "Your connection is not private" warning

**Solution:**
- ngrok uses HTTPS automatically, but browsers might warn on first visit
- Click "Advanced" → "Proceed anyway" or use the ngrok URL directly in API calls

## Testing Checklist

- [ ] Local server running on port 8000
- [ ] ngrok running and showing public URL
- [ ] Health endpoint accessible: `curl https://your-url.ngrok-free.app/health`
- [ ] API key set in .env file
- [ ] ChatGPT Custom GPT created
- [ ] Actions imported with your ngrok URL
- [ ] Authentication configured with API key
- [ ] Test API call works in GPT test panel
- [ ] Voice commands working

## Example Test Flow

### Step-by-step Test:

1. **Start server:**
   ```bash
   # Terminal 1
   cd MyVoiceAssistant
   start.bat  # or ./start.sh
   ```

2. **Start ngrok:**
   ```bash
   # Terminal 2
   ngrok http 8000
   # Copy the https://...ngrok-free.app URL
   ```

3. **Test locally:**
   ```bash
   # Terminal 3
   curl http://localhost:8000/health
   ```

4. **Test via ngrok:**
   ```bash
   curl https://abc123.ngrok-free.app/health
   ```

5. **Test with API key:**
   ```bash
   curl -H "X-API-Key: your-api-key" https://abc123.ngrok-free.app/api/files/list
   ```

6. **Set up ChatGPT Custom GPT** (as described above)

7. **Test with voice in ChatGPT app:**
   - "Create a document called TestDoc"
   - Watch Terminal 1 for incoming requests
   - Check Terminal 2 (ngrok dashboard at http://127.0.0.1:4040)

## Important Notes

### ngrok Free Tier Limits
- URLs expire when you stop ngrok
- 2-hour session limit
- URL changes each restart
- Limited to 40 requests/minute

**For permanent testing**, consider:
- Deploy to Railway/Render (still free!)
- Upgrade ngrok ($8/mo for persistent URL)
- Use localtunnel (free but less stable)

### Security Considerations

When testing locally with a public URL:
- ✅ API key authentication protects your endpoints
- ✅ HTTPS is automatic with ngrok
- ⚠️ Anyone with your ngrok URL could attempt requests (blocked by API key)
- ⚠️ Don't commit your API key to Git
- ⚠️ Free ngrok URLs are discoverable

For production, deploy to a cloud platform instead of using ngrok permanently.

## Quick Commands Reference

```bash
# Start local server
cd MyVoiceAssistant && start.bat  # Windows
cd MyVoiceAssistant && ./start.sh # Linux/Mac

# Start ngrok
ngrok http 8000

# Test health
curl https://YOUR-URL.ngrok-free.app/health

# Test with API key
curl -H "X-API-Key: YOUR-KEY" https://YOUR-URL.ngrok-free.app/api/files/list

# Create test document
curl -X POST https://YOUR-URL.ngrok-free.app/api/word/create \
  -H "X-API-Key: YOUR-KEY" \
  -H "Content-Type: application/json" \
  -d '{"file_name":"Test","title":"My Doc","content":"Hello"}'
```

## Next Steps After Local Testing

Once you've tested locally and everything works:

1. **Deploy to cloud** (Railway/Render) - Follow DEPLOYMENT.md
2. **Update ChatGPT Custom GPT** with permanent cloud URL
3. **Share your GPT** with others (optional)
4. **Use from anywhere** without needing your computer on

---

**Need Help?** Check the other documentation files or open an issue on GitHub.

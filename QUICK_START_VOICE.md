# Quick Start: Test with ChatGPT Voice in 5 Minutes

## The Simple Way

### Step 1: Start Your Server (1 minute)

Open Command Prompt in your project folder:

```bash
cd "C:\Gaurav\Gaurav CV et al\AI project\MyVoiceAssistant"
start.bat
```

✅ You should see: `Uvicorn running on http://0.0.0.0:8000`

### Step 2: Install ngrok (2 minutes)

**Option A - Quick Download:**
1. Go to https://ngrok.com/download
2. Sign up (free)
3. Download ngrok for Windows
4. Extract the .exe file to your project folder

**Option B - If you have Chocolatey:**
```bash
choco install ngrok
```

### Step 3: Get Your API Key (30 seconds)

Look in your `.env` file in the project folder.

Find the line: `API_KEY=...`

Copy that key (you'll need it later).

### Step 4: Expose Your Server (30 seconds)

Open a NEW Command Prompt window (keep the first one running):

```bash
cd "C:\Gaurav\Gaurav CV et al\AI project\MyVoiceAssistant"
ngrok http 8000
```

You'll see something like:
```
Forwarding    https://abc-123-def.ngrok-free.app -> http://localhost:8000
```

**📋 COPY THIS URL!** (the https://... part)

### Step 5: Create ChatGPT Custom GPT (3 minutes)

1. **Go to ChatGPT**: https://chat.openai.com

2. **Click**: Your profile picture → "My GPTs" → "Create a GPT"

3. **In the "Create" tab**, tell GPT:
   ```
   Create a GPT that helps me manage documents via API.
   It should handle Word docs, PDFs, PowerPoint, and YouTube searches.
   ```

4. **Switch to "Configure" tab**

5. **Add these Instructions:**
   ```
   You help users manage documents through an API.

   When asked to create, read, or edit documents (Word, PDF, PowerPoint),
   or search YouTube, or manage files, use the available API actions.

   Always confirm what you're doing and summarize results clearly.
   ```

6. **Scroll down to "Actions"** → Click "Create new action"

7. **Authentication:**
   - Type: API Key
   - API Key: [PASTE YOUR API KEY FROM .env FILE]
   - Auth Type: Custom
   - Custom Header Name: `X-API-Key`

8. **Schema:**
   Click "Import from URL"

   Enter: `https://YOUR-NGROK-URL.ngrok-free.app/openapi.json`

   (Replace with your actual ngrok URL from Step 4)

   Click "Import"

9. **Save** → Name it "My Document Assistant"

### Step 6: Test with Voice! (Now!)

**On Your Phone:**
1. Open ChatGPT app
2. Find "My Document Assistant" GPT
3. Tap microphone 🎤
4. Say: **"Create a Word document called TestDoc with content Hello World"**

**On Desktop:**
1. Go to your Custom GPT
2. Type or speak: **"Create a Word document called TestDoc"**

You should see ChatGPT make the API call and confirm the document was created!

## Verify It Worked

Back in your first Command Prompt (where the server is running), you should see:
```
INFO: POST /api/word/create HTTP/1.1" 200 OK
```

Check your files:
```bash
# In a new terminal
curl -H "X-API-Key: YOUR-KEY" http://localhost:8000/api/files/list
```

You should see `TestDoc.docx` in the list!

## More Voice Commands to Try

Once working, try these:

1. **"What files do I have?"**
   - Lists all your documents

2. **"Read the TestDoc document"**
   - Shows you what's inside

3. **"Add a paragraph to TestDoc saying this is a test"**
   - Adds content to the document

4. **"Create a PDF called Report with title Monthly Report"**
   - Creates a PDF

5. **"Search YouTube for FastAPI tutorials"**
   - Searches YouTube

6. **"Create a PowerPoint called Presentation"**
   - Creates a presentation

## Troubleshooting

### "Cannot connect to API"

✅ **Check 1:** Is your server still running? (First Command Prompt window)

✅ **Check 2:** Is ngrok still running? (Second Command Prompt window)

✅ **Check 3:** Test manually:
```bash
curl https://YOUR-NGROK-URL.ngrok-free.app/health
```

### "401 Unauthorized"

✅ **Check:** Your API key in ChatGPT matches your .env file exactly

✅ **Verify:** Header name is `X-API-Key` (case-sensitive!)

### ngrok URL Changed

This happens when you restart ngrok (free tier). Just update the URL in ChatGPT:
1. Go to your GPT → Configure → Actions
2. Update the Server URL
3. Save

## Windows Firewall Warning?

If Windows Firewall asks about Python:
- ✅ Click "Allow access"
- This lets the server accept connections

## Visual Check

You should have 2 Command Prompt windows open:

**Window 1** (Server):
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Started server process
INFO:     Application startup complete.
```

**Window 2** (ngrok):
```
Session Status    online
Forwarding        https://abc-123.ngrok-free.app -> localhost:8000
```

## Keep Both Windows Open

While testing:
- ✅ Keep Window 1 (server) running
- ✅ Keep Window 2 (ngrok) running
- ✅ Use ChatGPT to send voice commands
- ✅ Watch the logs in Window 1 to see requests coming in

## When You're Done Testing

Stop everything:
1. **Window 2** (ngrok): Press `Ctrl+C`
2. **Window 1** (server): Press `Ctrl+C`

## Ready for Production?

Local testing with ngrok is great for testing, but for real use:

**Deploy to Cloud** (still free!):
- Follow DEPLOYMENT.md to deploy to Railway or Render
- Get a permanent URL
- No need to keep your computer running
- Use from anywhere!

---

## Summary: What You Need

✅ 2 Command Prompt windows open
✅ Your API key from .env file
✅ ngrok public URL
✅ ChatGPT Plus account (for Custom GPTs)
✅ ChatGPT mobile app (for voice on phone)

**Total time: ~7 minutes to get voice commands working!**

---

## Quick Reference Card

```
Terminal 1:  start.bat
Terminal 2:  ngrok http 8000
ChatGPT:     Import https://YOUR-URL.ngrok-free.app/openapi.json
Auth:        X-API-Key with your API key
Test:        "Create a Word document called Test"
```

Need more help? See LOCAL_TESTING_GUIDE.md for detailed instructions!

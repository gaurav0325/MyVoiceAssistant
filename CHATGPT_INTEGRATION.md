# ChatGPT Integration Guide

This guide explains how to integrate your deployed Cloud AI Assistant Bridge with ChatGPT to enable voice-controlled document management.

## Option 1: Custom GPT (Recommended)

### Prerequisites

- ChatGPT Plus or Enterprise account
- Deployed Cloud AI Assistant Bridge
- Your API key

### Step 1: Create Custom GPT

1. Go to ChatGPT
2. Click your profile → "My GPTs"
3. Click "Create a GPT"
4. Choose "Configure" tab

### Step 2: Configure GPT Details

**Name:**
```
Document & Media Assistant
```

**Description:**
```
Helps you manage Word documents, PDFs, PowerPoint presentations, and YouTube content through voice commands.
```

**Instructions:**
```
You are a helpful assistant that manages documents and media through a cloud API.

When users ask you to:
- Create, edit, or read Word documents
- Create, read, or manage PDF files
- Create, edit, or manage PowerPoint presentations
- Get YouTube video information or search videos
- Manage files (list, download, delete)

You should make the appropriate API call to perform the requested action.

Always:
1. Confirm what action you're taking
2. Call the API endpoint
3. Summarize the result in natural language
4. Ask if they need anything else

Be conversational and helpful. Treat document operations as if you're the user's personal assistant.

Example interactions:
- "Create a meeting notes document" → Call create word document endpoint
- "Add a paragraph to my notes" → Call add paragraph endpoint
- "What's in my Report PDF?" → Call read PDF endpoint
- "Show me videos about Python" → Call YouTube search endpoint

Available operations: Word (create, read, add content, update), PDF (create, read, extract), PowerPoint (create, add/update slides), YouTube (video info, search), Files (list, download, delete).
```

**Conversation starters:**
```
- "Create a new meeting notes document"
- "What files do I have in storage?"
- "Search YouTube for Python tutorials"
- "Add a slide to my presentation"
```

### Step 3: Configure Actions

1. Click "Create new action"
2. Choose "Import from URL"
3. Enter: `https://your-app.onrender.com/openapi.json`
4. Click "Import"

**Or manually configure:**

**Authentication:**
- Type: API Key
- API Key: Your API key from deployment
- Auth Type: Custom
- Custom Header Name: `X-API-Key`

**Schema:**

Click "Import from URL" and use your deployed app's OpenAPI schema:
```
https://your-app.onrender.com/openapi.json
```

Or manually add actions (see Detailed Actions Configuration below).

### Step 4: Test Your GPT

Test with these prompts:

```
1. "List all my files"
2. "Create a new Word document called TestDoc with content Hello World"
3. "Read the TestDoc document"
4. "Search YouTube for FastAPI tutorials"
```

### Step 5: Save and Share

- Click "Save"
- Choose visibility (Only me / Anyone with link / Public)
- Get shareable link if desired

## Option 2: Function Calling (Advanced)

If you're using the OpenAI API directly, you can use function calling:

```python
import openai

functions = [
    {
        "name": "create_word_document",
        "description": "Create a new Word document",
        "parameters": {
            "type": "object",
            "properties": {
                "file_name": {"type": "string"},
                "title": {"type": "string"},
                "content": {"type": "string"}
            },
            "required": ["file_name"]
        }
    },
    # Add more functions...
]

response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "user", "content": "Create a meeting notes document"}
    ],
    functions=functions,
    function_call="auto"
)
```

## Detailed Actions Configuration

### Action 1: Create Word Document

**Endpoint:**
```
POST https://your-app.onrender.com/api/word/create
```

**Headers:**
```
X-API-Key: {api_key}
Content-Type: application/json
```

**Body:**
```json
{
  "file_name": "string",
  "title": "string",
  "content": "string"
}
```

### Action 2: Read Word Document

**Endpoint:**
```
GET https://your-app.onrender.com/api/word/read/{file_name}
```

**Headers:**
```
X-API-Key: {api_key}
```

### Action 3: List Files

**Endpoint:**
```
GET https://your-app.onrender.com/api/files/list
```

**Headers:**
```
X-API-Key: {api_key}
```

### Action 4: YouTube Search

**Endpoint:**
```
POST https://your-app.onrender.com/api/youtube/search
```

**Headers:**
```
X-API-Key: {api_key}
Content-Type: application/json
```

**Body:**
```json
{
  "query": "string",
  "max_results": 10
}
```

(Add more actions as needed from the Postman collection)

## Example Conversations

### Scenario 1: Creating Meeting Notes

**User:**
> "I need to create meeting notes from today's standup"

**GPT:**
> "I'll create a meeting notes document for you. What would you like to include?"

**User:**
> "Title it 'Daily Standup - Jan 15' and add: Team discussed sprint progress, identified 3 blockers, scheduled follow-up for tomorrow"

**GPT:**
> ✓ Created Word document "Daily Standup - Jan 15"
> Added your notes about the standup meeting. The document includes the sprint progress discussion, blockers, and follow-up scheduling.
>
> Would you like me to add anything else?

### Scenario 2: Managing Documents

**User:**
> "What documents do I have?"

**GPT:**
> Here are your documents:
> - MeetingNotes.docx
> - Daily Standup - Jan 15.docx
> - Monthly Report.pdf
> - PaymentArchitecture.pptx
>
> Would you like me to open or modify any of these?

**User:**
> "Open the Monthly Report"

**GPT:**
> Opening Monthly Report.pdf...
>
> The report contains:
> - 5 pages
> - Summary: Sales increased by 20%, Q1 goals exceeded
> - Sections: Overview, Sales Data, Projections, Recommendations
>
> Would you like me to extract specific information or create a summary?

### Scenario 3: YouTube Integration

**User:**
> "Find me tutorials about FastAPI"

**GPT:**
> Found 10 FastAPI tutorials on YouTube:
>
> 1. "FastAPI Tutorial for Beginners" (15:23) - 500K views
> 2. "Building REST APIs with FastAPI" (32:45) - 250K views
> 3. "FastAPI vs Flask - Which is Better?" (20:10) - 180K views
> ...
>
> Would you like me to get more details about any of these?

### Scenario 4: PowerPoint Creation

**User:**
> "Create a presentation about our Q1 results"

**GPT:**
> I've created a new PowerPoint presentation called "Q1 Results".
>
> What slides would you like me to add?

**User:**
> "Add a slide titled 'Revenue Growth' with bullets: 20% increase, exceeded targets, new customer segments"

**GPT:**
> ✓ Added slide "Revenue Growth" with your bullet points.
>
> What else should we include in the presentation?

## Voice Commands Tips

### Clear Commands Work Best

**Good:**
> "Create a Word document called ProjectPlan with the title 'Project Planning'"

**Better:**
> "Create document ProjectPlan"

**Good:**
> "Add a paragraph to MeetingNotes saying we need to review the budget"

**Better:**
> "Add to MeetingNotes: Review budget by Friday"

### Natural Language Works Too

ChatGPT can understand:
- "Make me a document about..."
- "Put this in my notes..."
- "What's in that PDF?"
- "Change the title to..."
- "Find YouTube videos about..."

## Troubleshooting

### Issue: GPT says it can't access the API

**Fix:**
1. Check your API key is correct in GPT configuration
2. Verify your deployed app is running: `curl https://your-app.onrender.com/health`
3. Check API key header format: `X-API-Key`

### Issue: Authentication errors

**Fix:**
1. Go to GPT configuration
2. Check Authentication section
3. Ensure API key matches your deployed app's `API_KEY` environment variable

### Issue: GPT doesn't understand commands

**Fix:**
1. Update GPT instructions with more examples
2. Use clearer command structure
3. Check that actions are properly configured

### Issue: Timeout errors

**Fix:**
1. Free-tier apps may have cold starts (20-30 seconds)
2. Try the command again after the app warms up
3. Consider upgrading to paid tier for faster responses

## Advanced Integration

### Webhooks for Notifications

Configure webhooks to notify you when operations complete:

```python
# In your GPT instructions, add:
"After completing file operations, provide a summary and ask if the user wants to be notified via webhook"
```

### Multi-Step Workflows

Create complex workflows:

```
User: "Create a project report"
GPT: Creates Word doc, adds title, generates PDF, creates PowerPoint summary
```

Configure in GPT instructions:
```
For "project report" requests:
1. Create a Word document with the project name
2. Add standard sections (Overview, Progress, Risks, Next Steps)
3. Create a matching PDF
4. Create a PowerPoint presentation with key highlights
```

### File Templates

Store templates and reuse:

```
User: "Use the meeting notes template"
GPT: Retrieves template from storage, creates new document based on it
```

## Mobile Usage

### iPhone/iPad

1. Open ChatGPT app
2. Go to your custom GPT
3. Use voice input (microphone button)
4. Speak naturally:
   - "Create meeting notes"
   - "What files do I have"
   - "Add this to my document..."

### Android

Same process as iPhone/iPad.

### Tips for Mobile

- Use shorter, clearer commands
- Pause between commands for better recognition
- Review text before submitting
- Use follow-up questions for corrections

## Best Practices

1. **Be Specific:** Use exact file names when referencing existing files
2. **Confirm Actions:** Review GPT's interpretation before it acts
3. **Use Descriptive Names:** Name files clearly (e.g., "Q1-Sales-Report" not "report")
4. **Regular Backups:** Download important files regularly
5. **Security:** Don't share your custom GPT publicly if it contains sensitive data

## Rate Limits

Free-tier considerations:
- Railway: 500 hours/month
- Render: 750 hours/month
- Cold starts: 20-30 seconds on free tier

Tips:
- Keep GPT active during work hours to avoid cold starts
- Batch related operations together
- Use file list command to see all files at once

## Next Steps

1. Create your custom GPT
2. Test with simple commands
3. Add more complex workflows
4. Share with team (optional)
5. Monitor usage and performance

---

Need help? Check the main README.md or DEPLOYMENT.md

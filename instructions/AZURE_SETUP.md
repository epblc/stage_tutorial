# Azure OpenAI Setup Guide

This guide helps supervisors and students get the necessary credentials to run the chatbot.

## What You Need

To run this chatbot, you need three pieces of information from Azure:

1. **API Key** - A secret password that proves you have permission to use the service
2. **Endpoint** - The URL/address of your Azure OpenAI service
3. **Deployment Name** - The name of your specific GPT-5-mini deployment

## For Supervisors: Setting Up Azure OpenAI

If you haven't already set up Azure OpenAI for your organization, here's a quick overview:

### 1. Create an Azure OpenAI Resource

1. Go to the [Azure Portal](https://portal.azure.com)
2. Click "Create a resource"
3. Search for "Azure OpenAI"
4. Follow the creation wizard to set up your resource

### 2. Deploy the GPT-5-mini Model

1. In your Azure OpenAI resource, go to "Model deployments"
2. Click "Create new deployment"
3. Select **GPT-5-mini** as the model
4. Give it a deployment name (e.g., "gpt-5-mini-deployment")
5. Deploy the model

### 3. Get Your Credentials

#### API Key
1. In your Azure OpenAI resource, go to "Keys and Endpoint"
2. Copy either "KEY 1" or "KEY 2"
3. Keep this secret and secure!

#### Endpoint
1. On the same "Keys and Endpoint" page
2. Copy the "Endpoint" URL
3. It should look something like: `https://your-resource-name.openai.azure.com/`
4. **Important:** Use ONLY the base URL - don't include any path like `/openai/responses` or query parameters like `?api-version=...`
5. Make sure it ends with a `/`

#### Deployment Name
1. Go back to "Model deployments"
2. Note the name you gave your GPT-5-mini deployment
3. This is what you'll use in the code
4. **Important:** The deployment name is usually different from your resource name! Don't confuse the two.

## For Students: Setting Up Your .env File

Once your supervisor gives you the credentials, follow these steps:

### 1. Create the .env file

In the tutorial folder (the same folder as `chatbot.py`), create a new file called `.env`

**On Windows:**
- Right-click in the folder → New → Text Document
- Name it `.env` (delete the `.txt` extension)

**On Mac/Linux:**
- Open Terminal in this folder
- Run: `touch .env`

### 2. Add Your Credentials

Open the `.env` file in a text editor and add these three lines:

```
AZURE_OPENAI_API_KEY=paste-your-api-key-here
AZURE_OPENAI_ENDPOINT=paste-your-endpoint-here
AZURE_OPENAI_DEPLOYMENT_NAME=paste-your-deployment-name-here
```

**Example** (with fake values - yours will look different):
```
AZURE_OPENAI_API_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
AZURE_OPENAI_ENDPOINT=https://my-company-openai.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-5-mini-deployment
```

### 3. Important Notes

- **No spaces** around the `=` sign
- **No quotes** around the values
- Make sure the file is named exactly `.env` (with the dot at the start)
- **The endpoint must be JUST the base URL** - ending with `/` and nothing after it
- **The deployment name is NOT your resource name** - it's the name you gave when deploying the model
- **Never share** your API key or commit the `.env` file to git!

### 4. Test It

Try running the chatbot:
```bash
python chatbot.py
```

If you see an authentication error, double-check that:
- Your `.env` file is in the same folder as `chatbot.py`
- All three values are correct
- There are no extra spaces or quotes
- The API key is active (ask your supervisor)

## Security Best Practices

### For Supervisors:
- Set spending limits on your Azure OpenAI resource
- Monitor usage regularly
- Use separate API keys for different projects/students
- Rotate keys periodically
- Enable Azure's security features (managed identity, network restrictions, etc.)

### For Students:
- **Never** share your API key with anyone
- **Never** commit the `.env` file to git or GitHub
- **Never** post your API key in Discord, Slack, or any public forum
- If you accidentally expose your key, tell your supervisor immediately so they can rotate it

## Cost Information

Azure OpenAI is a paid service. Here's what affects the cost:

- **Number of messages** - Each message you send and receive costs a small amount
- **Message length** - Longer messages cost slightly more
- **Model used** - GPT-5-mini is designed to be cost-effective

For this 2-day tutorial with moderate usage, the cost should be very minimal (typically a few cents).

## Troubleshooting

### "Invalid API key" Error
- Double-check the API key is copied correctly
- Make sure there are no extra spaces
- Verify the key is active in Azure Portal

### "Resource not found" Error (404)
This usually means your endpoint URL has extra parts it shouldn't have:
- ✅ Correct: `https://your-resource-name.openai.azure.com/`
- ❌ Wrong: `https://your-resource-name.openai.azure.com/openai/responses?api-version=2025-04-01-preview`
- The endpoint should be ONLY the base URL ending with `/`
- Remove any `/openai/responses` or API version query parameters
- The SDK automatically adds these for you

### "Deployment not found" Error (404)
This means your deployment name doesn't match what's in Azure:
- The deployment name is NOT the same as your resource name
- Go to Azure Portal → Your Resource → "Model deployments"
- Copy the exact name from the "Name" column (it's case-sensitive!)
- Common mistake: Using "myresource" when the deployment is named "gpt-5-mini-deployment"
- Make sure the GPT-5-mini model is fully deployed and active

### "Rate limit exceeded" Error
- You're sending too many requests too quickly
- Wait a few seconds between messages
- Your supervisor may need to increase rate limits in Azure

### "Unsupported parameter" Errors
If you see errors about `max_tokens` or `temperature`:
- GPT-5-mini has specific parameter requirements
- It uses `max_completion_tokens` instead of `max_tokens`
- It only supports default temperature (cannot be customized)
- The code in this tutorial is already configured correctly for GPT-5-mini
- Don't modify these parameters unless you know what you're doing

## GPT-5-mini Specific Information

GPT-5-mini is a newer model with some differences from older models:

### What's Different:
- ✅ More cost-effective than previous models
- ✅ Fast response times
- ✅ High-quality responses
- ⚠️ Uses `max_completion_tokens` parameter (not `max_tokens`)
- ⚠️ Fixed temperature setting (cannot be customized)
- ⚠️ May have different token limits than GPT-4 models

### What This Means for Students:
- The tutorial code is already set up correctly for GPT-5-mini
- You don't need to change any API parameters
- Focus on building cool features and experimenting with prompts!

## Additional Resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Azure OpenAI Pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/)
- [Python Azure SDK Documentation](https://learn.microsoft.com/en-us/python/api/overview/azure/openai)

---

**Questions?** Ask your supervisor - they're here to help! 🚀

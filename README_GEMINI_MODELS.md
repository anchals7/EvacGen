# 🔍 Testing Gemini Model Access

## Quick Test

Run the test script to see which Gemini models your API key supports:

```bash
python test_gemini_models.py
```

## What It Does

1. ✅ Checks if your API key is configured
2. 📋 Lists all available models via the API
3. 🧪 Tests common model names:
   - `gemini-pro`
   - `gemini-1.5-pro`
   - `gemini-1.5-flash`
   - `gemini-1.5-pro-latest`
   - `gemini-1.5-flash-latest`
   - `gemini-pro-latest`
4. ✅ Shows which models work
5. 💡 Recommends the best model for your tier

## After Running the Test

**Good news!** The code now automatically tries multiple models in order until one works. You don't need to configure anything!

### Automatic Fallback System

The code includes a prioritized list of free-tier compatible models and will automatically:
1. Try the first model in the list
2. If it fails, try the next one
3. Continue until one works
4. Use that model for your request

### Optional: Set a Preferred Model

If you want to prioritize a specific model, add to your `.env` file:
```env
GEMINI_API_KEY=your-api-key
GEMINI_MODEL=gemini-2.5-flash-preview-09-2025
```

The system will try your preferred model first, then fall back to others if needed.

### Current Model Priority List

Based on free-tier compatibility, models are tried in this order:
1. `gemini-2.5-flash-preview-09-2025` (newest, fastest)
2. `gemini-2.5-flash-lite-preview-09-2025`
3. `gemini-2.5-flash-lite`
4. `gemini-flash-latest`
5. `gemini-flash-lite-latest`
6. `gemini-2.0-flash` (stable)
7. ... and more fallbacks

You can see the full list in `llm_rewriter.py` in the `GEMINI_MODEL_FALLBACKS` constant.

## Common Free Tier Models

- **gemini-pro** - Original model (may be deprecated)
- **gemini-1.5-flash** - Fast, efficient model (recommended for free tier)
- **gemini-1.5-pro** - More capable but may have rate limits on free tier

## Troubleshooting

### "Model not found" error
- The model name might not be available for your tier
- Try the test script to find available models
- Free tier typically supports `gemini-1.5-flash` or `gemini-pro`

### "Quota exceeded" error
- You've hit the rate limit for your tier
- Wait a few minutes and try again
- Consider using `gemini-1.5-flash` which has higher rate limits

### "Permission denied" error
- Your API key might not have access to that model
- Check your Google Cloud Console for model access
- Free tier has limited model access


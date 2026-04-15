import os
try:
    import google.generativeai as genai
except ImportError:
    genai = None

def generate_safety_narrative(route_summary, score, is_demo=True):
    if is_demo or not os.getenv("GEMINI_API_KEY") or not genai:
        return {
            "bullet_points": [
                "Traffic is moving 30% slower than usual near Silk Board.",
                "Recent heavy rain has caused minor waterlogging along the ORR stretch.",
                "Despite a lower road quality score, this remains the safest alternative currently."
            ]
        }
    
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f"You are a Bengaluru traffic advisor. Route: {route_summary}, Score: {score}/100. Give EXACTLY 3 crisp bullet points explaining why. Be hyper-local. Max 20 words per bullet."
    
    try:
        response = model.generate_content(prompt)
        text = response.text.replace("*", "").split("\n")
        pts = [p.strip() for p in text if p.strip()][:3]
        return {"bullet_points": pts if pts else ["Unable to generate insight at this time."]}
    except Exception as e:
        return {"bullet_points": [f"Error connecting to AI: {str(e)}"]}

def generate_smart_insight(route_details, is_demo=True):
    if is_demo or not os.getenv("GEMINI_API_KEY") or not genai:
         return {
            "insight_text": "Silk Board is 40% slower today. Take the alternate via Bannerghatta to save 18 mins."
         }
    return {"insight_text": "AI insight generated."}

def chat_assistant(message, context, is_demo=True):
    if is_demo or not os.getenv("GEMINI_API_KEY") or not genai:
        return {"reply": "As an AI mock, I can confirm Silk Board is congested as usual. Any other queries?"}
    return {"reply": "Live AI reply to: " + message}

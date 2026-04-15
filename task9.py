import google.generativeai as genai
import json

# Configure API key
genai.configure(api_key="YOUR_API_KEY")

def get_response():
    model = genai.GenerativeModel("gemini-pro")
    
    prompt = """
    Return ONLY a valid JSON object.
    Query: List 3 benefits of Python for data science.
    
    Format:
    {
        "benefits": ["...", "...", "..."]
    }
    """
    
    response = model.generate_content(prompt)
    text = response.text.strip()
    
    # Try parsing JSON
    try:
        result = json.loads(text)
        return result
    
    except json.JSONDecodeError:
        print("Invalid JSON received. Attempting to fix...")
        
        # Simple fallback: extract JSON part
        start = text.find("{")
        end = text.rfind("}") + 1
        
        if start != -1 and end != -1:
            try:
                result = json.loads(text[start:end])
                return result
            except:
                pass
        
        # Final fallback
        return {"error": "Invalid JSON response", "raw_output": text}


# Run function
output = get_response()
print(output)
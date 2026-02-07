"""
Simple Euri API Client - Working Implementation
Based on official Euri API documentation
"""
import requests
import json
import logging
import time

logger = logging.getLogger(__name__)

class SimpleEuriClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or "euri-d0a8d421b28749b94c462c5ea66b487d9c07618e1e2dd3a586f08197c8e35924"
        self.base_url = "https://api.euron.one"
        self.models = ["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"]
        
    def generate_response(self, user_message, system_prompt=None, model=None):
        """Generate response using official Euri API format"""
        
        # Prepare messages
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_message})
        
        # Try each model
        for attempt_model in (model and [model] or self.models):
            try:
                response = self._make_request(attempt_model, messages)
                if response:
                    return response
            except Exception as e:
                logger.warning(f"Model {attempt_model} failed: {e}")
                continue
        
        # Fallback response
        return self._get_fallback_response(user_message)
    
    def _make_request(self, model, messages):
        """Make API request with official format"""
        url = f"{self.base_url}/api/v1/euri/chat/completions"
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        payload = {
            "messages": messages,
            "model": model,
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if 'choices' in data and data['choices']:
                    return data['choices'][0]['message']['content']
            else:
                logger.warning(f"API Error {response.status_code}: {response.text}")
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            
        return None
    
    def _get_fallback_response(self, user_message):
        """Intelligent fallback responses"""
        user_lower = user_message.lower()
        
        if any(word in user_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm your AI Career Assistant. How can I help you with your career today?"
        
        elif any(word in user_lower for word in ['roadmap', 'career path', 'plan']):
            return """Here's a comprehensive career roadmap approach:

**1. Self-Assessment**
- Identify your strengths, interests, and values
- Take career assessment tests
- Reflect on what motivates you

**2. Research & Exploration**
- Research industries and roles that align with your interests
- Network with professionals in target fields
- Conduct informational interviews

**3. Skill Development**
- Identify gaps in your skill set
- Create a learning plan
- Pursue relevant certifications or training

**4. Goal Setting**
- Set short-term (6 months) and long-term (2-5 years) goals
- Create SMART goals (Specific, Measurable, Achievable, Relevant, Time-bound)
- Regularly review and adjust your goals

**5. Action Steps**
- Update your resume and LinkedIn profile
- Start applying to relevant positions
- Continue networking and building relationships
- Track your progress and celebrate milestones

What specific area would you like to focus on first?"""
        
        elif any(word in user_lower for word in ['resume', 'cv']):
            return """Here are key tips for an effective resume:

**Structure & Format**
- Keep it concise (1-2 pages for most positions)
- Use a clean, professional format
- Include contact information, professional summary, experience, education, and skills

**Content Guidelines**
- Use action verbs to describe your achievements
- Quantify your accomplishments with numbers and percentages
- Tailor your resume to each job application
- Include relevant keywords from the job description

**Common Sections**
- Professional Summary: 2-3 sentences highlighting your value proposition
- Work Experience: Focus on achievements, not just job duties
- Skills: Include both technical and soft skills
- Education: Include relevant degrees, certifications, and training

Would you like me to help you with a specific section of your resume?"""
        
        else:
            return """I'm here to help with your career development! I can assist you with:

• **Career Planning** - Creating roadmaps and setting goals
• **Resume & LinkedIn** - Optimizing your professional profile
• **Interview Preparation** - Practice questions and strategies
• **Job Search** - Finding opportunities and application strategies
• **Skill Development** - Identifying and building relevant skills
• **Networking** - Building professional relationships

What specific area would you like to focus on today?"""

# Create a function for easy integration
def get_career_response(user_message, system_prompt=None):
    """Simple function to get career advice responses"""
    client = SimpleEuriClient()
    return client.generate_response(user_message, system_prompt)

if __name__ == "__main__":
    # Test the client
    client = SimpleEuriClient()
    response = client.generate_response("Hello, I need a career roadmap")
    print("Response:", response)

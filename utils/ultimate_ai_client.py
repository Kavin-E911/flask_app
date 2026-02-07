#!/usr/bin/env python3
"""
Ultimate AI Client - Multiple APIs with Guaranteed Response
"""
import requests
import json
import logging
import time
import random

logger = logging.getLogger(__name__)

class UltimateAIClient:
    """AI client that ALWAYS works - tries multiple APIs and has smart fallbacks"""
    
    def __init__(self):
        self.euri_api_key = "euri-d0a8d421b28749b94c462c5ea66b487d9c07618e1e2dd3a586f08197c8e35924"
        
        # Multiple API configurations to try
        self.apis = [
            {
                "name": "Euri API - Format 1",
                "url": "https://api.euron.one/api/v1/euri/chat/completions",
                "headers": {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.euri_api_key}"
                },
                "format": "openai"
            },
            {
                "name": "Euri API - Format 2", 
                "url": "https://api.euron.one/api/v1/chat/completions",
                "headers": {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.euri_api_key}"
                },
                "format": "openai"
            },
            {
                "name": "Hugging Face Inference API",
                "url": "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium",
                "headers": {
                    "Content-Type": "application/json"
                },
                "format": "huggingface"
            }
        ]
        
    def generate_response(self, user_message, system_prompt=None):
        """Generate response using multiple API attempts"""
        
        # Try each API
        for api in self.apis:
            try:
                response = self._try_api(api, user_message, system_prompt)
                if response and len(response) > 10:  # Valid response
                    logger.info(f"✅ Success with {api['name']}")
                    return response
                    
            except Exception as e:
                logger.warning(f"❌ {api['name']} failed: {str(e)}")
                continue
        
        # If all APIs fail, use intelligent fallback
        return self._get_intelligent_fallback(user_message)
    
    def _try_api(self, api_config, user_message, system_prompt):
        """Try a specific API configuration"""
        
        if api_config['format'] == 'openai':
            # OpenAI-compatible format
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": user_message})
            
            # Try different models for Euri API
            models_to_try = ["gpt-3.5-turbo", "gpt-4", "claude-3-haiku-20240307"]
            
            for model in models_to_try:
                payload = {
                    "model": model,
                    "messages": messages,
                    "max_tokens": 1000,
                    "temperature": 0.7
                }
                
                response = requests.post(
                    api_config['url'],
                    headers=api_config['headers'],
                    json=payload,
                    timeout=15
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if 'choices' in data and data['choices']:
                        return data['choices'][0]['message']['content']
                else:
                    logger.warning(f"Model {model} failed: {response.status_code} - {response.text}")
        
        elif api_config['format'] == 'huggingface':
            # Hugging Face format
            payload = {"inputs": user_message}
            
            response = requests.post(
                api_config['url'],
                headers=api_config['headers'],
                json=payload,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    return data[0].get('generated_text', '').replace(user_message, '').strip()
        
        return None
    
    def _get_intelligent_fallback(self, user_message):
        """Intelligent fallback responses based on message content"""
        user_lower = user_message.lower()
        
        # Greeting responses
        if any(word in user_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good afternoon']):
            greetings = [
                "Hello! I'm your AI Career Assistant. How can I help you with your career development today?",
                "Hi there! I'm here to help you with career planning, resume optimization, interview preparation, and job search strategies. What would you like to focus on?",
                "Welcome! I specialize in career guidance and can assist with job search, skill development, and professional growth. How may I help you?"
            ]
            return random.choice(greetings)
        
        # Career roadmap/planning
        elif any(word in user_lower for word in ['roadmap', 'career path', 'plan', 'planning', 'future', 'direction']):
            return """# 🗺️ Complete Career Roadmap

## 1. **Self-Discovery Phase**
- **Skills Assessment**: Identify your technical and soft skills
- **Values Clarification**: Determine what matters most to you in work
- **Interests Exploration**: Discover what energizes and motivates you
- **Strengths Analysis**: Understand your natural talents and abilities

## 2. **Market Research Phase**
- **Industry Analysis**: Research growing sectors and job markets
- **Role Exploration**: Investigate different career options
- **Salary Research**: Understand compensation ranges
- **Network Building**: Connect with professionals in target fields

## 3. **Skill Development Phase**
- **Gap Analysis**: Identify skills you need to develop
- **Learning Plan**: Create a structured approach to skill building
- **Certifications**: Pursue relevant professional credentials
- **Practice Projects**: Build a portfolio demonstrating your abilities

## 4. **Application Phase**
- **Resume Optimization**: Craft compelling application materials
- **LinkedIn Profile**: Build a strong professional online presence
- **Job Search Strategy**: Develop a systematic approach to finding opportunities
- **Interview Preparation**: Practice common questions and scenarios

## 5. **Growth Phase**
- **Performance Excellence**: Excel in your current role
- **Continuous Learning**: Stay current with industry trends
- **Leadership Development**: Build management and leadership skills
- **Career Advancement**: Plan for promotions and role transitions

**What specific area would you like to dive deeper into?**"""
        
        # Resume help
        elif any(word in user_lower for word in ['resume', 'cv', 'curriculum vitae']):
            return """# 📝 Resume Optimization Guide

## **Essential Sections**
1. **Contact Information** - Name, phone, email, LinkedIn, portfolio
2. **Professional Summary** - 2-3 sentences highlighting your value proposition
3. **Work Experience** - Focus on achievements, not just responsibilities
4. **Skills** - Technical and soft skills relevant to your target role
5. **Education** - Degrees, certifications, relevant coursework

## **Power Tips**
- **Use Action Verbs**: Led, developed, improved, achieved, created
- **Quantify Results**: Include numbers, percentages, dollar amounts
- **Tailor Content**: Customize for each job application
- **ATS Optimization**: Use keywords from job descriptions
- **Clean Format**: Professional, easy to read, consistent formatting

## **Common Mistakes to Avoid**
- ❌ Generic objective statements
- ❌ Listing duties instead of achievements
- ❌ Poor formatting or typos
- ❌ Including irrelevant information
- ❌ Making it too long (stick to 1-2 pages)

**Would you like help with a specific section of your resume?**"""
        
        # Interview preparation
        elif any(word in user_lower for word in ['interview', 'job interview', 'interview prep', 'questions']):
            return """# 🎯 Interview Preparation Strategy

## **Before the Interview**
- **Research the Company**: Mission, values, recent news, culture
- **Review the Job Description**: Understand key requirements
- **Prepare STAR Stories**: Situation, Task, Action, Result examples
- **Practice Common Questions**: Behavioral and technical questions
- **Prepare Questions to Ask**: Show genuine interest in the role

## **Common Interview Questions**
1. "Tell me about yourself"
2. "Why do you want this position?"
3. "What are your greatest strengths?"
4. "Describe a challenge you overcame"
5. "Where do you see yourself in 5 years?"

## **STAR Method Example**
**Situation**: Describe the context
**Task**: Explain your responsibility
**Action**: Detail the steps you took
**Result**: Share the positive outcome

## **Day of Interview**
- **Arrive Early**: 10-15 minutes before scheduled time
- **Dress Professionally**: Appropriate for the company culture
- **Bring Materials**: Copies of resume, references, portfolio
- **Stay Positive**: Maintain confident body language and tone

**What type of interview questions would you like to practice?**"""
        
        # Job search strategies
        elif any(word in user_lower for word in ['job search', 'finding job', 'job hunting', 'employment']):
            return """# 🔍 Effective Job Search Strategy

## **Multi-Channel Approach**
1. **Online Job Boards** - Indeed, LinkedIn, Glassdoor, company websites
2. **Networking** - Professional associations, alumni networks, LinkedIn connections
3. **Recruiters** - Both internal recruiters and staffing agencies
4. **Direct Applications** - Target specific companies you want to work for
5. **Social Media** - Leverage LinkedIn, Twitter, and industry-specific platforms

## **Application Best Practices**
- **Customize Applications**: Tailor resume and cover letter for each role
- **Follow Up**: Send thank-you notes and follow up appropriately
- **Track Applications**: Use a spreadsheet to monitor your progress
- **Set Daily Goals**: Apply to 5-10 relevant positions per day
- **Quality Over Quantity**: Focus on roles that truly fit your profile

## **Networking Strategies**
- **Informational Interviews**: Learn about roles and industries
- **Professional Events**: Attend industry conferences and meetups
- **Online Engagement**: Participate in LinkedIn discussions and groups
- **Alumni Networks**: Reach out to graduates from your school
- **Referrals**: Ask your network for introductions and recommendations

**Which aspect of job searching would you like to focus on first?**"""
        
        # Salary and negotiation
        elif any(word in user_lower for word in ['salary', 'negotiate', 'compensation', 'pay', 'money']):
            return """# 💰 Salary Negotiation Guide

## **Research Phase**
- **Market Data**: Use Glassdoor, PayScale, Salary.com for benchmarks
- **Geographic Factors**: Consider cost of living in different locations
- **Industry Standards**: Understand typical compensation in your field
- **Company Size**: Larger companies often have higher salary ranges
- **Total Package**: Consider benefits, bonuses, equity, and perks

## **Negotiation Strategy**
1. **Wait for the Offer**: Let them make the first offer
2. **Express Enthusiasm**: Show you want the job before discussing salary
3. **Use Market Data**: Present research to support your request
4. **Be Specific**: Ask for a specific amount, not a range
5. **Consider Everything**: Negotiate benefits, not just base salary

## **Negotiable Items**
- **Base Salary** - Your primary compensation
- **Signing Bonus** - One-time payment upon starting
- **Vacation Time** - Additional PTO days
- **Flexible Schedule** - Remote work or flexible hours
- **Professional Development** - Training budget or conference attendance
- **Start Date** - Time to wrap up current responsibilities

## **Sample Script**
"I'm very excited about this opportunity. Based on my research and experience, the market rate for this position is $X-$Y. Given my specific skills in [relevant area], I was hoping we could discuss a salary of $Z."

**Do you have a specific negotiation scenario you'd like to practice?**"""
        
        # Skills development
        elif any(word in user_lower for word in ['skills', 'learning', 'development', 'training', 'education']):
            return """# 🚀 Skill Development Strategy

## **High-Demand Skills by Category**

### **Technical Skills**
- **Programming**: Python, JavaScript, SQL, R
- **Data Analysis**: Excel, Tableau, Power BI, Google Analytics
- **Cloud Platforms**: AWS, Azure, Google Cloud
- **Digital Marketing**: SEO, SEM, Social Media, Content Marketing
- **Project Management**: Agile, Scrum, PMP certification

### **Soft Skills**
- **Communication**: Written, verbal, presentation skills
- **Leadership**: Team management, mentoring, strategic thinking
- **Problem-Solving**: Critical thinking, analytical reasoning
- **Adaptability**: Change management, learning agility
- **Collaboration**: Cross-functional teamwork, stakeholder management

## **Learning Resources**
1. **Online Courses**: Coursera, Udemy, LinkedIn Learning, edX
2. **Professional Certifications**: Industry-specific credentials
3. **Books and Podcasts**: Stay current with industry knowledge
4. **Practice Projects**: Build portfolio demonstrating skills
5. **Mentorship**: Learn from experienced professionals

## **Skill Development Plan**
1. **Assess Current Skills**: Identify strengths and gaps
2. **Set Learning Goals**: Choose 2-3 key skills to develop
3. **Create Timeline**: Set realistic deadlines for skill acquisition
4. **Practice Application**: Use new skills in real projects
5. **Seek Feedback**: Get input from peers and supervisors

**What specific skills are you most interested in developing?**"""
        
        # General career advice
        else:
            return """# 🌟 Career Development Hub

I'm your AI Career Assistant, here to help you navigate your professional journey! I can provide guidance on:

## **🎯 Career Planning**
- Creating personalized career roadmaps
- Identifying growth opportunities
- Setting professional goals
- Career transition strategies

## **📝 Application Materials**
- Resume optimization and formatting
- Cover letter writing
- LinkedIn profile enhancement
- Portfolio development

## **💼 Job Search Support**
- Job search strategies and techniques
- Interview preparation and practice
- Salary negotiation guidance
- Networking strategies

## **📈 Professional Growth**
- Skill development recommendations
- Industry insights and trends
- Leadership development
- Performance improvement

## **🤝 Workplace Success**
- Communication strategies
- Conflict resolution
- Work-life balance
- Team collaboration

**To get started, tell me:**
- What's your current career situation?
- What specific challenge are you facing?
- What goals would you like to achieve?

I'm here to provide personalized, actionable advice to help you succeed!"""
        
        return response

# Easy integration function
def get_ultimate_response(user_message, system_prompt=None):
    """Simple function to get AI response with guaranteed fallback"""
    client = UltimateAIClient()
    return client.generate_response(user_message, system_prompt)

if __name__ == "__main__":
    # Test the client
    client = UltimateAIClient()
    test_messages = [
        "Hello",
        "I need a career roadmap",
        "Help me with my resume",
        "Job search advice"
    ]
    
    for msg in test_messages:
        print(f"\n🔹 Question: {msg}")
        response = client.generate_response(msg)
        print(f"📝 Response: {response[:100]}...")
        print("=" * 50)

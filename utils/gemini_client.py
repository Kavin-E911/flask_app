"""
Gemini API Client for Job Search Assistant
"""

import google.generativeai as genai
import logging
import time
from typing import Dict, List, Optional, Any
import os
from datetime import datetime

logger = logging.getLogger(__name__)

class GeminiAPIClient:
    """
    Gemini API client for AI-powered career assistance
    """
    
    def __init__(self, api_key: str = None, model: str = "gemini-1.5-flash"):
        """Initialize Gemini API client"""
        self.api_key = api_key or os.getenv('GEMINI_API_KEY', 'your-gemini-api-key-here')
        self.model_name = model
        self.max_retries = 3
        self.timeout = 30
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Initialize the model
        try:
            self.model = genai.GenerativeModel(self.model_name)
            logger.info(f"✅ Gemini API Client initialized with model: {self.model_name}")
        except Exception as e:
            logger.error(f"❌ Failed to initialize Gemini model: {str(e)}")
            self.model = None
            
        # Chat history for context
        self.chat_history = []
        
    def chat(self, message: str, context: str = None) -> str:
        """Simple chat interface"""
        try:
            # Add context if provided
            if context:
                full_message = f"Context: {context}\n\nUser: {message}"
            else:
                full_message = message
                
            response = self._make_request(full_message)
            
            # Add to chat history
            self.chat_history.append({
                'user': message,
                'assistant': response,
                'timestamp': datetime.now().isoformat()
            })
            
            return response
            
        except Exception as e:
            logger.error(f"❌ Chat error: {str(e)}")
            return self._get_fallback_response(message)
    
    def intelligent_career_chat(self, query: str, chat_history: List[Dict] = None) -> Dict:
        """Intelligent career chat with context awareness"""
        try:
            # Build context-aware prompt
            system_prompt = """You are a professional career advisor and job search expert. 
            Provide helpful, accurate, and actionable advice for career development, job searching, 
            interview preparation, salary negotiation, and professional growth. 
            Be specific, practical, and supportive in your responses."""
            
            # Add chat history context
            context = ""
            if chat_history:
                context = "Previous conversation:\n"
                for msg in chat_history[-3:]:  # Last 3 messages for context
                    context += f"User: {msg.get('user', '')}\n"
                    context += f"Assistant: {msg.get('assistant', '')}\n"
                context += "\n"
            
            full_prompt = f"{system_prompt}\n\n{context}Current question: {query}"
            
            response = self._make_request(full_prompt)
            
            return {
                'content': response,
                'model_used': self.model_name,
                'timestamp': datetime.now().isoformat(),
                'topic': self._classify_topic(query),
                'suggestions': self._generate_suggestions(query)
            }
            
        except Exception as e:
            logger.error(f"❌ Intelligent chat error: {str(e)}")
            return {
                'content': self._get_fallback_response(query),
                'model_used': 'fallback',
                'timestamp': datetime.now().isoformat(),
                'topic': 'general',
                'suggestions': []
            }
    
    def smart_resume_analysis(self, resume_text: str, resume_type: str = 'general') -> Dict:
        """Comprehensive resume analysis using Gemini"""
        try:
            analysis_prompt = f"""
            As a professional resume expert, analyze this {resume_type} resume and provide comprehensive feedback.
            
            Resume content:
            {resume_text}
            
            Please provide:
            1. Overall assessment and key strengths
            2. Areas for improvement
            3. ATS optimization suggestions
            4. Industry-specific recommendations
            5. Action items for enhancement
            
            Format your response clearly with sections and bullet points.
            """
            
            response = self._make_request(analysis_prompt)
            
            return {
                'analysis': response,
                'model_used': self.model_name,
                'analysis_type': 'comprehensive',
                'timestamp': datetime.now().isoformat(),
                'resume_type': resume_type
            }
            
        except Exception as e:
            logger.error(f"❌ Resume analysis error: {str(e)}")
            return {
                'analysis': self._get_fallback_resume_analysis(),
                'model_used': 'fallback',
                'analysis_type': 'basic',
                'timestamp': datetime.now().isoformat(),
                'resume_type': resume_type
            }
    
    def generate_interview_questions(self, job_title: str, category: str = 'general', count: int = 5) -> Dict:
        """Generate interview questions using Gemini"""
        try:
            prompt = f"""
            Generate {count} {category} interview questions for a {job_title} position.
            
            For each question, provide:
            1. The question
            2. Why this question is asked
            3. Key points to address in the answer
            4. Sample answer structure
            
            Categories: {category}
            Make the questions realistic and relevant to the role.
            """
            
            response = self._make_request(prompt)
            
            return {
                'questions': response,
                'model_used': self.model_name,
                'job_title': job_title,
                'category': category,
                'count': count,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Interview questions error: {str(e)}")
            return {
                'questions': self._get_fallback_interview_questions(job_title, category, count),
                'model_used': 'fallback',
                'job_title': job_title,
                'category': category,
                'count': count,
                'timestamp': datetime.now().isoformat()
            }
    
    def _make_request(self, prompt: str) -> str:
        """Make request to Gemini API with retry logic"""
        if not self.model:
            raise Exception("Gemini model not initialized")
            
        for attempt in range(self.max_retries):
            try:
                logger.info(f"🔄 Gemini API Request - Attempt: {attempt + 1}")
                
                response = self.model.generate_content(prompt)
                
                if response.text:
                    logger.info(f"✅ Gemini API Success - {len(response.text)} chars")
                    return response.text
                else:
                    logger.warning("⚠️ Empty response from Gemini")
                    
            except Exception as e:
                logger.error(f"❌ Gemini API Error (attempt {attempt + 1}): {str(e)}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                    continue
                else:
                    raise e
        
        raise Exception("All Gemini API attempts failed")
    
    def _classify_topic(self, query: str) -> str:
        """Classify the topic of the query"""
        query_lower = query.lower()
        
        if any(keyword in query_lower for keyword in ['salary', 'pay', 'compensation', 'negotiate']):
            return 'salary_negotiation'
        elif any(keyword in query_lower for keyword in ['interview', 'questions', 'preparation']):
            return 'interview_prep'
        elif any(keyword in query_lower for keyword in ['resume', 'cv', 'application']):
            return 'resume_help'
        elif any(keyword in query_lower for keyword in ['job', 'search', 'career', 'opportunity']):
            return 'job_search'
        elif any(keyword in query_lower for keyword in ['skills', 'learning', 'development']):
            return 'skill_development'
        else:
            return 'general'
    
    def _generate_suggestions(self, query: str) -> List[str]:
        """Generate follow-up suggestions based on query"""
        topic = self._classify_topic(query)
        
        suggestions = {
            'salary_negotiation': [
                "How to research market rates for my role?",
                "What benefits should I negotiate besides salary?",
                "When is the best time to negotiate salary?"
            ],
            'interview_prep': [
                "What are common behavioral interview questions?",
                "How to prepare for technical interviews?",
                "What questions should I ask the interviewer?"
            ],
            'resume_help': [
                "How to make my resume ATS-friendly?",
                "What sections should I include in my resume?",
                "How to quantify my achievements?"
            ],
            'job_search': [
                "What are the best job search strategies?",
                "How to network effectively?",
                "Where should I look for job opportunities?"
            ],
            'skill_development': [
                "What skills are in demand in my industry?",
                "How to showcase new skills on my resume?",
                "What online courses should I take?"
            ]
        }
        
        return suggestions.get(topic, [
            "Tell me about career planning strategies",
            "How to improve my professional brand?",
            "What are current job market trends?"
        ])
    
    def _get_fallback_response(self, query: str) -> str:
        """Get fallback response when API fails"""
        return f"""I understand you're asking about: "{query}"

While I'm currently experiencing some technical difficulties with my AI processing, I can still help you with career guidance. Here are some general tips:

**For Career Development:**
- Focus on continuous learning and skill development
- Build a strong professional network
- Keep your resume updated with recent achievements
- Practice your interview skills regularly

**For Job Search:**
- Use multiple job search channels (LinkedIn, company websites, networking)
- Tailor your applications to each position
- Follow up on applications appropriately
- Prepare thoroughly for interviews

Would you like me to provide more specific advice on any of these areas? I'm here to help with your career journey!

*Note: This is a general response. For more detailed, personalized advice, please try asking your question again.*"""

    def _get_fallback_resume_analysis(self) -> str:
        """Get fallback resume analysis"""
        return """**Resume Analysis (General Guidelines)**

**Strengths to Look For:**
- Clear contact information and professional summary
- Quantified achievements with specific numbers
- Relevant skills prominently displayed
- Consistent formatting and professional appearance

**Common Areas for Improvement:**
- Add more specific metrics and results
- Include relevant keywords for ATS systems
- Ensure consistent formatting throughout
- Tailor content to target job requirements

**ATS Optimization Tips:**
- Use standard section headings (Experience, Education, Skills)
- Include relevant keywords from job descriptions
- Use simple formatting without complex graphics
- Save as both PDF and Word formats

**Action Items:**
1. Review and update your professional summary
2. Add quantifiable achievements to each role
3. Include relevant technical and soft skills
4. Proofread for grammar and spelling errors
5. Get feedback from industry professionals

*For a more detailed analysis, please try uploading your resume again.*"""

    def _get_fallback_interview_questions(self, job_title: str, category: str, count: int) -> str:
        """Get fallback interview questions"""
        return f"""**{category.title()} Interview Questions for {job_title}**

**Question 1: Tell me about yourself**
- Why asked: Assess communication skills and relevance
- Key points: Professional background, relevant experience, career goals
- Structure: Present-Past-Future format

**Question 2: Why are you interested in this position?**
- Why asked: Gauge genuine interest and research effort
- Key points: Company alignment, role fit, growth opportunities
- Structure: Company + Role + Personal growth

**Question 3: What are your strengths?**
- Why asked: Understand your value proposition
- Key points: Relevant skills, examples, measurable impact
- Structure: Strength + Example + Result

**Question 4: Describe a challenging situation you faced**
- Why asked: Problem-solving and resilience assessment
- Key points: Situation, actions taken, results achieved
- Structure: STAR method (Situation, Task, Action, Result)

**Question 5: Where do you see yourself in 5 years?**
- Why asked: Long-term commitment and ambition
- Key points: Career progression, skill development, value to company
- Structure: Growth goals + Company alignment + Mutual benefit

*For more personalized questions, please try generating them again.*"""

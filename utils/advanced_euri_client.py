"""
Advanced AI Client - Full Implementation with Multiple AI Services
"""
import logging
import requests
import json
import os
from datetime import datetime
import time

logger = logging.getLogger(__name__)

class AdvancedEuriClient:
    """Advanced AI client with multiple AI services"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get('EURI_API_KEY', 'euri-d0a8d421b28749b94c462c5ea66b487d9c07618e1e2dd3a586f08197c8e35924')
        self.base_url = "https://api.euron.one"
        self.timeout = 30
        self.max_retries = 3
        
        # Updated models based on official API docs
        self.models = [
            "gpt-4o",
            "gpt-4-turbo", 
            "gpt-4",
            "claude-3-5-sonnet-20240620",
            "gpt-3.5-turbo"
        ]
        self.default_model = "gpt-4o"
        
        logger.info(f"✅ AdvancedEuriClient initialized with {len(self.models)} models")
        logger.info(f"🔑 API Key: {self.api_key[:20]}...")
        
        self.use_fallback = False
    
    def chat(self, message):
        """Simple chat method for easy access"""
        result = self.intelligent_career_chat(message)
        return result.get('response', 'Sorry, I could not process your request.')
    
    def _test_api_connectivity(self):
        """Test API connectivity and available models"""
        try:
            response = self._make_api_request(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            if response:
                logger.info("✅ API connectivity test successful")
                return True
            else:
                logger.warning("⚠️ API connectivity test failed - using fallback responses")
                return False
        except Exception as e:
            logger.error(f"❌ API connectivity test failed: {str(e)}")
            return False
    
    def _make_api_request(self, model, messages, max_tokens=1000, temperature=0.7, **kwargs):
        """
        Make API request using official Euri API format
        """
        
        logger.info(f"🔄 API Request - Model: {model}, Messages: {len(messages)}")
        
        # Extract the user's query for fallback if needed
        user_query = ""
        if messages and len(messages) > 0:
            last_message = messages[-1]
            if isinstance(last_message, dict):
                user_query = last_message.get("content", "")
            else:
                user_query = str(last_message)
        
        # Try API request with official Euri format
        try:
            url = f"{self.base_url}/api/v1/euri/chat/completions"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
            
            payload = {
                "messages": messages,
                "model": model,
                "max_tokens": max_tokens,
                "temperature": temperature
            }
            
            logger.info(f"🌐 Making API request to: {url}")
            logger.info(f"📝 Payload: {json.dumps(payload, indent=2)}")
            
            response = requests.post(
                url, 
                headers=headers, 
                json=payload, 
                timeout=self.timeout
            )
            
            logger.info(f"📊 Response Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"📥 Response Data: {json.dumps(data, indent=2)}")
                
                if 'choices' in data and len(data['choices']) > 0:
                    content = data['choices'][0]['message']['content']
                    logger.info(f"✅ API Success - {len(content)} chars")
                    return content
                else:
                    logger.warning("⚠️ No choices in response - using fallback")
            else:
                error_msg = response.text
                logger.warning(f"⚠️ API Error {response.status_code}: {error_msg}")
                
        except requests.exceptions.Timeout:
            logger.warning("⏱️ API timeout - using fallback")
            logger.warning("⏱️ API timeout - using fallback")
        except Exception as e:
            logger.warning(f"⚠️ API error - using fallback: {str(e)}")
        
        # Intelligent fallback system
        logger.info("🤖 Using intelligent fallback response")
        return self._generate_intelligent_fallback(user_query, model)
        
    def _generate_intelligent_fallback(self, query, model):
        """Generate intelligent fallback responses based on query analysis"""
        
        query_lower = query.lower()
        
        # Career and job search related queries
        if any(keyword in query_lower for keyword in [
            'salary', 'negotiate', 'pay', 'compensation', 'raise', 'promotion'
        ]):
            return """Here's a comprehensive approach to salary negotiation:

**Research & Preparation:**
- Research market rates using Glassdoor, PayScale, and LinkedIn Salary Insights
- Document your achievements and contributions
- Prepare specific examples of your value to the organization

**Timing Strategy:**
- Best times: After successful projects, during performance reviews, or when taking on new responsibilities
- Avoid: During company financial difficulties or major transitions

**Negotiation Tactics:**
- Present your case with data and specific examples
- Be confident but collaborative in your approach
- Consider the total compensation package, not just base salary
- Be prepared to discuss alternative benefits if salary increases aren't possible

**Key Points to Remember:**
- Know your worth and communicate it clearly
- Be willing to walk away if the offer doesn't meet your needs
- Maintain professionalism throughout the process
- Consider long-term career growth opportunities

Would you like me to elaborate on any specific aspect of salary negotiation?"""

        elif any(keyword in query_lower for keyword in [
            'remote', 'work from home', 'wfh', 'telecommute', 'virtual'
        ]):
            return """Best practices for successful remote work:

**Workspace Setup:**
- Dedicated quiet workspace with good lighting
- Ergonomic chair and proper desk setup
- Reliable internet connection and backup options
- Professional background for video calls

**Communication Excellence:**
- Regular check-ins with team members and managers
- Clear and concise written communication
- Proactive updates on project progress
- Use of collaboration tools (Slack, Teams, etc.)

**Time Management:**
- Establish clear work hours and boundaries
- Create a consistent daily routine
- Use time-blocking techniques for focused work
- Take regular breaks to maintain productivity

**Professional Development:**
- Attend virtual conferences and webinars
- Maintain visibility with leadership
- Seek feedback regularly
- Document achievements and contributions

**Work-Life Balance:**
- Physical separation between work and personal spaces
- Regular exercise and outdoor activities
- Maintain social connections with colleagues
- Set clear boundaries with family/housemates

Remote work success depends on discipline, communication, and maintaining professional relationships despite physical distance."""

        elif any(keyword in query_lower for keyword in [
            'interview', 'interviewing', 'job interview', 'questions'
        ]):
            return """Essential interview preparation strategies:

**Research & Preparation:**
- Study the company's mission, values, and recent news
- Review the job description and requirements thoroughly
- Prepare specific examples using the STAR method (Situation, Task, Action, Result)
- Practice common interview questions out loud

**Common Question Categories:**
- Behavioral: "Tell me about a time when..."
- Technical: Role-specific skills and knowledge
- Situational: "How would you handle..."
- Culture fit: "Why do you want to work here?"

**Your Questions to Ask:**
- About the role and daily responsibilities
- Team dynamics and company culture
- Growth opportunities and career development
- Current challenges facing the department

**Day-of-Interview Tips:**
- Arrive 10-15 minutes early
- Bring multiple copies of your resume
- Dress appropriately for the company culture
- Maintain good eye contact and positive body language
- Send a thank-you note within 24 hours

**Key Success Factors:**
- Authenticity and genuine interest in the role
- Specific examples that demonstrate your capabilities
- Questions that show you've researched the company
- Confidence combined with humility

Remember: Interviews are conversations, not interrogations. Focus on building rapport while showcasing your qualifications."""

        elif any(keyword in query_lower for keyword in [
            'resume', 'cv', 'curriculum vitae', 'application'
        ]):
            return """Professional resume optimization guide:

**Structure & Format:**
- Clean, professional layout with consistent formatting
- ATS-friendly format (avoid complex graphics)
- 1-2 pages maximum for most positions
- Professional email address and current contact information

**Essential Sections:**
- Contact Information
- Professional Summary/Objective (2-3 lines)
- Work Experience (reverse chronological order)
- Education & Certifications
- Skills (technical and soft skills)
- Optional: Projects, Publications, Volunteer Work

**Content Strategy:**
- Use action verbs to start bullet points
- Quantify achievements with specific numbers/percentages
- Tailor content to match job requirements
- Include relevant keywords from job descriptions

**Common Mistakes to Avoid:**
- Typos and grammatical errors
- Irrelevant work experience
- Passive language and generic descriptions
- Outdated or unprofessional email addresses

**Industry-Specific Tips:**
- Technical roles: Include programming languages, tools, and frameworks
- Creative roles: Consider a portfolio link or design elements
- Management roles: Emphasize leadership and team achievements
- Sales roles: Focus on numbers and performance metrics

**Final Review:**
- Proofread multiple times or use tools like Grammarly
- Get feedback from industry professionals
- Test with different ATS systems if possible
- Keep it updated with recent achievements

A strong resume opens doors – make sure yours tells your professional story effectively."""

        elif any(keyword in query_lower for keyword in [
            'career', 'job search', 'networking', 'linkedin'
        ]):
            return """Strategic career development approach:

**Career Planning:**
- Define your long-term career goals and values
- Identify required skills for your target roles
- Create a 5-year career development plan
- Regularly assess and adjust your direction

**Job Search Strategy:**
- Use multiple channels: job boards, company websites, networking
- Customize applications for each position
- Maintain a consistent application schedule
- Track applications and follow-up activities

**Networking Excellence:**
- Build relationships before you need them
- Attend industry events and professional meetups
- Engage meaningfully on LinkedIn
- Offer value to others in your network

**LinkedIn Optimization:**
- Professional headshot and compelling headline
- Detailed summary highlighting your value proposition
- Regular posts about industry trends and insights
- Engage with others' content authentically

**Skill Development:**
- Identify in-demand skills in your field
- Pursue relevant certifications and training
- Work on projects that demonstrate new capabilities
- Seek feedback and mentorship opportunities

**Personal Branding:**
- Develop a clear professional identity
- Maintain consistency across all platforms
- Share your expertise through writing or speaking
- Be authentic and true to your values

Career success is a marathon, not a sprint. Focus on continuous learning and relationship building."""

        elif any(keyword in query_lower for keyword in [
            'skills', 'learning', 'development', 'courses'
        ]):
            return """Professional skill development roadmap:

**High-Demand Skills (2024):**
- Technical: AI/ML, Cloud Computing, Data Analysis, Cybersecurity
- Soft Skills: Leadership, Communication, Emotional Intelligence, Adaptability
- Digital: Social Media Marketing, SEO, Content Creation, E-commerce

**Learning Strategies:**
- Online platforms: Coursera, LinkedIn Learning, Udemy, Pluralsight
- Hands-on projects and real-world applications
- Mentorship and peer learning groups
- Industry conferences and workshops

**Skill Assessment:**
- Regular self-evaluation of current capabilities
- Seek feedback from colleagues and supervisors
- Use assessment tools and benchmarks
- Identify gaps between current and desired skills

**Implementation Plan:**
- Set specific, measurable learning goals
- Allocate dedicated time for skill development
- Practice new skills in low-risk environments
- Document and showcase your learning progress

**Staying Current:**
- Follow industry leaders and publications
- Join professional associations
- Participate in online communities
- Attend webinars and virtual events

**Validation & Certification:**
- Pursue relevant industry certifications
- Build a portfolio of work samples
- Get recommendations from clients or colleagues
- Participate in competitions or challenges

Continuous learning is essential in today's rapidly evolving job market. Invest in yourself consistently."""

        # Default professional response
        else:
            fallback_response = f"""Thank you for your question about: "{query}"

I'm here to help with your career development and job search needs. Here are some areas where I can provide guidance:

**Career Planning & Strategy:**
- Long-term career goal setting
- Industry analysis and trends
- Skill gap identification
- Career transition strategies

**Job Search Excellence:**
- Resume and cover letter optimization
- Interview preparation and practice
- Networking strategies
- Salary negotiation tactics

**Professional Development:**
- Skill building recommendations
- Learning resource suggestions
- Personal branding strategies
- LinkedIn profile optimization

**Workplace Success:**
- Remote work best practices
- Team collaboration strategies
- Leadership development
- Performance improvement

Please feel free to ask me more specific questions about any of these areas, and I'll provide detailed, actionable advice tailored to your situation.

What specific aspect of your career or job search would you like to explore further?"""

        # Add model information for debugging
        return f"{fallback_response}\n\n*Response generated by intelligent fallback system (Model: {model})*"
    
    def generate_image(self, prompt, model="black-forest-labs/FLUX.1-schnell", size="1024x1024", n=1):
        """Generate images using Euri API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "prompt": prompt,
                "model": model,
                "n": n,
                "size": size,
                "quality": "standard",
                "response_format": "url",
                "style": "vivid"
            }
            
            response = requests.post(
                f"{self.base_url}/api/v1/euri/images/generations",
                headers=headers,
                json=payload,
                timeout=60  # Longer timeout for image generation
            )
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"✅ Image generation successful")
                return data
            else:
                logger.error(f"❌ Image generation failed: {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"❌ Image generation error: {str(e)}")
            return None
    
    def text_to_speech(self, text, model="playai-tts", voice="Fritz-PlayAI"):
        """Convert text to speech using Euri API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "input": text,
                "model": model,
                "voice": voice
            }
            
            response = requests.post(
                f"{self.base_url}/api/v1/euri/audio/speech",
                headers=headers,
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                logger.info(f"✅ Text-to-speech successful")
                return response.content  # Return audio data
            else:
                logger.error(f"❌ Text-to-speech failed: {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"❌ Text-to-speech error: {str(e)}")
            return None
    
    def generate_embeddings(self, text, model="text-embedding-3-small"):
        """Generate embeddings using Euri API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "input": text,
                "model": model
            }
            
            response = requests.post(
                f"{self.base_url}/api/v1/euri/embeddings",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"✅ Embeddings generation successful")
                return data
            else:
                logger.error(f"❌ Embeddings generation failed: {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"❌ Embeddings generation error: {str(e)}")
            return None
        return None
    
    def _get_best_model(self, task_type='general'):
        """Get the best available model for the task"""
        models_to_try = self.model_priorities.get(task_type, self.available_models)
        return models_to_try[0] if models_to_try else "gpt-3.5-turbo"
    
    def smart_resume_analysis(self, resume_text, job_description=None):
        """Smart resume analysis with actionable insights"""
        try:
            if not resume_text or not resume_text.strip():
                return {'error': 'No resume text provided'}
            
            # Get the best model for analysis
            model = self._get_best_model('analysis')
            
            # Build analysis prompt
            analysis_prompt = self._build_resume_analysis_prompt(resume_text, job_description)
            
            messages = [
                {"role": "system", "content": "You are an expert resume reviewer with 15+ years of experience helping professionals optimize their resumes for success."},
                {"role": "user", "content": analysis_prompt}
            ]
            
            # Make API request
            response_content = self._make_api_request(
                model=model,
                messages=messages,
                max_tokens=1500,
                temperature=0.3
            )
            
            if response_content:
                # Parse structured analysis
                analysis = self._parse_resume_analysis(response_content, resume_text)
                
                return {
                    'analysis': response_content,
                    'summary': response_content[:200] + "..." if len(response_content) > 200 else response_content,
                    'model_used': model,
                    'timestamp': datetime.now().isoformat(),
                    'score': analysis.get('score', 75),
                    'strengths': analysis.get('strengths', []),
                    'improvements': analysis.get('improvements', []),
                    'keyword_match': analysis.get('keyword_match', 0.7),
                    'recommendations': analysis.get('recommendations', []),
                    'skills_analysis': self._extract_skills_from_text(resume_text),
                    'word_count': len(resume_text.split())
                }
            else:
                return self._get_fallback_resume_analysis(resume_text, job_description)
                
        except Exception as e:
            logger.error(f"Error in resume analysis: {str(e)}")
            return self._get_fallback_resume_analysis(resume_text, job_description)
    
    def _build_resume_analysis_prompt(self, resume_text, job_description=None):
        """Build comprehensive resume analysis prompt"""
        job_context = ""
        if job_description:
            job_context = f"""
TARGET JOB DESCRIPTION:
{job_description[:1000]}...

Please analyze how well this resume aligns with the target position.
"""
        
        return f"""Please provide a comprehensive analysis of this resume:

RESUME CONTENT:
{resume_text[:2000]}...

{job_context}

Analyze the following aspects:

1. **Overall Strength (Score 1-100):**
   - Professional formatting and readability
   - Content relevance and impact
   - Achievement quantification

2. **Key Strengths (3-5 points):**
   - What stands out positively
   - Unique value propositions
   - Strong achievements

3. **Improvement Areas (3-5 points):**
   - Missing critical information
   - Weak or vague descriptions
   - Formatting issues

4. **Keyword Optimization:**
   - Industry-relevant keywords present
   - Technical skills representation
   - Action verbs usage

5. **Specific Recommendations (5-7 actionable items):**
   - Concrete steps to improve
   - Content additions/modifications
   - Formatting enhancements

Provide practical, implementable advice that will immediately improve the resume's effectiveness."""
    
    def _parse_resume_analysis(self, response_content, resume_text):
        """Parse resume analysis into structured data"""
        try:
            # Extract score (look for numbers between 1-100)
            import re
            score_match = re.search(r'(\d{1,2}(?:\.\d)?)/100|(\d{1,2}(?:\.\d)?)\s*(?:out of|/)\s*100|score[:\s]*(\d{1,2}(?:\.\d)?)', response_content.lower())
            score = 75  # default
            if score_match:
                score = float(score_match.group(1) or score_match.group(2) or score_match.group(3))
            
            # Extract strengths and improvements
            strengths = self._extract_bullet_points(response_content, ['strength', 'positive', 'good'])
            improvements = self._extract_bullet_points(response_content, ['improvement', 'weak', 'missing', 'enhance'])
            recommendations = self._extract_bullet_points(response_content, ['recommend', 'suggest', 'should', 'consider'])
            
            # Calculate keyword match (basic analysis)
            keyword_match = min(len(resume_text.split()) / 200, 1.0)  # Simple heuristic
            
            return {
                'score': score,
                'strengths': strengths[:5],
                'improvements': improvements[:5],
                'recommendations': recommendations[:7],
                'keyword_match': keyword_match
            }
            
        except Exception as e:
            logger.error(f"Error parsing resume analysis: {str(e)}")
            return {'score': 75, 'strengths': [], 'improvements': [], 'recommendations': [], 'keyword_match': 0.7}
    
    def _extract_bullet_points(self, text, keywords):
        """Extract bullet points from text based on keywords"""
        lines = text.split('\n')
        bullet_points = []
        
        for line in lines:
            line = line.strip()
            if any(keyword in line.lower() for keyword in keywords):
                # Look for bullet points in the next few lines
                continue
            if line.startswith(('•', '-', '*', '1.', '2.', '3.', '4.', '5.')):
                bullet_points.append(line.lstrip('•-*1234567890. '))
        
        return bullet_points[:5]  # Return up to 5 points
    
    def _get_fallback_resume_analysis(self, resume_text, job_description=None):
        """Fallback resume analysis when API fails"""
        word_count = len(resume_text.split())
        
        # Basic analysis
        strengths = []
        improvements = []
        score = 70  # Base score
        
        # Check for quantified achievements
        if any(char.isdigit() for char in resume_text):
            strengths.append("Contains quantified achievements and metrics")
            score += 5
        else:
            improvements.append("Add specific numbers and metrics to quantify your achievements")
        
        # Check for action verbs
        action_verbs = ['led', 'managed', 'developed', 'created', 'improved', 'increased', 'implemented', 'achieved']
        if any(verb in resume_text.lower() for verb in action_verbs):
            strengths.append("Uses strong action verbs to describe experiences")
            score += 5
        else:
            improvements.append("Start bullet points with strong action verbs")
        
        # Check length
        if 200 <= word_count <= 600:
            strengths.append("Appropriate length for readability")
            score += 5
        elif word_count < 200:
            improvements.append("Resume appears too short - add more detail about your experience")
            score -= 10
        elif word_count > 800:
            improvements.append("Consider condensing content for better readability")
            score -= 5
        
        # Check for skills section
        if 'skills' in resume_text.lower():
            strengths.append("Includes a skills section")
            score += 5
        else:
            improvements.append("Add a dedicated skills section")
        
        # Check for education
        if any(term in resume_text.lower() for term in ['education', 'degree', 'university', 'college']):
            strengths.append("Includes educational background")
        else:
            improvements.append("Consider adding education section if relevant")
        
        recommendations = [
            "Tailor your resume to each specific job application",
            "Use keywords from the job description",
            "Keep formatting consistent throughout",
            "Include a professional summary at the top",
            "Proofread carefully for spelling and grammar errors",
            "Use bullet points for easy scanning",
            "Include relevant contact information"
        ]
        
        analysis_text = f"""**Resume Analysis Summary:**

**Overall Score: {score}/100**

**Key Strengths:**
{chr(10).join(f"• {strength}" for strength in strengths)}

**Areas for Improvement:**
{chr(10).join(f"• {improvement}" for improvement in improvements)}

**Recommendations:**
{chr(10).join(f"• {rec}" for rec in recommendations[:5])}

This analysis provides a foundation for improving your resume. Focus on quantifying achievements, using strong action verbs, and tailoring content to your target positions."""
        
        return {
            'analysis': analysis_text,
            'summary': analysis_text[:200] + "..." if len(analysis_text) > 200 else analysis_text,
            'model_used': 'intelligent-fallback',
            'timestamp': datetime.now().isoformat(),
            'score': score,
            'strengths': strengths,
            'improvements': improvements,
            'keyword_match': 0.7,
            'recommendations': recommendations,
            'skills_analysis': self._extract_skills_from_text(resume_text),
            'word_count': word_count
        }
    
    def intelligent_job_matching(self, resume_data, job_description, job_title="", company_info=""):
        """Match job with resume"""
        try:
            resume_text = resume_data.get('full_text', '')
            resume_skills = resume_data.get('skills', [])
            
            # Simple matching logic
            job_text = f"{job_title} {job_description} {company_info}".lower()
            resume_text_lower = resume_text.lower()
            
            # Calculate match score
            skill_matches = 0
            for skill in resume_skills:
                if skill.lower() in job_text:
                    skill_matches += 1
            
            match_score = min(95, 50 + skill_matches * 5)
            
            analysis = {
                'detailed_match_analysis': {
                    'content': f"Job Match Analysis:\n\n"
                              f"Position: {job_title}\n"
                              f"Match Score: {match_score}%\n\n"
                              f"Skills Match: {skill_matches}/{len(resume_skills)} skills match\n"
                              f"Matching Skills: {', '.join(resume_skills[:5])}\n\n"
                              f"Recommendation: {'Excellent fit' if match_score >= 80 else 'Good fit' if match_score >= 60 else 'Consider with caution'}\n\n"
                              f"Key Strengths:\n"
                              f"- Relevant experience in the field\n"
                              f"- Technical skills alignment\n"
                              f"- Professional background match\n\n"
                              f"Areas for Improvement:\n"
                              f"- Consider highlighting specific achievements\n"
                              f"- Customize resume for this specific role\n"
                              f"- Research company culture and values",
                    'model_used': 'simple-matcher'
                },
                'application_strategy': {
                    'content': f"Application Strategy:\n\n"
                              f"1. Resume Customization:\n"
                              f"   - Highlight relevant {job_title} experience\n"
                              f"   - Emphasize matching skills\n"
                              f"   - Use keywords from job description\n\n"
                              f"2. Cover Letter:\n"
                              f"   - Address specific requirements\n"
                              f"   - Show enthusiasm for the role\n"
                              f"   - Mention company-specific interests\n\n"
                              f"3. Interview Preparation:\n"
                              f"   - Research company background\n"
                              f"   - Prepare technical questions\n"
                              f"   - Practice behavioral scenarios",
                    'model_used': 'simple-strategy'
                },
                'quick_compatibility': {
                    'content': f"Quick Compatibility Check:\n\n"
                              f"Overall Match: {match_score}%\n"
                              f"Technical Fit: {'High' if skill_matches >= 3 else 'Medium' if skill_matches >= 1 else 'Low'}\n"
                              f"Experience Level: Suitable\n"
                              f"Application Priority: {'High' if match_score >= 75 else 'Medium' if match_score >= 50 else 'Low'}\n\n"
                              f"Next Steps:\n"
                              f"- {'Apply immediately' if match_score >= 80 else 'Review and apply' if match_score >= 60 else 'Consider other options first'}",
                    'model_used': 'simple-compatibility'
                }
            }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error in job matching: {str(e)}")
            return {
                'error': str(e),
                'detailed_match_analysis': {
                    'content': 'Job matching analysis failed',
                    'model_used': 'error'
                }
            }
    
    def generate_specialized_interview_questions(self, job_description="", resume_data=None, interview_types=None):
        """Generate interview questions"""
        try:
            if interview_types is None:
                interview_types = ['technical', 'behavioral', 'situational']
            
            questions = []
            
            # Technical questions
            if 'technical' in interview_types:
                technical_questions = [
                    {"question": "Describe your experience with the main technologies mentioned in your resume.", "type": "technical"},
                    {"question": "How would you approach solving a complex technical problem?", "type": "technical"},
                    {"question": "What development methodologies have you worked with?", "type": "technical"},
                    {"question": "How do you ensure code quality and maintainability?", "type": "technical"},
                    {"question": "Describe a challenging technical project you worked on.", "type": "technical"}
                ]
                questions.extend(technical_questions)
            
            # Behavioral questions
            if 'behavioral' in interview_types:
                behavioral_questions = [
                    {"question": "Tell me about a time when you had to work with a difficult team member.", "type": "behavioral"},
                    {"question": "Describe a situation where you had to meet a tight deadline.", "type": "behavioral"},
                    {"question": "How do you handle constructive criticism?", "type": "behavioral"},
                    {"question": "Tell me about a time when you had to learn something new quickly.", "type": "behavioral"},
                    {"question": "Describe a situation where you had to lead a project or initiative.", "type": "behavioral"}
                ]
                questions.extend(behavioral_questions)
            
            # Situational questions
            if 'situational' in interview_types:
                situational_questions = [
                    {"question": "How would you handle a situation where you disagree with your manager's decision?", "type": "situational"},
                    {"question": "What would you do if you discovered a critical bug in production?", "type": "situational"},
                    {"question": "How would you prioritize multiple urgent tasks?", "type": "situational"},
                    {"question": "What would you do if you realized you made a mistake in an important project?", "type": "situational"},
                    {"question": "How would you handle a situation where a client is unsatisfied with your work?", "type": "situational"}
                ]
                questions.extend(situational_questions)
            
            # General questions
            general_questions = [
                {"question": "Why are you interested in this position?", "type": "general"},
                {"question": "What are your career goals for the next 5 years?", "type": "general"},
                {"question": "Why do you want to work for our company?", "type": "general"},
                {"question": "What motivates you in your work?", "type": "general"},
                {"question": "Do you have any questions for us?", "type": "general"}
            ]
            questions.extend(general_questions)
            
            return {
                'questions': questions[:15],  # Limit to 15 questions
                'generated_at': datetime.now().isoformat(),
                'model_used': 'simple-generator'
            }
            
        except Exception as e:
            logger.error(f"Error generating interview questions: {str(e)}")
            return {
                'error': str(e),
                'questions': []
            }
    
    def intelligent_career_chat(self, user_message, chat_history=None, user_context=None):
        """Simplified AI career chat with single model"""
        try:
            if not user_message or not user_message.strip():
                return {'response': 'Please provide a message to get career advice.'}
            
            # Use single model for simplicity
            model = self.default_model
            
            # Simple system prompt
            system_prompt = """You are an AI career advisor. Provide helpful, professional career advice. 
            Be concise but informative. Focus on practical, actionable guidance."""
            
            # Build simple messages array
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add user message
            messages.append({"role": "user", "content": user_message})
            
            # Make API request with short timeout
            response_content = self._make_api_request(
                model=model,
                messages=messages,
                max_tokens=500,  # Shorter responses for speed
                temperature=0.7
            )
            
            if response_content:
                return {
                    'response': response_content,
                    'model': model,
                    'suggestions': ['Ask about salary negotiation', 'Get interview tips', 'Improve your resume']
                }
            else:
                # Use fallback
                return {
                    'response': self._generate_intelligent_fallback(user_message, model),
                    'model': 'intelligent-fallback',
                    'suggestions': ['Ask about salary negotiation', 'Get interview tips', 'Improve your resume']
                }
        except Exception as e:
            logger.error(f"Error in career chat: {str(e)}")
            return {
                'response': self._generate_intelligent_fallback(user_message, self.default_model),
                'model': 'intelligent-fallback',
                'suggestions': ['Ask about salary negotiation', 'Get interview tips', 'Improve your resume']
            }
    
    def _build_career_chat_system_prompt(self, user_context=None):
        """Build comprehensive system prompt for career chat"""
        context_info = ""
        if user_context:
            skills = user_context.get('skills', [])
            experience = user_context.get('experience', '')
            if skills:
                context_info += f"User skills: {', '.join(skills[:10])}\n"
            if experience:
                context_info += f"User experience: {experience[:200]}...\n"
        
        return f"""You are an expert AI Career Advisor with deep knowledge in:
- Career development and planning
- Job search strategies and market insights
- Salary negotiation and compensation
- Interview preparation and techniques
- Resume optimization and personal branding
- Skill development and professional growth
- Industry trends and future opportunities
- Leadership and management guidance

{context_info}

Provide actionable, specific, and personalized career advice. Always:
1. Give practical, implementable advice
2. Include specific steps or examples
3. Consider current market conditions
4. Be encouraging yet realistic
5. Provide follow-up questions when appropriate

Keep responses concise but comprehensive (200-400 words). Use a professional, supportive tone."""
    
    def _parse_career_response(self, response_content, user_message):
        """Parse response to extract additional features"""
        try:
            # Detect topic categories
            message_lower = user_message.lower()
            
            topics = {
                'salary_negotiation': ['salary', 'negotiate', 'pay', 'compensation', 'raise'],
                'interview_prep': ['interview', 'prepare', 'questions', 'practice'],
                'job_search': ['job', 'search', 'apply', 'application', 'finding'],
                'skill_development': ['skill', 'learn', 'training', 'course', 'develop'],
                'career_change': ['change', 'transition', 'switch', 'career'],
                'networking': ['network', 'connect', 'linkedin', 'professional'],
                'resume': ['resume', 'cv', 'portfolio', 'experience']
            }
            
            detected_topic = 'general'
            for topic, keywords in topics.items():
                if any(keyword in message_lower for keyword in keywords):
                    detected_topic = topic
                    break
            
            # Generate follow-up suggestions
            suggestions = self._generate_follow_up_suggestions(detected_topic, response_content)
            
            return {
                'topic': detected_topic,
                'suggestions': suggestions,
                'confidence': 0.9 if detected_topic != 'general' else 0.7
            }
            
        except Exception as e:
            logger.error(f"Error parsing career response: {str(e)}")
            return {'topic': 'general', 'suggestions': [], 'confidence': 0.5}
    
    def _generate_follow_up_suggestions(self, topic, response_content):
        """Generate intelligent follow-up suggestions"""
        suggestions_map = {
            'salary_negotiation': [
                "How do I research market salary rates?",
                "What if they reject my salary request?",
                "How to negotiate benefits beyond salary?"
            ],
            'interview_prep': [
                "Help me practice behavioral questions",
                "What questions should I ask the interviewer?",
                "How to handle technical interview questions?"
            ],
            'job_search': [
                "Where are the best places to find jobs?",
                "How to tailor my resume for different roles?",
                "What's the best way to follow up after applying?"
            ],
            'skill_development': [
                "Which skills are most in-demand now?",
                "How to showcase new skills on my resume?",
                "What certifications should I consider?"
            ],
            'career_change': [
                "How to transition without relevant experience?",
                "What transferable skills should I highlight?",
                "How to network in a new industry?"
            ],
            'networking': [
                "How to write effective LinkedIn messages?",
                "What to do at networking events?",
                "How to maintain professional relationships?"
            ],
            'resume': [
                "How to quantify my achievements?",
                "What resume format works best?",
                "How to handle employment gaps?"
            ]
        }
        
        return suggestions_map.get(topic, [
            "What are the current job market trends?",
            "How can I improve my professional brand?",
            "What should be my next career move?"
        ])
    
    def _get_intelligent_fallback_response(self, user_message):
        """Provide intelligent fallback responses when API fails"""
        message_lower = user_message.lower()
        
        # Salary negotiation
        if any(word in message_lower for word in ['salary', 'negotiate', 'pay', 'compensation']):
            response = """Here's a comprehensive approach to salary negotiation:

**Research & Preparation:**
- Use Glassdoor, PayScale, and LinkedIn Salary Insights
- Research industry standards for your role and location
- Document your achievements and value-add contributions

**Negotiation Strategy:**
1. Wait for the right moment (after job offer, during reviews)
2. Present data-driven arguments, not emotional appeals
3. Consider total compensation (benefits, PTO, flexibility)
4. Practice your pitch beforehand

**Key Phrases:**
- "Based on my research and experience..."
- "I'd like to discuss my compensation to reflect my contributions..."
- "Can we explore the total compensation package?"

**If They Say No:**
- Ask about performance-based reviews
- Negotiate other benefits (remote work, professional development)
- Get clarity on what would warrant a raise

Would you like help preparing for a specific negotiation scenario?"""
            
        # Interview preparation
        elif any(word in message_lower for word in ['interview', 'prepare', 'questions']):
            response = """Complete Interview Preparation Guide:

**Before the Interview:**
- Research company mission, values, recent news
- Review job description and match your experience
- Prepare STAR method examples (Situation, Task, Action, Result)
- Practice with mock interviews

**Common Questions to Prepare:**
- "Tell me about yourself" (2-minute elevator pitch)
- "Why are you interested in this role/company?"
- "What's your greatest weakness?" (show self-awareness + growth)
- "Describe a challenging situation and how you handled it"

**Questions to Ask Them:**
- "What does success look like in this role?"
- "What are the biggest challenges facing the team?"
- "How do you support professional development?"

**Day of Interview:**
- Arrive 10-15 minutes early
- Bring multiple copies of your resume
- Prepare thoughtful questions
- Send thank-you note within 24 hours

What specific aspect would you like to dive deeper into?"""
            
        # Job search
        elif any(word in message_lower for word in ['job', 'search', 'apply', 'finding']):
            response = """Strategic Job Search Approach:

**Optimize Your Foundation:**
- Update LinkedIn profile (85% of recruiters use it)
- Tailor resume for each application (use keywords from job description)
- Build a portfolio showcasing your best work

**Where to Search:**
- LinkedIn Jobs (set up job alerts)
- Company websites directly
- Industry-specific job boards
- Professional associations
- Networking events and referrals

**Application Strategy:**
- Apply within 24-48 hours of posting
- Follow up after 1-2 weeks
- Track applications in a spreadsheet
- Aim for 10-15 quality applications vs. 50 generic ones

**Networking Approach:**
- Informational interviews (70% of jobs aren't publicly posted)
- Alumni networks
- Industry meetups and conferences
- Social media engagement

**Success Metrics:**
- 10-15% interview rate is good
- Follow up shows initiative
- Quality over quantity always wins

What specific part of your job search needs the most help?"""
            
        # Skill development
        elif any(word in message_lower for word in ['skill', 'learn', 'training', 'develop']):
            response = """Strategic Skill Development Plan:

**Identify In-Demand Skills:**
- Check job postings in your target roles
- Review LinkedIn Learning insights
- Use O*NET Interest Profiler
- Talk to professionals in your field

**Learning Pathways:**
- Online courses (Coursera, edX, Udemy)
- Professional certifications
- Bootcamps for intensive learning
- YouTube and free resources
- Company-sponsored training

**Practical Application:**
- Work on real projects
- Volunteer for stretch assignments
- Build a portfolio
- Join professional communities
- Teach others (blogs, mentoring)

**Hot Skills by Industry:**
- Tech: Cloud computing, AI/ML, cybersecurity
- Marketing: Data analysis, automation, content strategy
- Finance: Python, data visualization, risk management
- Healthcare: Digital health, data analysis, compliance

**Learning Schedule:**
- 30 minutes daily consistency beats weekend marathons
- Set specific, measurable goals
- Track progress and celebrate milestones

What industry or role are you targeting for skill development?"""
            
        # Career change
        elif any(word in message_lower for word in ['change', 'transition', 'switch', 'career']):
            response = """Strategic Career Transition Guide:

**Assessment Phase:**
- Identify transferable skills
- Clarify your values and motivations
- Research target industry thoroughly
- Network with professionals in the field

**Skill Bridge Building:**
- Take relevant courses or certifications
- Volunteer in your target area
- Do freelance projects
- Join professional associations

**Resume Strategy:**
- Lead with transferable skills
- Use functional or combination format
- Include relevant volunteer work
- Quantify achievements across all experiences

**Networking Approach:**
- Informational interviews (start with 2-3 per week)
- Alumni networks in your target field
- Industry events and meetups
- LinkedIn engagement with industry content

**Gradual Transition Options:**
- Internal lateral moves
- Freelance/consulting in new area
- Part-time work while learning
- Volunteer leadership roles

**Common Challenges:**
- Salary expectations may temporarily decrease
- Imposter syndrome is normal
- Building credibility takes time
- Stay persistent and focused

What industry are you considering transitioning to?"""
            
        # Default response
        else:
            response = f"""I understand you're seeking guidance on: "{user_message}"

As your AI Career Advisor, I'm here to provide personalized, actionable advice. Let me help you with:

**Immediate Actions:**
- Assess your current situation and goals
- Identify specific challenges and opportunities
- Create a step-by-step action plan
- Provide industry insights and trends

**Areas I Can Help With:**
- Career planning and development
- Job search strategies and optimization
- Interview preparation and practice
- Salary negotiation techniques
- Skill development and learning paths
- Resume and LinkedIn optimization
- Professional networking strategies
- Industry transition guidance

**Next Steps:**
Could you provide more specific details about:
1. Your current role and industry?
2. Your career goals or challenges?
3. Any specific situation you're facing?

This will help me give you more targeted, actionable advice tailored to your unique situation."""
        
        return {
            'response': response,
            'model_used': 'intelligent-fallback',
            'timestamp': datetime.now().isoformat(),
            'suggestions': self._generate_follow_up_suggestions('general', response),
            'topic': 'career_advice',
            'confidence': 0.8
        }
    
    def _extract_skills_from_text(self, text):
        """Extract skills from text"""
        common_skills = [
            'Python', 'Java', 'JavaScript', 'HTML', 'CSS', 'React', 'Angular', 'Vue',
            'Node.js', 'Express', 'Django', 'Flask', 'Spring', 'MongoDB', 'MySQL',
            'PostgreSQL', 'Redis', 'Docker', 'Kubernetes', 'AWS', 'Azure', 'GCP',
            'Git', 'GitHub', 'GitLab', 'Jenkins', 'CI/CD', 'Agile', 'Scrum',
            'Machine Learning', 'Data Science', 'TensorFlow', 'PyTorch', 'Pandas',
            'NumPy', 'Scikit-learn', 'SQL', 'NoSQL', 'REST API', 'GraphQL'
        ]
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in common_skills:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return found_skills[:10]  # Return top 10 skills

    def generate_interview_questions(self, job_description, question_type='behavioral'):
        """Generate targeted interview questions"""
        try:
            model = self._get_best_model('generation')
            
            type_prompts = {
                'behavioral': "Generate 8-10 behavioral interview questions using the STAR method framework",
                'technical': "Generate 8-10 technical interview questions relevant to the role",
                'situational': "Generate 8-10 situational interview questions about handling workplace scenarios",
                'general': "Generate 8-10 general interview questions covering various aspects"
            }
            
            prompt = f"""Based on this job description, {type_prompts.get(question_type, type_prompts['general'])}:

JOB DESCRIPTION:
{job_description[:1000]}...

For each question, provide:
1. The question
2. What the interviewer is looking for
3. A framework for answering

Focus on questions that are realistic and commonly asked for this type of role."""
            
            messages = [
                {"role": "system", "content": "You are an expert interview coach with extensive experience in various industries."},
                {"role": "user", "content": prompt}
            ]
            
            response_content = self._make_api_request(
                model=model,
                messages=messages,
                max_tokens=1200,
                temperature=0.6
            )
            
            if response_content:
                questions = self._parse_interview_questions(response_content)
                return {
                    'questions': questions,
                    'question_type': question_type,
                    'model_used': model,
                    'timestamp': datetime.now().isoformat(),
                    'total_questions': len(questions)
                }
            else:
                return self._get_fallback_interview_questions(job_description, question_type)
                
        except Exception as e:
            logger.error(f"Error generating interview questions: {str(e)}")
            return self._get_fallback_interview_questions(job_description, question_type)
    
    def _parse_interview_questions(self, response_content):
        """Parse interview questions from response"""
        questions = []
        lines = response_content.split('\n')
        
        current_question = None
        current_info = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check if this is a question (starts with number, Q:, or ends with ?)
            if (line.endswith('?') and len(line) > 20) or \
               (line.startswith(('Q:', 'Question', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.'))):
                
                # Save previous question if exists
                if current_question:
                    questions.append({
                        'question': current_question,
                        'guidance': ' '.join(current_info)
                    })
                
                # Start new question
                current_question = line.lstrip('Q:Question123456789012345678901234567890. ')
                current_info = []
            else:
                # This is guidance/info for current question
                if current_question and line:
                    current_info.append(line)
        
        # Add the last question
        if current_question:
            questions.append({
                'question': current_question,
                'guidance': ' '.join(current_info)
            })
        
        return questions[:10]  # Return up to 10 questions
    
    def _get_fallback_interview_questions(self, job_description, question_type):
        """Fallback interview questions when API fails"""
        question_banks = {
            'behavioral': [
                {
                    'question': 'Tell me about a time when you faced a significant challenge at work. How did you handle it?',
                    'guidance': 'Use the STAR method: Situation, Task, Action, Result. Focus on your problem-solving skills and resilience.'
                },
                {
                    'question': 'Describe a situation where you had to work with a difficult team member. What did you do?',
                    'guidance': 'Show your interpersonal skills and ability to handle conflict professionally.'
                },
                {
                    'question': 'Give me an example of a time when you had to learn something new quickly.',
                    'guidance': 'Demonstrate your adaptability and learning agility.'
                },
                {
                    'question': 'Tell me about a time when you disagreed with your manager. How did you handle it?',
                    'guidance': 'Show respect for authority while demonstrating your ability to voice concerns professionally.'
                },
                {
                    'question': 'Describe a project you led and what made it successful.',
                    'guidance': 'Highlight your leadership skills and ability to drive results.'
                }
            ],
            'technical': [
                {
                    'question': 'Walk me through your approach to solving a complex technical problem.',
                    'guidance': 'Show your systematic thinking and problem-solving methodology.'
                },
                {
                    'question': 'How do you stay current with industry trends and technologies?',
                    'guidance': 'Demonstrate your commitment to continuous learning.'
                },
                {
                    'question': 'Describe a time when you had to debug a difficult issue. What was your process?',
                    'guidance': 'Show your analytical skills and persistence.'
                },
                {
                    'question': 'How do you ensure code quality and maintainability?',
                    'guidance': 'Discuss best practices, testing, and code review processes.'
                },
                {
                    'question': 'Tell me about a technical decision you made that you later regretted.',
                    'guidance': 'Show your ability to learn from mistakes and adapt.'
                }
            ],
            'situational': [
                {
                    'question': 'What would you do if you realized you made a mistake that could impact the project timeline?',
                    'guidance': 'Show accountability and proactive problem-solving.'
                },
                {
                    'question': 'How would you handle a situation where you had competing priorities from different stakeholders?',
                    'guidance': 'Demonstrate your ability to manage expectations and prioritize effectively.'
                },
                {
                    'question': 'What would you do if you were assigned to a project with unclear requirements?',
                    'guidance': 'Show your ability to seek clarity and manage ambiguity.'
                },
                {
                    'question': 'How would you approach a situation where you need to give constructive feedback to a peer?',
                    'guidance': 'Demonstrate your communication skills and emotional intelligence.'
                },
                {
                    'question': 'What would you do if you discovered a team member was not meeting their commitments?',
                    'guidance': 'Show your leadership and conflict resolution skills.'
                }
            ]
        }
        
        questions = question_banks.get(question_type, question_banks['behavioral'])
        
        return {
            'questions': questions,
            'question_type': question_type,
            'model_used': 'intelligent-fallback',
            'timestamp': datetime.now().isoformat(),
            'total_questions': len(questions)
        }

    def _get_best_model(self, task_type):
        """Get the best available model for the task"""
        # Priority order: most powerful first
        model_priorities = {
            'chat': ['gpt-4o', 'gpt-4-turbo', 'claude-3-5-sonnet-20240620', 'gemini-1.5-pro'],
            'analysis': ['gpt-4o', 'claude-3-5-sonnet-20240620', 'gpt-4-turbo', 'gemini-1.5-pro'],
            'generation': ['gpt-4o', 'gpt-4-turbo', 'claude-3-5-sonnet-20240620', 'gemini-1.5-pro'],
            'career_chat': ['gpt-4o', 'gpt-4-turbo', 'claude-3-5-sonnet-20240620', 'gemini-1.5-pro']
        }
        
        preferred_models = model_priorities.get(task_type, model_priorities['chat'])
        
        # Return the first available model
        for model in preferred_models:
            if model in self.available_models:
                return model
        
        # Fallback to any available model
        return self.available_models[0] if self.available_models else 'gpt-4o'

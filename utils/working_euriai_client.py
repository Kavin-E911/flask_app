#!/usr/bin/env python3
"""
Working EuriAI Client for Career Assistant
Uses only confirmed working models with optimal parameters
"""

from euriai import EuriaiClient
import logging
import time

logger = logging.getLogger(__name__)

class WorkingEuriAIClient:
    """Career Assistant AI Client using only WORKING EuriAI models"""
    
    def __init__(self, api_key=None):
        # Use the working API key from your research
        self.api_key = api_key or "euri-48153335055a3457de8fd7e05c0b31850504769757eea1d68caf883206db1540"
        
        # CONFIRMED WORKING MODELS (from your testing)
        self.working_models = {
            "gpt-4.1-nano": {
                "speed": "very_fast",
                "quality": "good", 
                "optimal": {"temperature": 0.7, "max_tokens": 100}
            },
            "gpt-4.1-mini": {
                "speed": "fast",
                "quality": "very_good",
                "optimal": {"temperature": 0.6, "max_tokens": 200}
            },
            "deepseek-r1-distill-llama-70b": {
                "speed": "medium",
                "quality": "excellent", 
                "optimal": {"temperature": 0.5, "max_tokens": 300}
            },
            "llama-3.3-70b": {
                "speed": "medium",
                "quality": "excellent",
                "optimal": {"temperature": 0.7, "max_tokens": 250}
            }
        }
        
        # Primary model for career advice (best balance of speed + quality)
        self.primary_model = "gpt-4.1-mini"
        self.backup_model = "deepseek-r1-distill-llama-70b"
        self.fast_model = "gpt-4.1-nano"
        
        logger.info(f"✅ WorkingEuriAI Client initialized with {len(self.working_models)} confirmed models")
    
    def generate_response(self, user_message, system_prompt=None, use_case="career_advice"):
        """Generate response using working models with career optimization"""
        
        # Choose model based on use case
        if use_case == "quick_response":
            model = self.fast_model
        elif use_case == "complex_analysis":
            model = self.backup_model  
        else:
            model = self.primary_model
        
        # Try primary model first
        response = self._try_model(model, user_message, system_prompt)
        if response:
            return response
            
        # Try backup models
        for backup_model in self.working_models.keys():
            if backup_model != model:
                response = self._try_model(backup_model, user_message, system_prompt)
                if response:
                    logger.info(f"✅ Success with backup model: {backup_model}")
                    return response
        
        # Final fallback
        return self._get_career_fallback(user_message)
    
    def _try_model(self, model_name, user_message, system_prompt):
        """Try a specific model with optimal parameters"""
        try:
            client = EuriaiClient(api_key=self.api_key, model=model_name)
            
            # Get optimal parameters for this model
            params = self.working_models[model_name]["optimal"].copy()
            
            # Create enhanced prompt for career advice
            if system_prompt:
                prompt = f"{system_prompt}\n\nUser Question: {user_message}"
            else:
                prompt = f"You are a professional career advisor. Provide helpful, actionable career guidance.\n\nUser Question: {user_message}"
            
            params["prompt"] = prompt
            
            logger.info(f"🔄 Trying model: {model_name}")
            response = client.generate_completion(**params)
            
            if response and "choices" in response and len(response["choices"]) > 0:
                content = response["choices"][0]["message"]["content"]
                logger.info(f"✅ Success with {model_name}: {len(content)} chars")
                return content
            else:
                logger.warning(f"⚠️ No content from {model_name}")
                return None
                
        except Exception as e:
            logger.warning(f"❌ Model {model_name} failed: {str(e)}")
            return None
    
    def _get_career_fallback(self, user_message):
        """Intelligent career-focused fallback responses"""
        user_lower = user_message.lower()
        
        if any(word in user_lower for word in ['hello', 'hi', 'hey', 'start']):
            return """👋 **Welcome to your AI Career Assistant!**

I'm here to help you succeed in your career journey. I can assist you with:

🎯 **Career Planning** - Roadmaps, goal setting, career transitions
📝 **Resume & LinkedIn** - Optimization, formatting, keyword enhancement  
💼 **Job Search** - Strategies, applications, networking tips
🎤 **Interview Prep** - Practice questions, STAR method, confidence building
📈 **Skill Development** - Learning paths, certifications, growth opportunities
💰 **Salary Negotiation** - Research, tactics, total compensation

**What would you like to work on today?**"""

        elif any(word in user_lower for word in ['roadmap', 'plan', 'career path', 'direction']):
            return """🗺️ **Your Personalized Career Roadmap**

## **Phase 1: Self-Discovery (Weeks 1-2)**
- ✅ **Skills Audit**: List technical + soft skills
- ✅ **Values Assessment**: What matters most in work?
- ✅ **Interest Exploration**: What energizes you?
- ✅ **Strengths Analysis**: Natural talents + abilities

## **Phase 2: Market Research (Weeks 3-4)**
- 🔍 **Industry Analysis**: Growth sectors + trends
- 📊 **Role Research**: Job descriptions + requirements  
- 💰 **Salary Research**: Compensation benchmarks
- 🌐 **Network Mapping**: Target companies + contacts

## **Phase 3: Skill Building (Months 2-3)**
- 📚 **Gap Analysis**: Skills you need to develop
- 🎓 **Learning Plan**: Courses, certifications, practice
- 💼 **Project Portfolio**: Demonstrate your abilities
- 🤝 **Mentorship**: Connect with industry professionals

## **Phase 4: Application Strategy (Month 4)**
- 📝 **Resume Optimization**: ATS-friendly + compelling
- 💻 **LinkedIn Enhancement**: Professional brand building
- 🎯 **Target Applications**: Quality over quantity approach
- 📞 **Network Activation**: Leverage connections

## **Phase 5: Interview Excellence (Ongoing)**
- 🎤 **STAR Method Practice**: Behavioral questions
- 🧠 **Technical Preparation**: Role-specific skills
- 💪 **Confidence Building**: Mock interviews + feedback
- 🔄 **Continuous Improvement**: Learn from each interview

**Which phase would you like to dive deeper into?**"""

        elif any(word in user_lower for word in ['resume', 'cv']):
            return """📝 **Resume Optimization Strategy**

## **✨ ATS-Optimized Structure**
1. **Header** - Name, phone, email, LinkedIn, portfolio
2. **Professional Summary** - 2-3 powerful sentences
3. **Core Skills** - Technical + soft skills (use keywords!)
4. **Professional Experience** - Results-focused bullet points
5. **Education & Certifications** - Relevant credentials

## **🎯 Power Writing Formula**
**Action Verb** + **What You Did** + **Quantified Result**

❌ *"Responsible for managing social media"*
✅ *"Increased social media engagement by 145% through strategic content planning and community management"*

## **📊 Quantify Everything**
- Revenue generated or saved
- Percentages of improvement  
- Team sizes managed
- Projects completed
- Time/cost reductions

## **🔑 Keyword Optimization**
- Mirror job description language
- Use industry-specific terms
- Include relevant technologies/tools
- Match required qualifications

## **🚀 Pro Tips**
- ✅ Keep it 1-2 pages maximum
- ✅ Use consistent formatting
- ✅ Tailor for each application
- ✅ Proofread multiple times
- ✅ Save as PDF for applications

**Need help with a specific section? Just ask!**"""

        elif any(word in user_lower for word in ['interview', 'questions']):
            return """🎯 **Interview Mastery Guide**

## **🌟 STAR Method Framework**
**S**ituation - Set the scene
**T**ask - Explain your responsibility  
**A**ction - Detail what you did
**R**esult - Share the positive outcome

## **💡 Common Questions + Strategies**

### **"Tell me about yourself"**
**Formula**: Current role + Key achievements + Why you're here
*"I'm a marketing specialist with 5 years driving digital campaigns that increased conversions by 40%. I'm excited about this role because..."*

### **"Why do you want this position?"**
**Research** the company, role, and industry
**Connect** your skills to their needs
**Show** genuine enthusiasm

### **"What's your greatest weakness?"**
**Choose** a real weakness you're improving
**Explain** steps you're taking to address it
**Show** growth mindset

## **🎤 Behavioral Question Categories**
- **Leadership**: "Tell me about a time you led a team"
- **Problem-Solving**: "Describe a challenge you overcame"  
- **Teamwork**: "How do you handle conflict?"
- **Adaptability**: "Tell me about a time you had to learn quickly"

## **❓ Questions to Ask Them**
- "What does success look like in this role?"
- "What are the biggest challenges facing the team?"
- "How would you describe the company culture?"
- "What opportunities are there for professional development?"

**Ready to practice? Give me a question you're worried about!**"""

        elif any(word in user_lower for word in ['salary', 'negotiate', 'pay', 'compensation']):
            return """💰 **Salary Negotiation Masterclass**

## **📊 Research Phase (Do This First!)**
- 🌐 **Glassdoor, PayScale, Salary.com** - Market benchmarks
- 📍 **Location Factors** - Cost of living adjustments
- 🏢 **Company Size** - Startups vs. enterprises differ
- 📈 **Industry Standards** - Tech vs. healthcare vs. finance
- 🎓 **Experience Level** - Junior vs. senior ranges

## **💪 Build Your Value Case**
- 📊 **Quantified Achievements** - Revenue, efficiency, savings
- 🏆 **Unique Skills** - What makes you special?
- 📈 **Market Demand** - How in-demand are your skills?
- 🎯 **Role Requirements** - Perfect match examples

## **🗣️ Negotiation Script**
*"I'm very excited about this opportunity and believe I can add significant value to your team. Based on my research and the value I bring through [specific skills/achievements], I was hoping we could discuss a salary of $X. This reflects market rates for similar roles and my proven track record of [specific results]."*

## **💎 Total Compensation Package**
Don't just focus on base salary:
- 💰 **Base Salary** - Your primary compensation
- 🎁 **Signing Bonus** - One-time payment  
- 🏖️ **PTO Days** - Additional vacation time
- 📚 **Learning Budget** - Professional development
- 🏠 **Remote Work** - Flexibility options
- 📈 **Equity/Stock Options** - Long-term value

## **⏰ Timing Strategy**
- ✅ **Wait for the offer** - Let them go first
- ✅ **Express enthusiasm** - Show you want the job
- ✅ **Take time to consider** - "Let me review and get back to you"
- ✅ **Be collaborative** - "How can we make this work?"

**What specific aspect of negotiation concerns you most?**"""

        else:
            return """🚀 **AI Career Assistant - Ready to Help!**

I'm your dedicated career advisor, powered by advanced AI and designed specifically for professional success.

## **🎯 What I Can Help You With**

### **📋 Career Strategy**
- Personalized career roadmaps and goal setting
- Industry insights and market analysis
- Career transition planning and guidance

### **📝 Application Materials**
- Resume optimization and ATS formatting
- LinkedIn profile enhancement
- Cover letter writing and customization

### **💼 Job Search Excellence**
- Strategic job search approaches
- Networking strategies and relationship building
- Application tracking and follow-up systems

### **🎤 Interview Success**
- STAR method practice and behavioral questions
- Technical interview preparation
- Confidence building and anxiety management

### **💰 Negotiation Support**
- Salary research and market analysis
- Negotiation strategies and scripts
- Total compensation package evaluation

### **📈 Professional Growth**
- Skill development recommendations
- Leadership and management guidance
- Work-life balance strategies

## **🌟 Getting Started**
Simply tell me:
- What's your current career situation?
- What challenge are you facing?
- What goal would you like to achieve?

**I provide personalized, actionable advice to help you succeed. What would you like to focus on first?**"""

    # Career-specific helper methods
    def quick_career_advice(self, question):
        """Quick career advice using fast model"""
        return self.generate_response(question, use_case="quick_response")
    
    def complex_career_analysis(self, question):
        """Complex career analysis using best model"""
        return self.generate_response(question, use_case="complex_analysis")
    
    def get_working_models(self):
        """Get list of confirmed working models"""
        return list(self.working_models.keys())

# Easy integration function for Flask
def get_career_response_euriai(user_message, system_prompt=None):
    """Simple function to get career advice using working EuriAI models"""
    client = WorkingEuriAIClient()
    return client.generate_response(user_message, system_prompt)

if __name__ == "__main__":
    # Test the client
    print("🧪 Testing Working EuriAI Client...")
    
    client = WorkingEuriAIClient()
    
    test_questions = [
        "Hello, I need career advice",
        "Help me create a career roadmap", 
        "How do I negotiate salary?"
    ]
    
    for question in test_questions:
        print(f"\n❓ Question: {question}")
        response = client.generate_response(question)
        print(f"✅ Response: {response[:150]}...")
        print("-" * 50)

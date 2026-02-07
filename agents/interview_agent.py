"""
Simple Interview Agent - Fallback Implementation
"""
import logging
from utils.advanced_euri_client import AdvancedEuriClient

logger = logging.getLogger(__name__)

class EnhancedInterviewAgent:
    """Simple fallback interview agent"""
    
    def __init__(self):
        self.ai_client = AdvancedEuriClient()
        logger.info("Simple EnhancedInterviewAgent initialized")
    
    def generate_interview_questions(self, job_data=None, resume_data=None, interview_types=None, count=10):
        """Generate interview questions"""
        try:
            if interview_types is None:
                interview_types = ['technical', 'behavioral', 'situational']
            
            job_description = ""
            if job_data:
                job_description = job_data.get('description', '')
            
            # Use AI client to generate questions
            result = self.ai_client.generate_specialized_interview_questions(
                job_description=job_description,
                resume_data=resume_data,
                interview_types=interview_types
            )
            
            questions = result.get('questions', [])
            
            # Limit to requested count
            return {
                'questions': questions[:count],
                'total_generated': len(questions),
                'interview_types': interview_types,
                'generated_at': result.get('generated_at', ''),
                'model_used': result.get('model_used', 'simple-generator')
            }
            
        except Exception as e:
            logger.error(f"Error generating interview questions: {str(e)}")
            return {
                'error': str(e),
                'questions': []
            }
    
    def analyze_interview_answer(self, question, answer, question_type="general"):
        """Analyze interview answer"""
        try:
            if not answer or not answer.strip():
                return {
                    'feedback': 'No answer provided. Please provide an answer to get feedback.',
                    'score': 0,
                    'suggestions': ['Provide a complete answer to the question']
                }
            
            # Simple analysis based on answer length and content
            word_count = len(answer.split())
            
            if word_count < 10:
                score = 30
                feedback = "Your answer is quite brief. Consider providing more detail and specific examples."
                suggestions = [
                    "Expand on your answer with more details",
                    "Include specific examples or experiences",
                    "Show your thought process"
                ]
            elif word_count < 50:
                score = 60
                feedback = "Good start! Your answer covers the basics. Consider adding more specific examples."
                suggestions = [
                    "Add concrete examples from your experience",
                    "Quantify your achievements where possible",
                    "Show the impact of your actions"
                ]
            else:
                score = 85
                feedback = "Excellent detailed answer! You've provided good context and examples."
                suggestions = [
                    "Great job providing detailed examples",
                    "Consider practicing the delivery for smoothness",
                    "Make sure to stay within time limits"
                ]
            
            # Adjust score based on question type
            if question_type == "behavioral" and "example" in answer.lower():
                score += 5
            elif question_type == "technical" and any(tech in answer.lower() for tech in ["implement", "design", "algorithm", "solution"]):
                score += 5
            elif question_type == "situational" and "would" in answer.lower():
                score += 5
            
            return {
                'feedback': feedback,
                'score': min(score, 100),
                'suggestions': suggestions,
                'word_count': word_count,
                'analysis_type': 'simple-analysis'
            }
            
        except Exception as e:
            logger.error(f"Error analyzing interview answer: {str(e)}")
            return {
                'error': str(e),
                'feedback': 'Unable to analyze answer',
                'score': 0
            }
    
    def get_interview_tips(self, interview_type="general"):
        """Get interview tips"""
        try:
            tips = {
                'general': [
                    "Research the company and role thoroughly",
                    "Practice common interview questions",
                    "Prepare specific examples of your achievements",
                    "Dress appropriately and arrive early",
                    "Prepare thoughtful questions to ask",
                    "Follow up with a thank-you note"
                ],
                'technical': [
                    "Review fundamental concepts in your field",
                    "Practice coding problems and algorithms",
                    "Prepare to explain your technical projects",
                    "Be ready to write code on a whiteboard",
                    "Understand system design principles",
                    "Practice explaining complex concepts simply"
                ],
                'behavioral': [
                    "Use the STAR method (Situation, Task, Action, Result)",
                    "Prepare specific examples from your experience",
                    "Focus on your contributions and impact",
                    "Be honest about challenges and failures",
                    "Show growth and learning from experiences",
                    "Practice storytelling and clear communication"
                ],
                'situational': [
                    "Think through your approach step by step",
                    "Consider multiple perspectives and stakeholders",
                    "Show problem-solving and critical thinking",
                    "Demonstrate leadership and initiative",
                    "Be prepared to discuss trade-offs",
                    "Stay calm and think before answering"
                ]
            }
            
            return {
                'tips': tips.get(interview_type, tips['general']),
                'interview_type': interview_type,
                'total_tips': len(tips.get(interview_type, tips['general']))
            }
            
        except Exception as e:
            logger.error(f"Error getting interview tips: {str(e)}")
            return {
                'error': str(e),
                'tips': []
            }
    
    def generate_interview_report(self, questions, answers, scores):
        """Generate interview performance report"""
        try:
            if not questions or not answers:
                return {
                    'error': 'No questions or answers provided',
                    'report': ''
                }
            
            total_questions = len(questions)
            answered_questions = len([a for a in answers if a and a.strip()])
            average_score = sum(scores) / len(scores) if scores else 0
            
            report = f"""Interview Performance Report
Generated on: {logger.info}

Summary:
- Total Questions: {total_questions}
- Questions Answered: {answered_questions}
- Average Score: {average_score:.1f}/100
- Completion Rate: {(answered_questions/total_questions*100):.1f}%

Performance Analysis:
"""
            
            if average_score >= 80:
                report += "Excellent performance! You demonstrated strong knowledge and communication skills."
            elif average_score >= 60:
                report += "Good performance with room for improvement. Focus on providing more detailed examples."
            else:
                report += "Performance needs improvement. Consider more practice and preparation."
            
            report += f"""

Recommendations:
1. {'Continue your excellent preparation' if average_score >= 80 else 'Practice more interview questions'}
2. {'Maintain your confident communication style' if average_score >= 70 else 'Work on providing more detailed answers'}
3. {'Keep up the good work' if average_score >= 80 else 'Focus on specific examples and achievements'}

Next Steps:
- Review the detailed feedback for each question
- Practice areas where you scored lower
- Prepare additional examples for common question types
"""
            
            return {
                'report': report,
                'summary': {
                    'total_questions': total_questions,
                    'answered_questions': answered_questions,
                    'average_score': average_score,
                    'completion_rate': (answered_questions/total_questions*100)
                }
            }
            
        except Exception as e:
            logger.error(f"Error generating interview report: {str(e)}")
            return {
                'error': str(e),
                'report': 'Unable to generate report'
            }

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash, send_file
import os
import sys
import json
import tempfile
import traceback
import logging
from datetime import datetime
from werkzeug.utils import secure_filename
import uuid

# Import your existing modules
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'jobsearch agent', 'job_search_assistant'))

# Disable Gemini client - using only Euri API
# try:
#     from utils.gemini_client import GeminiAPIClient
# except ImportError:
#     GeminiAPIClient = None
GeminiAPIClient = None  # Force disable to use only Euri

# Import Working EuriAI Client separately (our confirmed working solution)
try:
    print(f"🔍 Current working directory: {os.getcwd()}")
    print(f"🔍 Python path: {sys.path[:3]}...")
    from utils.working_euriai_client import WorkingEuriAIClient, get_career_response_euriai
    print("✅ Working EuriAI Client imported successfully!")
except ImportError as e:
    print(f"❌ Working EuriAI Client import error: {e}")
    WorkingEuriAIClient = None
    get_career_response_euriai = None

# Import other clients (optional fallbacks)
try:
    from utils.ultimate_ai_client import UltimateAIClient, get_ultimate_response
except ImportError:
    UltimateAIClient = None
    get_ultimate_response = None

# Import ATS Analyzer and Resume Template Generator
try:
    from utils.ats_analyzer import ATSAnalyzer
    from utils.resume_template_generator import ResumeTemplateGenerator
    from utils.pdf_processor import PDFResumeProcessor
    print("✅ ATS Analyzer, Resume Template Generator, and PDF Processor imported successfully!")
except ImportError as e:
    print(f"❌ ATS tools import error: {e}")
    ATSAnalyzer = None
    ResumeTemplateGenerator = None
    PDFResumeProcessor = None

try:
    from utils.simple_euri_client import SimpleEuriClient, get_career_response
except ImportError:
    SimpleEuriClient = None
    get_career_response = None

try:
    from utils.advanced_euri_client import AdvancedEuriClient
except ImportError as e:
    print(f"❌ AdvancedEURIClient import error: {e}")
    AdvancedEURIClient = None

try:
    from agents.enhanced_job_search_agent import EnhancedJobSearchAgent
except ImportError:
    try:
        # Try local fallback
        from agents.enhanced_job_search_agent import EnhancedJobSearchAgent
    except ImportError:
        EnhancedJobSearchAgent = None

try:
    from agents.interview_agent import EnhancedInterviewAgent
except ImportError:
    try:
        # Try local fallback
        from agents.interview_agent import EnhancedInterviewAgent
    except ImportError:
        EnhancedInterviewAgent = None

try:
    from utils.resume_parser import ResumeParser
except ImportError:
    try:
        # Try local fallback
        from utils.resume_parser import ResumeParser
    except ImportError:
        ResumeParser = None

try:
    from utils.job_scraper import JobScraper
except ImportError:
    try:
        # Try local fallback
        from utils.job_scraper import JobScraper
    except ImportError:
        JobScraper = None

try:
    import config
except ImportError:
    config = None

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize components
def initialize_components():
    """Initialize all AI components"""
    try:
        # Update API key - WORKING EuriAI API KEY  
        os.environ['EURI_API_KEY'] = 'euri-48153335055a3457de8fd7e05c0b31850504769757eea1d68caf883206db1540'
        # Disable Gemini API to use only working EuriAI
        # os.environ['GEMINI_API_KEY'] = 'your-gemini-api-key-here'
        
        components = {}
        
        # Initialize WORKING EuriAI Client - uses confirmed working models
        logger.info("🚀 Initializing Working EuriAI Client with confirmed models...")
        if WorkingEuriAIClient:
            try:
                components['ai_client'] = WorkingEuriAIClient()
                logger.info("✅ Working EuriAI Client initialized - REAL AI RESPONSES!")
            except Exception as e:
                logger.error(f"❌ Error initializing WorkingEuriAIClient: {str(e)}")
        else:
            logger.warning("⚠️ WorkingEuriAIClient not available")
        
        # Fallback to basic response function if no clients work
        if 'ai_client' not in components:
            logger.info("ℹ️ Using fallback response system")
        
        # Initialize components if available
        # (AI client already initialized above)
        
        if EnhancedJobSearchAgent:
            try:
                components['job_search_agent'] = EnhancedJobSearchAgent()
                logger.info("✅ EnhancedJobSearchAgent initialized")
            except Exception as e:
                logger.error(f"❌ Error initializing EnhancedJobSearchAgent: {str(e)}")
        
        if EnhancedInterviewAgent:
            try:
                components['interview_agent'] = EnhancedInterviewAgent()
                logger.info("✅ EnhancedInterviewAgent initialized")
            except Exception as e:
                logger.error(f"❌ Error initializing EnhancedInterviewAgent: {str(e)}")
        
        if ResumeParser:
            try:
                components['resume_parser'] = ResumeParser()
                logger.info("✅ ResumeParser initialized")
            except Exception as e:
                logger.error(f"❌ Error initializing ResumeParser: {str(e)}")
        
        if JobScraper:
            try:
                components['job_scraper'] = JobScraper()
                logger.info("✅ JobScraper initialized")
            except Exception as e:
                logger.error(f"❌ Error initializing JobScraper: {str(e)}")
        
        logger.info(f"✅ {len(components)} components initialized successfully")
        return components
    except Exception as e:
        logger.error(f"❌ Error initializing components: {str(e)}")
        return {}

# Global components
components = initialize_components()

# Helper functions
def save_job_locally(job_data):
    """Save job data locally"""
    try:
        jobs_dir = os.path.join(os.path.dirname(__file__), 'saved_jobs')
        os.makedirs(jobs_dir, exist_ok=True)
        
        job_id = str(uuid.uuid4())
        job_data['id'] = job_id
        job_data['saved_at'] = datetime.now().isoformat()
        
        job_file = os.path.join(jobs_dir, f"{job_id}.json")
        with open(job_file, 'w') as f:
            json.dump(job_data, f, indent=2)
        
        return job_id
    except Exception as e:
        logger.error(f"Error saving job: {str(e)}")
        return None

def load_saved_jobs():
    """Load saved jobs from local storage"""
    try:
        jobs_dir = os.path.join(os.path.dirname(__file__), 'saved_jobs')
        if not os.path.exists(jobs_dir):
            return []
        
        jobs = []
        for file in os.listdir(jobs_dir):
            if file.endswith('.json'):
                try:
                    with open(os.path.join(jobs_dir, file), 'r') as f:
                        job_data = json.load(f)
                        jobs.append(job_data)
                except Exception as e:
                    logger.error(f"Error loading job file {file}: {str(e)}")
        
        return sorted(jobs, key=lambda x: x.get('saved_at', ''), reverse=True)
    except Exception as e:
        logger.error(f"Error loading saved jobs: {str(e)}")
        return []

def process_resume_file(file):
    """Process uploaded resume file"""
    try:
        if not file:
            return None, "No file uploaded"
        
        # Create temp directory
        temp_dir = tempfile.mkdtemp()
        file_path = os.path.join(temp_dir, secure_filename(file.filename))
        file.save(file_path)
        
        # Parse resume
        if components and components['resume_parser']:
            resume_data = components['resume_parser'].parse_resume(file_path)
            
            # Clean up temp file
            os.remove(file_path)
            os.rmdir(temp_dir)
            
            return resume_data, None
        else:
            return None, "Resume parser not available"
            
    except Exception as e:
        logger.error(f"Error processing resume: {str(e)}")
        return None, str(e)

# Routes
@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')

@app.route('/resume_analysis')
def resume_analysis():
    """Resume analysis page"""
    return render_template('resume_analysis.html')

@app.route('/job_search')
def job_search():
    """Job search page"""
    return render_template('job_search.html')

@app.route('/interview_prep')
def interview_prep():
    """Interview preparation page"""
    return render_template('interview_prep.html')

@app.route('/career_chat')
def career_chat():
    """AI career chat page"""
    return render_template('career_chat.html')

@app.route('/saved_jobs')
def saved_jobs():
    """Saved jobs page"""
    jobs = load_saved_jobs()
    return render_template('saved_jobs.html', jobs=jobs)

# API Routes
@app.route('/api/upload_resume', methods=['POST'])
def upload_resume():
    """Upload and analyze resume"""
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Process resume
        resume_data, error = process_resume_file(file)
        if error:
            return jsonify({'error': error}), 400
        
        # Store in session
        session['resume_data'] = resume_data
        
        # Get AI analysis if available
        analysis = None
        if components and components['ai_client']:
            try:
                analysis = components['ai_client'].smart_resume_analysis(
                    resume_data.get('full_text', ''),
                    resume_data.get('type', 'general')
                )
            except Exception as e:
                logger.error(f"Error in AI analysis: {str(e)}")
        
        return jsonify({
            'success': True,
            'resume_data': resume_data,
            'analysis': analysis
        })
        
    except Exception as e:
        logger.error(f"Error uploading resume: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/search_jobs', methods=['POST'])
def search_jobs():
    """Search for jobs"""
    try:
        data = request.json
        keywords = data.get('keywords', '')
        location = data.get('location', '')
        job_type = data.get('job_type', '')
        experience_level = data.get('experience_level', '')
        
        # Get resume data from session
        resume_data = session.get('resume_data', {})
        
        # Search jobs
        jobs = []
        if components and components['job_search_agent']:
            try:
                jobs = components['job_search_agent'].search_jobs(
                    resume_data=resume_data,
                    keywords=keywords,
                    location=location,
                    platforms=['Indeed', 'LinkedIn', 'Glassdoor'],
                    count=10
                )
            except Exception as e:
                logger.error(f"Error searching jobs: {str(e)}")
        
        # Store in session
        session['search_results'] = jobs
        
        return jsonify({
            'success': True,
            'jobs': jobs,
            'total_count': len(jobs)
        })
        
    except Exception as e:
        logger.error(f"Error searching jobs: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze_job_match', methods=['POST'])
def analyze_job_match():
    """Analyze job match with resume"""
    try:
        data = request.json
        job_data = data.get('job_data', {})
        
        resume_data = session.get('resume_data', {})
        if not resume_data:
            return jsonify({'error': 'No resume data available'}), 400
        
        # Analyze match
        analysis = None
        if components and components['ai_client']:
            try:
                analysis = components['ai_client'].intelligent_job_matching(
                    resume_data=resume_data,
                    job_description=job_data.get('description', ''),
                    job_title=job_data.get('title', ''),
                    company_info=job_data.get('company', '')
                )
            except Exception as e:
                logger.error(f"Error in job matching: {str(e)}")
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
        
    except Exception as e:
        logger.error(f"Error analyzing job match: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate_interview_questions', methods=['POST'])
def generate_interview_questions():
    """Generate interview questions using Working EuriAI Client"""
    try:
        data = request.json
        job_title = data.get('job_title', 'General Position')
        company = data.get('company', 'the company')
        interview_type = data.get('interview_type', 'general')
        experience_level = data.get('experience_level', 'mid')
        num_questions = int(data.get('num_questions', 10))
        difficulty_level = data.get('difficulty_level', 'medium')
        job_description = data.get('job_description', '')
        
        logger.info(f"🎤 Generating {num_questions} {interview_type} questions for {job_title}")
        
        # Create detailed prompt for AI
        system_prompt = f"""You are an expert interview coach and hiring manager. Generate {num_questions} high-quality {interview_type} interview questions for a {experience_level} level {job_title} position at {company}.

REQUIREMENTS:
- Questions should be {difficulty_level} difficulty level
- Format as a JSON array of objects with: "question", "type", "difficulty", "expectedAnswerPoints", "tips"
- Make questions realistic and commonly asked in actual interviews
- Include follow-up question suggestions where appropriate
- Provide guidance on what interviewers look for in answers

Interview Type: {interview_type}
Experience Level: {experience_level}
Difficulty: {difficulty_level}

{"Job Description Context: " + job_description if job_description else ""}

Return ONLY the JSON array, no additional text."""

        user_prompt = f"Generate {num_questions} {interview_type} interview questions for {job_title} position ({experience_level} level, {difficulty_level} difficulty)"
        
        questions = None
        response_text = None
        
        # Priority 1: Use Working EuriAI Client
        if get_career_response_euriai:
            try:
                logger.info("🤖 Using Working EuriAI Client for interview questions")
                response_text = get_career_response_euriai(user_prompt, system_prompt)
                logger.info(f"✅ EuriAI interview response: {len(response_text)} chars")
                
                # Try to parse JSON from response
                import json
                try:
                    # Extract JSON if wrapped in markdown or other text
                    if '```json' in response_text:
                        json_start = response_text.find('```json') + 7
                        json_end = response_text.find('```', json_start)
                        json_text = response_text[json_start:json_end].strip()
                    elif '[' in response_text and ']' in response_text:
                        json_start = response_text.find('[')
                        json_end = response_text.rfind(']') + 1
                        json_text = response_text[json_start:json_end].strip()
                    else:
                        json_text = response_text
                    
                    questions = json.loads(json_text)
                    logger.info(f"✅ Successfully parsed {len(questions)} questions")
                    
                except (json.JSONDecodeError, ValueError) as e:
                    logger.warning(f"⚠️ JSON parsing failed, using formatted text response: {e}")
                    # Create structured format from text response
                    questions = create_questions_from_text(response_text, num_questions, interview_type, difficulty_level)
                    
            except Exception as e:
                logger.error(f"❌ Error with Working EuriAI for interviews: {str(e)}")
        
        # Priority 2: Direct Working EuriAI Client
        if not questions and components and components.get('ai_client'):
            try:
                logger.info("🔄 Trying direct Working EuriAI Client for interviews")
                response_text = components['ai_client'].generate_response(user_prompt)
                logger.info(f"✅ Direct EuriAI interview response: {len(response_text)} chars")
                
                # Parse the response
                questions = create_questions_from_text(response_text, num_questions, interview_type, difficulty_level)
                
            except Exception as e:
                logger.error(f"❌ Error with direct Working EuriAI for interviews: {str(e)}")
        
        # Priority 3: Fallback - Generate structured questions
        if not questions:
            logger.info("🎯 Using fallback interview question generation")
            questions = generate_fallback_questions(job_title, interview_type, experience_level, num_questions, difficulty_level, company)
        
        # Ensure proper structure
        if questions and len(questions) > 0:
            # Add metadata
            session['interview_data'] = {
                'job_title': job_title,
                'company': company,
                'interview_type': interview_type,
                'experience_level': experience_level,
                'difficulty_level': difficulty_level,
                'total_questions': len(questions),
                'generated_at': datetime.now().isoformat()
            }
            
            return jsonify({
                'success': True,
                'questions': questions,
                'metadata': {
                    'job_title': job_title,
                    'company': company,
                    'interview_type': interview_type,
                    'total_questions': len(questions),
                    'using_ai': bool(response_text)
                }
            })
        else:
            return jsonify({'error': 'Failed to generate questions'}), 500
            
    except Exception as e:
        logger.error(f"Error generating interview questions: {str(e)}")
        return jsonify({'error': str(e)}), 500

def create_questions_from_text(text_response, num_questions, interview_type, difficulty_level):
    """Create structured questions from AI text response"""
    questions = []
    lines = text_response.split('\n')
    current_question = ""
    
    for line in lines:
        line = line.strip()
        if line and (line.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.', 
                                     '11.', '12.', '13.', '14.', '15.', '16.', '17.', '18.', '19.', '20.')) 
                    or line.startswith('Q') or line.startswith('Question')):
            if current_question:
                questions.append({
                    'question': current_question.strip(),
                    'type': interview_type,
                    'difficulty': difficulty_level,
                    'expectedAnswerPoints': ['Demonstrate relevant experience', 'Show problem-solving skills', 'Highlight achievements'],
                    'tips': f'Focus on specific examples and quantifiable results for this {interview_type} question.'
                })
            # Clean the question text
            current_question = line.split('.', 1)[-1].split(':', 1)[-1].strip()
        elif current_question and line:
            current_question += " " + line
    
    # Add the last question
    if current_question:
        questions.append({
            'question': current_question.strip(),
            'type': interview_type,
            'difficulty': difficulty_level,
            'expectedAnswerPoints': ['Demonstrate relevant experience', 'Show problem-solving skills', 'Highlight achievements'],
            'tips': f'Focus on specific examples and quantifiable results for this {interview_type} question.'
        })
    
    # Ensure we have the right number of questions
    while len(questions) < num_questions and len(questions) < 20:
        questions.append({
            'question': f'Tell me about a challenging {interview_type.replace("_", " ")} situation you handled.',
            'type': interview_type,
            'difficulty': difficulty_level,
            'expectedAnswerPoints': ['Describe the situation clearly', 'Explain your approach', 'Highlight the positive outcome'],
            'tips': 'Use the STAR method: Situation, Task, Action, Result.'
        })
    
    return questions[:num_questions]

def generate_fallback_questions(job_title, interview_type, experience_level, num_questions, difficulty_level, company):
    """Generate fallback questions when AI is not available"""
    question_templates = {
        'technical': [
            f'Explain a technical challenge you faced in your {job_title} role and how you solved it.',
            f'How would you approach designing a system for {company}?',
            'Walk me through your problem-solving process for complex technical issues.',
            'What technologies do you think would be most beneficial for our team?',
            'Describe your experience with code reviews and testing methodologies.'
        ],
        'behavioral': [
            'Tell me about a time you had to work with a difficult team member.',
            'Describe a situation where you had to meet a tight deadline.',
            'Give me an example of when you had to learn something new quickly.',
            'Tell me about a time you failed and what you learned from it.',
            'Describe a situation where you had to influence others without authority.'
        ],
        'situational': [
            f'If you were hired for this {job_title} position, what would you do in your first 30 days?',
            'How would you handle a situation where you disagree with your manager?',
            'What would you do if you discovered a critical bug in production?',
            'How would you prioritize tasks when everything seems urgent?',
            'Describe how you would handle a dissatisfied client or stakeholder.'
        ],
        'general': [
            f'Why are you interested in this {job_title} position?',
            f'What do you know about {company} and why do you want to work here?',
            'What are your greatest strengths and weaknesses?',
            'Where do you see yourself in 5 years?',
            'Why are you leaving your current position?'
        ]
    }
    
    base_questions = question_templates.get(interview_type, question_templates['general'])
    questions = []
    
    for i in range(min(num_questions, len(base_questions))):
        questions.append({
            'question': base_questions[i],
            'type': interview_type,
            'difficulty': difficulty_level,
            'expectedAnswerPoints': [
                'Provide specific examples',
                'Demonstrate relevant skills',
                'Show problem-solving ability',
                'Highlight achievements'
            ],
            'tips': f'Answer this {interview_type} question with concrete examples and focus on results.'
        })
    
    return questions

@app.route('/api/download_interview_questions', methods=['POST'])
def download_interview_questions():
    """Download interview questions as PDF"""
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib import colors
        
        data = request.json
        questions = data.get('questions', [])
        metadata = data.get('metadata', {})
        
        if not questions:
            return jsonify({'error': 'No questions provided'}), 400
        
        # Create PDF file
        filename = f"interview_questions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(tempfile.gettempdir(), filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontSize=20,
            spaceAfter=30,
            textColor=colors.darkblue
        )
        
        subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            textColor=colors.darkgreen
        )
        
        question_style = ParagraphStyle(
            'QuestionStyle',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=8,
            leftIndent=20
        )
        
        tip_style = ParagraphStyle(
            'TipStyle',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.blue,
            leftIndent=40,
            spaceAfter=15
        )
        
        # Build PDF content
        story = []
        
        # Title
        story.append(Paragraph("Interview Preparation Questions", title_style))
        story.append(Spacer(1, 12))
        
        # Metadata
        job_title = metadata.get('job_title', 'General Position')
        company = metadata.get('company', 'Company')
        interview_type = metadata.get('interview_type', 'general')
        
        story.append(Paragraph(f"<b>Position:</b> {job_title}", styles['Normal']))
        story.append(Paragraph(f"<b>Company:</b> {company}", styles['Normal']))
        story.append(Paragraph(f"<b>Interview Type:</b> {interview_type.title()}", styles['Normal']))
        story.append(Paragraph(f"<b>Total Questions:</b> {len(questions)}", styles['Normal']))
        story.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Questions
        for i, q in enumerate(questions, 1):
            story.append(Paragraph(f"Question {i}: {q['question']}", subtitle_style))
            
            if q.get('expectedAnswerPoints'):
                story.append(Paragraph("<b>Key Points to Cover:</b>", styles['Normal']))
                for point in q['expectedAnswerPoints']:
                    story.append(Paragraph(f"• {point}", question_style))
            
            if q.get('tips'):
                story.append(Paragraph(f"<b>💡 Tip:</b> {q['tips']}", tip_style))
            
            story.append(Spacer(1, 15))
            
            # Add page break after every 3 questions to keep readable
            if i % 3 == 0 and i < len(questions):
                story.append(PageBreak())
        
        # Footer
        story.append(Spacer(1, 30))
        story.append(Paragraph("<i>Generated by AI Career Assistant - Good luck with your interview!</i>", 
                              ParagraphStyle('Footer', parent=styles['Normal'], fontSize=10, textColor=colors.grey)))
        
        # Build PDF
        doc.build(story)
        
        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype='application/pdf'
        )
        
    except ImportError:
        return jsonify({
            'error': 'PDF generation not available. Please install reportlab: pip install reportlab',
            'questions_text': '\n'.join([f"Q{i+1}: {q['question']}" for i, q in enumerate(questions)])
        }), 500
    except Exception as e:
        logger.error(f"Error generating PDF: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/career_chat', methods=['POST'])
def api_career_chat():
    """AI career chat API endpoint"""
    try:
        data = request.json
        message = data.get('message', '')
        
        if not message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Get chat history and context
        chat_history = session.get('chat_history', [])
        resume_data = session.get('resume_data', {})
        
        user_context = {
            'skills': resume_data.get('skills', []),
            'experience': resume_data.get('experience', ''),
            'selected_job': session.get('selected_job', {})
        }
        
        # Get AI response using WORKING EuriAI Client (CONFIRMED MODELS)
        response_text = None
        
        # Priority 1: Use Working EuriAI Client (uses only confirmed working models)
        if get_career_response_euriai:
            try:
                logger.info("🤖 Using Working EuriAI Client - CONFIRMED WORKING MODELS")
                system_prompt = "You are a professional career advisor. Provide practical, actionable, and personalized career guidance that helps users achieve their professional goals."
                response_text = get_career_response_euriai(message, system_prompt)
                logger.info(f"✅ EuriAI response: {len(response_text)} chars")
            except Exception as e:
                logger.error(f"❌ Error with Working EuriAI: {str(e)}")
        
        # Priority 2: Direct Working EuriAI Client
        if not response_text and components and components.get('ai_client'):
            try:
                logger.info("🔄 Trying direct Working EuriAI Client")
                response_text = components['ai_client'].generate_response(message)
                logger.info(f"✅ Direct EuriAI response: {len(response_text)} chars")
            except Exception as e:
                logger.error(f"❌ Error with direct Working EuriAI: {str(e)}")
        
        # Priority 3: Smart Career-Focused Fallback (still very professional)
        if not response_text:
            logger.info("🎯 Using enhanced career fallback response")
            user_lower = message.lower()
            
            if any(word in user_lower for word in ['hello', 'hi', 'hey', 'start']):
                response_text = """👋 **Welcome to your AI Career Assistant!**

I'm here to help accelerate your career success. I can provide expert guidance on:

🎯 **Strategic Career Planning** - Roadmaps, transitions, goal achievement
📝 **Professional Branding** - Resume optimization, LinkedIn enhancement  
💼 **Job Search Mastery** - Targeted applications, networking strategies
🎤 **Interview Excellence** - Preparation, confidence building, negotiation
📈 **Skill Development** - Learning paths, certifications, market insights

**What career challenge can I help you tackle today?**"""

            elif any(word in user_lower for word in ['roadmap', 'plan', 'career', 'direction', 'path']):
                response_text = """🗺️ **Your Strategic Career Roadmap**

## **🔍 Phase 1: Career Assessment (Week 1)**
- **Skills Inventory**: Technical + soft skills audit
- **Values Clarification**: What drives your satisfaction?
- **Market Position**: Where do you stand competitively?
- **Goal Definition**: Short-term (6mo) + long-term (2-5yr) objectives

## **🎯 Phase 2: Strategic Positioning (Weeks 2-3)**
- **Industry Analysis**: Growth sectors + emerging opportunities
- **Role Research**: Target positions + qualification gaps
- **Competitive Analysis**: What sets you apart?
- **Brand Development**: Your unique value proposition

## **🚀 Phase 3: Skill Enhancement (Months 2-3)**
- **Gap Analysis**: Critical skills to develop
- **Learning Strategy**: Courses, certifications, hands-on projects
- **Portfolio Building**: Demonstrate your capabilities
- **Network Expansion**: Strategic relationship building

## **💼 Phase 4: Market Entry (Month 4+)**
- **Application Strategy**: Quality-focused targeting
- **Personal Branding**: LinkedIn optimization, thought leadership
- **Interview Preparation**: Technical + behavioral excellence
- **Negotiation Strategy**: Total compensation optimization

**Which phase resonates most with your current situation?**"""

            else:
                response_text = """🌟 **Your AI Career Success Partner**

I'm designed specifically to accelerate professional growth and career advancement. Here's how I can help:

## **📊 Career Strategy & Planning**
- Personalized career roadmaps based on your goals
- Industry insights and market trend analysis  
- Career transition strategies and timing advice
- Professional goal setting and milestone tracking

## **🎯 Job Search Optimization**
- ATS-optimized resume writing and formatting
- LinkedIn profile enhancement for visibility
- Strategic job targeting and application strategies
- Networking approaches and relationship building

## **💪 Interview & Negotiation Mastery**
- STAR method coaching for behavioral questions
- Technical interview preparation by industry
- Salary negotiation tactics and market research
- Confidence building and performance optimization

## **📈 Professional Development**
- Skill gap analysis and development planning
- Certification recommendations by career path
- Leadership development strategies
- Performance improvement frameworks

## **🔥 Getting Maximum Value**
Be specific about your situation for personalized advice:
- "I'm a software engineer looking to transition to management"
- "Help me negotiate a 20% salary increase"  
- "I need to prepare for interviews at tech companies"

**What specific career goal can I help you achieve today?**"""
        
        # Update chat history - keep it smaller to avoid cookie size issues
        chat_history.append({'role': 'user', 'content': message})
        if response_text:
            # Store only essential info to reduce cookie size
            assistant_response = response_text
            if len(assistant_response) > 500:  # Truncate long responses in session
                assistant_response = assistant_response[:500] + "..."
            chat_history.append({'role': 'assistant', 'content': assistant_response})
        
        # Keep only last 10 messages to reduce session size
        session['chat_history'] = chat_history[-10:]
        
        return jsonify({
            'success': True,
            'response': response_text
        })
        
    except Exception as e:
        logger.error(f"Error in career chat: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/save_job', methods=['POST'])
def save_job():
    """Save job to local storage"""
    try:
        data = request.json
        job_data = data.get('job_data', {})
        
        job_id = save_job_locally(job_data)
        if job_id:
            return jsonify({
                'success': True,
                'job_id': job_id,
                'message': 'Job saved successfully'
            })
        else:
            return jsonify({'error': 'Failed to save job'}), 500
            
    except Exception as e:
        logger.error(f"Error saving job: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/get_saved_jobs')
def get_saved_jobs():
    """Get all saved jobs"""
    try:
        jobs = load_saved_jobs()
        return jsonify({
            'success': True,
            'jobs': jobs,
            'total_count': len(jobs)
        })
    except Exception as e:
        logger.error(f"Error getting saved jobs: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/update_job_status', methods=['POST'])
def update_job_status():
    """Update job application status"""
    try:
        data = request.json
        job_id = data.get('job_id')
        status = data.get('status')
        
        if not job_id:
            return jsonify({'error': 'Job ID is required'}), 400
        
        # Load and update job
        jobs_dir = os.path.join(os.path.dirname(__file__), 'saved_jobs')
        job_file = os.path.join(jobs_dir, f"{job_id}.json")
        
        if not os.path.exists(job_file):
            return jsonify({'error': 'Job not found'}), 404
        
        with open(job_file, 'r') as f:
            job_data = json.load(f)
        
        # Update job data
        job_data['status'] = status
        job_data['application_date'] = data.get('application_date')
        job_data['interview_date'] = data.get('interview_date')
        job_data['notes'] = data.get('notes', '')
        job_data['updated_at'] = datetime.now().isoformat()
        
        # Save updated job
        with open(job_file, 'w') as f:
            json.dump(job_data, f, indent=2)
        
        return jsonify({
            'success': True,
            'message': 'Job status updated successfully'
        })
        
    except Exception as e:
        logger.error(f"Error updating job status: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/delete_saved_job', methods=['POST'])
def delete_saved_job():
    """Delete a saved job"""
    try:
        data = request.json
        job_id = data.get('job_id')
        
        if not job_id:
            return jsonify({'error': 'Job ID is required'}), 400
        
        jobs_dir = os.path.join(os.path.dirname(__file__), 'saved_jobs')
        job_file = os.path.join(jobs_dir, f"{job_id}.json")
        
        if os.path.exists(job_file):
            os.remove(job_file)
            return jsonify({
                'success': True,
                'message': 'Job deleted successfully'
            })
        else:
            return jsonify({'error': 'Job not found'}), 404
            
    except Exception as e:
        logger.error(f"Error deleting saved job: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/system_status')
def system_status():
    """Get system status"""
    try:
        status = {
            'ai_client': components is not None and 'ai_client' in components,
            'job_search_agent': components is not None and 'job_search_agent' in components,
            'interview_agent': components is not None and 'interview_agent' in components,
            'resume_parser': components is not None and 'resume_parser' in components,
            'resume_loaded': 'resume_data' in session,
            'jobs_found': len(session.get('search_results', [])),
            'saved_jobs_count': len(load_saved_jobs())
        }
        
        return jsonify({
            'success': True,
            'status': status
        })
        
    except Exception as e:
        logger.error(f"Error getting system status: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate_interview_results', methods=['POST'])
def generate_interview_results():
    """Generate interview results and feedback"""
    try:
        data = request.json
        job_description = data.get('job_description', '')
        question_type = data.get('question_type', 'behavioral')
        
        if not job_description:
            return jsonify({'error': 'Job description is required'}), 400
        
        # Generate interview questions
        if components and components['ai_client']:
            try:
                result = components['ai_client'].generate_interview_questions(
                    job_title=job_description,  # Use as job title
                    category=question_type,
                    count=5
                )
                
                return jsonify({
                    'success': True,
                    'questions': result.get('questions', []),
                    'total_questions': result.get('total_questions', 0),
                    'question_type': result.get('question_type', question_type),
                    'model_used': result.get('model_used', 'fallback'),
                    'timestamp': result.get('timestamp', datetime.now().isoformat())
                })
                
            except Exception as e:
                logger.error(f"Error generating interview questions: {str(e)}")
                return jsonify({'error': str(e)}), 500
        else:
            return jsonify({'error': 'AI client not available'}), 503
            
    except Exception as e:
        logger.error(f"Error in generate_interview_results: {str(e)}")
        return jsonify({'error': str(e)}), 500

# ============================================================================
# ATS RESUME ANALYSIS ENDPOINTS
# ============================================================================

@app.route('/api/analyze_ats_score', methods=['POST'])
def analyze_ats_score():
    """
    Comprehensive ATS analysis of resume with optional job description matching
    Returns detailed ATS score and recommendations
    """
    try:
        if not ATSAnalyzer:
            return jsonify({'error': 'ATS Analyzer not available'}), 503
        
        data = request.json
        resume_text = data.get('resume_text', '')
        job_description = data.get('job_description', '')
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        # Initialize ATS analyzer
        analyzer = ATSAnalyzer()
        
        # Perform comprehensive analysis
        analysis_results = analyzer.analyze_resume(resume_text, job_description)
        
        # Add user-friendly summary
        ats_score = analysis_results['ats_score']
        
        # Generate score interpretation
        if ats_score >= 90:
            score_interpretation = "Excellent! Your resume is highly optimized for ATS systems."
            priority_level = "low"
        elif ats_score >= 80:
            score_interpretation = "Good! Your resume should pass most ATS systems with minor improvements."
            priority_level = "medium"
        elif ats_score >= 60:
            score_interpretation = "Fair. Your resume needs optimization to improve ATS compatibility."
            priority_level = "high"
        else:
            score_interpretation = "Poor. Significant improvements needed for ATS compatibility."
            priority_level = "critical"
        
        # Add interpretation to results
        analysis_results['score_interpretation'] = score_interpretation
        analysis_results['priority_level'] = priority_level
        analysis_results['next_steps'] = _get_next_steps(ats_score, analysis_results)
        
        logger.info(f"ATS analysis completed - Score: {ats_score}, Time: {analysis_results['analysis_time_seconds']}s")
        
        return jsonify({
            'success': True,
            'analysis': analysis_results
        })
        
    except Exception as e:
        logger.error(f"Error in ATS analysis: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'ATS analysis failed: {str(e)}'
        }), 500

@app.route('/api/optimize_resume', methods=['POST'])
def optimize_resume():
    """
    Generate optimized resume based on ATS analysis and job description
    Returns detailed optimization plan and improved resume template
    """
    try:
        if not ATSAnalyzer or not ResumeTemplateGenerator:
            return jsonify({'error': 'Resume optimization tools not available'}), 503
        
        data = request.json
        resume_text = data.get('resume_text', '')
        job_description = data.get('job_description', '')
        target_score = data.get('target_score', 90)
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        if not job_description:
            return jsonify({'error': 'Job description is required for optimization'}), 400
        
        # Initialize tools
        analyzer = ATSAnalyzer()
        template_generator = ResumeTemplateGenerator()
        
        # Perform optimization
        optimization_results = analyzer.optimize_resume_for_job(
            resume_text, job_description, target_score
        )
        
        # Generate user data structure from resume
        user_data = _extract_user_data_from_resume(resume_text)
        
        # Determine target role from job description
        target_role = _determine_target_role(job_description)
        
        # Generate optimized resume template
        optimized_resume = template_generator.generate_optimized_resume(
            user_data, job_description, target_role
        )
        
        # Combine results
        complete_optimization = {
            'optimization_analysis': optimization_results,
            'optimized_resume_template': optimized_resume,
            'improvement_summary': {
                'current_score': optimization_results.get('current_score', 0),
                'target_score': target_score,
                'estimated_new_score': optimization_results.get('estimated_new_score', 0),
                'improvement_potential': optimization_results.get('score_improvement_potential', 0),
                'implementation_time': optimization_results.get('implementation_time', 'Unknown'),
                'success_probability': optimization_results['optimization_plan'].get('success_probability', 75) if optimization_results.get('optimization_plan') else 75
            }
        }
        
        logger.info(f"Resume optimization completed - Target score: {target_score}")
        
        return jsonify({
            'success': True,
            'optimization': complete_optimization
        })
        
    except Exception as e:
        logger.error(f"Error in resume optimization: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Resume optimization failed: {str(e)}'
        }), 500

@app.route('/api/analyze_pdf_resume', methods=['POST'])
def analyze_pdf_resume():
    """Analyze uploaded PDF resume for ATS compatibility"""
    
    try:
        # Check if PDF processor is available
        if not PDFResumeProcessor:
            return jsonify({
                'success': False, 
                'error': 'PDF processing not available'
            }), 500
        
        # Check if file was uploaded
        if 'resume_pdf' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No PDF file uploaded'
            }), 400
        
        pdf_file = request.files['resume_pdf']
        
        if pdf_file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        # Get optional job description
        job_description = request.form.get('job_description', '')
        analysis_type = request.form.get('analysis_type', 'full')  # 'quick' or 'full'
        
        # Initialize processors
        pdf_processor = PDFResumeProcessor()
        analyzer = ATSAnalyzer()
        
        # Extract text from PDF
        resume_text, pdf_metadata = pdf_processor.extract_text_from_pdf(pdf_file)
        
        # Perform ATS analysis
        if analysis_type == 'quick':
            analysis_result = analyzer.quick_ats_check(resume_text)
        else:
            analysis_result = analyzer.analyze_resume(resume_text, job_description if job_description else None)
        
        # Combine results
        result = {
            'success': True,
            'pdf_metadata': pdf_metadata,
            'extracted_text_preview': resume_text[:500] + "..." if len(resume_text) > 500 else resume_text,
            'analysis_result': analysis_result,
            'requires_optimization': analysis_result.get('ats_score', analysis_result.get('score', 0)) < 90,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(result)
        
    except Exception as e:
        app.logger.error(f"PDF analysis error: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Analysis failed: {str(e)}'
        }), 500

@app.route('/api/optimize_pdf_resume', methods=['POST'])
def optimize_pdf_resume():
    """Generate optimized PDF resume with 90+ ATS score"""
    
    try:
        # Check if processors are available
        if not all([PDFResumeProcessor, ResumeTemplateGenerator, ATSAnalyzer]):
            return jsonify({
                'success': False,
                'error': 'Required processors not available'
            }), 500
        
        # Check if file was uploaded
        if 'resume_pdf' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No PDF file uploaded'
            }), 400
        
        pdf_file = request.files['resume_pdf']
        job_description = request.form.get('job_description', '')
        target_role = request.form.get('target_role', 'software_engineer')
        
        # User data for optimization
        user_data = {
            'name': request.form.get('name', 'Your Name'),
            'email': request.form.get('email', 'your.email@example.com'),
            'phone': request.form.get('phone', '(555) 123-4567'),
            'location': request.form.get('location', 'City, State'),
            'linkedin': request.form.get('linkedin', ''),
            'experience_years': int(request.form.get('experience_years', 5)),
            'current_role': request.form.get('current_role', 'Professional'),
            'skills': request.form.get('skills', '').split(',') if request.form.get('skills') else []
        }
        
        # Initialize processors
        pdf_processor = PDFResumeProcessor()
        template_generator = ResumeTemplateGenerator()
        analyzer = ATSAnalyzer()
        
        # Extract text from original PDF
        original_text, pdf_metadata = pdf_processor.extract_text_from_pdf(pdf_file)
        
        # Analyze original resume
        original_analysis = analyzer.analyze_resume(original_text, job_description if job_description else None)
        original_score = original_analysis['ats_score']
        
        # Generate optimized resume template
        optimized_template = template_generator.generate_optimized_resume(
            user_data, 
            job_description if job_description else "Professional role requiring relevant skills and experience",
            target_role
        )
        
        # Prepare data for PDF generation
        pdf_data = {
            'name': user_data['name'],
            'professional_title': user_data['current_role'],
            'phone': user_data['phone'],
            'email': user_data['email'],
            'location': user_data['location'],
            'linkedin': user_data['linkedin'],
            'professional_summary': optimized_template['professional_summary'],
            'experience': optimized_template['experience'],
            'skills': optimized_template['skills'],
            'education': optimized_template['education'],
            'additional_sections': optimized_template['additional_sections']
        }
        
        # Generate optimized PDF
        output_filename = f"optimized_resume_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        optimized_pdf_path = pdf_processor.generate_optimized_pdf(pdf_data, output_filename)
        
        # Analyze optimized resume (simulate by analyzing the template text)
        optimized_text = f"{optimized_template['professional_summary']}\n{optimized_template['experience']}\n{optimized_template['skills']}\n{optimized_template['education']}"
        optimized_analysis = analyzer.analyze_resume(optimized_text, job_description if job_description else None)
        optimized_score = optimized_analysis['ats_score']
        
        result = {
            'success': True,
            'original_score': original_score,
            'optimized_score': optimized_score,
            'score_improvement': optimized_score - original_score,
            'pdf_filename': output_filename,
            'pdf_path': optimized_pdf_path,
            'target_achieved': optimized_score >= 90,
            'optimization_details': {
                'keywords_integrated': len(optimized_template.get('keyword_integration', [])),
                'template_type': target_role,
                'ats_optimization_score': optimized_template.get('ats_optimization_score', 95)
            },
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(result)
        
    except Exception as e:
        app.logger.error(f"PDF optimization error: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Optimization failed: {str(e)}'
        }), 500

@app.route('/api/download_optimized_pdf/<filename>')
def download_optimized_pdf(filename):
    """Download generated optimized PDF"""
    
    try:
        # Security check - only allow files from generated_resumes directory
        if not filename.endswith('.pdf'):
            return jsonify({'error': 'Invalid file format'}), 400
        
        pdf_processor = PDFResumeProcessor()
        pdf_path = os.path.join(pdf_processor.output_dir, filename)
        
        if not os.path.exists(pdf_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(
            pdf_path,
            as_attachment=True,
            download_name=f"optimized_resume_{datetime.now().strftime('%Y%m%d')}.pdf",
            mimetype='application/pdf'
        )
        
    except Exception as e:
        app.logger.error(f"PDF download error: {str(e)}")
        return jsonify({'error': 'Download failed'}), 500

@app.route('/api/quick_ats_check', methods=['POST'])
def quick_ats_check():
    """
    Quick ATS compatibility check - faster analysis for immediate feedback
    """
    try:
        if not ATSAnalyzer:
            return jsonify({'error': 'ATS Analyzer not available'}), 503
        
        data = request.json
        resume_text = data.get('resume_text', '')
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        analyzer = ATSAnalyzer()
        
        # Perform quick analysis (basic components only)
        basic_analysis = analyzer._analyze_basic_structure(resume_text)
        format_analysis = analyzer._analyze_format_compatibility(resume_text)
        
        # Calculate quick score
        quick_score = round((basic_analysis['structure_score'] + format_analysis['format_score']) / 2)
        
        # Quick recommendations
        issues = []
        if basic_analysis['missing_sections']:
            issues.extend([f"Missing {section} section" for section in basic_analysis['missing_sections']])
        if format_analysis['format_issues']:
            issues.extend(format_analysis['format_issues'][:3])  # Top 3 issues
        
        quick_recommendations = issues[:5] if issues else ["Resume structure looks good!"]
        
        return jsonify({
            'success': True,
            'quick_score': quick_score,
            'recommendations': quick_recommendations,
            'requires_full_analysis': quick_score < 70,
            'analysis_time': 'Under 1 second'
        })
        
    except Exception as e:
        logger.error(f"Error in quick ATS check: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Quick ATS check failed: {str(e)}'
        }), 500

@app.route('/resume_analysis')
def resume_analysis_page():
    """Render the resume analysis page"""
    return render_template('resume_analysis.html')

# Helper functions for ATS analysis
def _get_next_steps(ats_score: int, analysis_results: dict) -> list:
    """Generate actionable next steps based on ATS analysis"""
    next_steps = []
    
    if ats_score < 80:
        # Critical improvements needed
        critical_issues = analysis_results.get('recommendations', {}).get('critical_issues', [])
        if critical_issues:
            next_steps.append({
                'step': 'Fix Critical Issues',
                'priority': 'high',
                'actions': critical_issues[:3],
                'estimated_time': '30-60 minutes'
            })
        
        # Add missing keywords
        missing_keywords = analysis_results.get('keyword_analysis', {}).get('missing_jd_keywords', [])
        if missing_keywords:
            next_steps.append({
                'step': 'Add Missing Keywords',
                'priority': 'high',
                'actions': [f"Include '{keyword}' in relevant sections" for keyword in missing_keywords[:5]],
                'estimated_time': '15-30 minutes'
            })
    
    # Always suggest optimization if job description provided
    if analysis_results.get('job_match_analysis'):
        match_percentage = analysis_results['job_match_analysis'].get('match_percentage', 0)
        if match_percentage < 80:
            next_steps.append({
                'step': 'Optimize for Job Description',
                'priority': 'medium',
                'actions': ['Use our resume optimization tool with the job description'],
                'estimated_time': '45-90 minutes'
            })
    
    # Content improvements
    content_score = analysis_results.get('content_analysis', {}).get('content_score', 0)
    if content_score < 70:
        next_steps.append({
            'step': 'Improve Content Quality',
            'priority': 'medium',
            'actions': ['Add quantifiable achievements', 'Use stronger action verbs', 'Optimize resume length'],
            'estimated_time': '30-45 minutes'
        })
    
    return next_steps[:4]  # Return top 4 next steps

def _extract_user_data_from_resume(resume_text: str) -> dict:
    """Extract user data from resume text for template generation"""
    import re
    
    # Extract email
    email_match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text)
    email = email_match.group() if email_match else ''
    
    # Extract phone
    phone_match = re.search(r'(\+\d{1,2}\s)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}', resume_text)
    phone = phone_match.group() if phone_match else ''
    
    # Estimate experience level based on content
    years_matches = re.findall(r'(\d+)\+?\s*years?', resume_text.lower())
    max_years = max([int(y) for y in years_matches] + [0])
    
    if max_years >= 7:
        experience_level = 'senior_role'
    elif max_years >= 3:
        experience_level = 'mid_level'
    else:
        experience_level = 'entry_level'
    
    return {
        'email': email,
        'phone': phone,
        'experience_level': experience_level,
        'years_experience': max_years,
        'has_projects': 'project' in resume_text.lower(),
        'has_leadership': any(word in resume_text.lower() for word in ['led', 'managed', 'supervised', 'directed']),
        'skill_focus': 'technical_comprehensive'  # Default
    }

def _determine_target_role(job_description: str) -> str:
    """Determine target role from job description"""
    jd_lower = job_description.lower()
    
    if any(word in jd_lower for word in ['software engineer', 'developer', 'programmer']):
        return 'software_engineer'
    elif any(word in jd_lower for word in ['data scientist', 'machine learning', 'data analyst']):
        return 'data_scientist'
    elif any(word in jd_lower for word in ['product manager', 'product owner']):
        return 'product_manager'
    elif any(word in jd_lower for word in ['marketing manager', 'marketing specialist']):
        return 'marketing_manager'
    else:
        return 'software_engineer'  # Default

@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', error_code=404, error_message="Page not found"), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', error_code=500, error_message="Internal server error"), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

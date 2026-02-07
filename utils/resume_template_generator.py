# Professional Resume Templates for ATS Optimization
# High-scoring resume templates optimized for different industries and roles

class ResumeTemplateGenerator:
    """
    Generate ATS-optimized resume templates based on job requirements
    Templates are designed to achieve 90+ ATS scores
    """
    
    def __init__(self):
        """Initialize with industry-specific templates"""
        
        self.base_template = {
            'header': self._get_header_template(),
            'professional_summary': self._get_summary_templates(),
            'experience': self._get_experience_templates(),
            'skills': self._get_skills_templates(),
            'education': self._get_education_template(),
            'additional_sections': self._get_additional_templates(),
            'formatting_rules': self._get_formatting_rules()
        }
    
    def generate_optimized_resume(self, user_data: dict, job_description: str, 
                                target_role: str) -> dict:
        """
        Generate a complete ATS-optimized resume
        
        Args:
            user_data: User's professional information
            job_description: Target job description
            target_role: Specific role (e.g., 'software_engineer', 'data_scientist')
            
        Returns:
            Complete resume with 90+ ATS score potential
        """
        
        # Extract keywords from job description
        jd_keywords = self._extract_jd_keywords(job_description)
        
        # Select appropriate template based on role
        template = self._select_role_template(target_role)
        
        # Customize template with user data and keywords
        customized_resume = {
            'header': self._customize_header(user_data),
            'professional_summary': self._customize_summary(user_data, jd_keywords, target_role),
            'experience': self._customize_experience(user_data, jd_keywords),
            'skills': self._customize_skills(user_data, jd_keywords),
            'education': self._customize_education(user_data),
            'additional_sections': self._customize_additional(user_data, jd_keywords),
            'ats_optimization_score': 95,  # Target score
            'keyword_integration': jd_keywords[:15],
            'formatting_guidelines': template['formatting_rules']
        }
        
        return customized_resume
    
    def _get_header_template(self) -> dict:
        """ATS-optimized header template"""
        return {
            'format': """[FULL NAME]
[Professional Title - Match Job Description]
[Phone] | [Email] | [City, State] | [LinkedIn] | [Portfolio/GitHub]

PROFESSIONAL CONTACT INFORMATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
            'guidelines': [
                "Use your full legal name consistently",
                "Professional title should match target job title",
                "Include phone number in standard format",
                "Use professional email address",
                "Add city and state for location filtering",
                "Include LinkedIn profile URL",
                "Add portfolio/GitHub if relevant to role"
            ],
            'ats_optimizations': [
                "Plain text format only",
                "No images, logos, or graphics",
                "Standard phone number format",
                "Avoid special characters in email",
                "Use standard separators (| or •)"
            ]
        }
    
    def _get_summary_templates(self) -> dict:
        """Professional summary templates by role"""
        return {
            'software_engineer': """PROFESSIONAL SUMMARY

Results-driven Software Engineer with [X] years of experience developing scalable applications using [primary programming languages]. Proven expertise in [key technologies from JD] with a track record of delivering high-quality solutions that improve system performance by [X]% and reduce operational costs by $[X]. Strong background in [relevant frameworks/tools] and demonstrated ability to lead cross-functional teams in agile environments.

CORE COMPETENCIES
• Full-stack development with [specific technologies]
• [Methodology] implementation and optimization  
• [Domain expertise relevant to job]
• Team leadership and mentoring experience""",
            
            'data_scientist': """PROFESSIONAL SUMMARY

Analytical Data Scientist with [X] years of experience leveraging machine learning and statistical analysis to drive business insights. Expertise in [ML frameworks/tools from JD] with proven ability to increase revenue by [X]% through predictive modeling and data-driven recommendations. Strong background in [specific domains] and experience managing end-to-end data science projects.

CORE COMPETENCIES
• Machine Learning & Statistical Modeling
• [Programming languages from JD]
• [Big Data technologies from JD]  
• Business Intelligence and Data Visualization""",
            
            'product_manager': """PROFESSIONAL SUMMARY

Strategic Product Manager with [X] years of experience launching successful products that generate $[X]M+ in revenue. Proven expertise in [PM methodologies from JD] with demonstrated ability to increase user engagement by [X]% and reduce time-to-market by [X] months. Strong background in [relevant industries] and cross-functional team leadership.

CORE COMPETENCIES
• Product Strategy & Roadmap Development
• [Specific tools/platforms from JD]
• User Experience Research & Analytics
• Agile Development & Stakeholder Management""",
            
            'marketing_manager': """PROFESSIONAL SUMMARY

Results-oriented Marketing Manager with [X] years of experience driving brand growth and customer acquisition. Expertise in [marketing channels/tools from JD] with proven track record of increasing lead generation by [X]% and improving conversion rates by [X]%. Strong background in [specific marketing domains] and data-driven campaign optimization.

CORE COMPETENCIES
• Digital Marketing Strategy & Campaign Management
• [Marketing automation tools from JD]
• Analytics & Performance Optimization
• Brand Development & Customer Acquisition"""
        }
    
    def _get_experience_templates(self) -> dict:
        """Experience section templates with quantifiable achievements"""
        return {
            'senior_role': """PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name] | [Location] | [MM/YYYY] - [MM/YYYY]
• Led development of [specific project] using [technologies from JD], resulting in [X]% improvement in [relevant metric]
• Implemented [process/system] that reduced [operational metric] by [X]% and saved $[X]K annually
• Managed cross-functional team of [X] professionals to deliver [specific outcome] ahead of schedule
• Architected and deployed [technical solution] serving [X]+ users with 99.9% uptime
• Mentored [X] junior developers, resulting in [X]% improvement in team productivity

[Previous Job Title] | [Company Name] | [Location] | [MM/YYYY] - [MM/YYYY]
• Developed [specific solution] using [relevant technologies] that increased [business metric] by [X]%
• Collaborated with [stakeholders] to define requirements for [project type] resulting in [outcome]
• Optimized [system/process] reducing [metric] by [X]% and improving [performance indicator]
• Delivered [X] projects on time and under budget, managing resources worth $[X]K""",
            
            'mid_level': """PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name] | [Location] | [MM/YYYY] - [MM/YYYY]
• Contributed to [project type] using [technologies from JD] that improved [metric] by [X]%
• Collaborated with [team size] team members to deliver [specific deliverable] within [timeframe]
• Implemented [specific solution] resulting in [X]% reduction in [relevant metric]
• Supported [process/system] handling [volume] with [X]% accuracy rate
• Participated in [methodology] development process, contributing to [X] successful releases

[Previous Job Title] | [Company Name] | [Location] | [MM/YYYY] - [MM/YYYY]
• Assisted in development of [project] using [relevant tools/technologies]
• Performed [specific tasks] that contributed to [X]% improvement in [business metric]
• Maintained [system/process] with [X]% uptime and [performance metric]
• Supported team in achieving [specific goal] through [your contribution]""",
            
            'entry_level': """PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name] | [Location] | [MM/YYYY] - [MM/YYYY]
• Developed [project/feature] using [technologies from JD] as part of [larger initiative]
• Collaborated with senior team members to implement [solution] improving [metric] by [X]%
• Learned and applied [specific technologies/methodologies] to contribute to team objectives
• Maintained [system/code] with high quality standards and [X]% bug-free rate
• Participated in [process] contributing to successful delivery of [X] projects

RELEVANT PROJECTS & INTERNSHIPS

[Project/Internship Title] | [Organization] | [MM/YYYY] - [MM/YYYY]
• Built [specific project] using [technologies] demonstrating proficiency in [skills from JD]
• Achieved [specific outcome/metric] through application of [relevant concepts]
• Collaborated with [team/mentor] to learn [industry-relevant skills]"""
        }
    
    def _get_skills_templates(self) -> dict:
        """Skills section templates optimized for ATS parsing"""
        return {
            'technical_comprehensive': """TECHNICAL SKILLS

Programming Languages: [Languages from JD in order of relevance]
Frameworks & Libraries: [Frameworks mentioned in job description]
Databases & Storage: [Database technologies from JD]
Cloud Platforms: [Cloud services from job requirements]
DevOps & Tools: [Development and deployment tools]
Operating Systems: [OS mentioned in job description]

PROFESSIONAL COMPETENCIES

• [Soft skill 1 from job description] with proven track record
• [Soft skill 2 from JD] demonstrated through [specific context]
• [Domain expertise] in [industry/field from job posting]
• [Methodology/Framework] implementation and optimization
• Cross-functional collaboration and stakeholder management
• Technical documentation and knowledge transfer""",
            
            'business_focused': """CORE COMPETENCIES

Strategic Planning: [Specific areas from job description]
Analytics & Reporting: [Tools and platforms from JD]
Project Management: [Methodologies mentioned in job posting]
Leadership & Team Development: [Specific leadership requirements]
Communication: [Communication tools and contexts from JD]
Industry Knowledge: [Domain expertise relevant to role]

TECHNICAL PROFICIENCIES

• [Business software from job description]
• [Analytics tools mentioned in JD]
• [Collaboration platforms from job requirements]
• [Industry-specific software/tools]
• Data analysis and visualization tools
• Customer relationship management systems""",
            
            'hybrid_technical': """TECHNICAL EXPERTISE

Core Technologies: [Primary technical skills from JD]
Development Tools: [IDEs, version control, etc. from job description]
Data & Analytics: [Data-related tools from job requirements]
Cloud & Infrastructure: [Cloud platforms from JD]
Methodologies: [Development/business methodologies from job posting]

BUSINESS ACUMEN

• [Business skill 1 from job description]
• [Business skill 2 from JD with context]
• [Industry knowledge from job requirements]
• [Project management capability from JD]
• Customer focus and user experience design
• Strategic thinking and problem-solving"""
        }
    
    def _get_education_template(self) -> dict:
        """Education section template"""
        return {
            'format': """EDUCATION

[Degree Type] in [Field of Study] | [University Name] | [Graduation Year]
Relevant Coursework: [Courses related to job description keywords]
Academic Projects: [Projects demonstrating skills from job requirements]
Honors & Awards: [Academic achievements if relevant and recent]

CERTIFICATIONS & PROFESSIONAL DEVELOPMENT

• [Certification Name] | [Issuing Organization] | [Year] | [Expiration if applicable]
• [Professional License] | [Licensing Body] | [Valid Through Date]
• [Relevant Training] | [Provider] | [Completion Date]

CONTINUOUS LEARNING

• [Recent course/training relevant to job description]
• [Industry conference attendance or speaking engagement]
• [Professional association membership]""",
            'guidelines': [
                "List education in reverse chronological order",
                "Include relevant coursework for entry-level or career-change positions",
                "Highlight academic projects that demonstrate job-relevant skills",
                "Add certifications that match job requirements exactly",
                "Include professional development showing continuous learning",
                "Only include GPA if 3.5+ and recent graduate",
                "Use exact certification names as they appear officially"
            ]
        }
    
    def _get_additional_templates(self) -> dict:
        """Additional resume sections for competitive advantage"""
        return {
            'projects': """PROFESSIONAL PROJECTS

[Project Name] | [Technologies Used] | [Completion Date] | [Project Link]
• [Brief description highlighting impact and technologies from job description]
• Achieved [specific metric/outcome] using [relevant technology/approach]
• Collaborated with [team size/type] to deliver [specific deliverable]
• Technologies: [List technologies that match job requirements]

[Second Project] | [Technologies] | [Date] | [Link]
• [Impact-focused description with quantifiable results]
• Demonstrates expertise in [skills from job description]
• [Specific achievement or learning outcome]""",
            
            'leadership': """LEADERSHIP & ACHIEVEMENTS

Professional Leadership
• Led [specific initiative] resulting in [quantifiable outcome]
• Mentored [number] professionals in [relevant skills/technologies]
• Spearheaded [project/process] that improved [metric] by [percentage]

Industry Recognition
• [Award/Recognition] for [achievement related to job field]
• [Speaking engagement] at [industry event] on [relevant topic]
• [Publication/Article] in [industry publication] about [relevant subject]""",
            
            'volunteer': """VOLUNTEER EXPERIENCE & COMMUNITY INVOLVEMENT

[Volunteer Role] | [Organization] | [Dates]
• [Description emphasizing transferable skills relevant to job]
• Developed [skills from job description] through [specific activities]
• Led [initiative] impacting [number] people/organizations

[Community Involvement] | [Organization] | [Dates]
• [Role demonstrating leadership or relevant skills]
• [Achievement or contribution relevant to professional goals]"""
        }
    
    def _get_formatting_rules(self) -> dict:
        """Comprehensive ATS formatting guidelines"""
        return {
            'file_format': [
                "Save as .docx (primary) and .pdf (backup)",
                "Use standard fonts: Arial, Calibri, Times New Roman",
                "Font size: 10-12pt body, 14-16pt headers",
                "Margins: 0.5-1 inch on all sides"
            ],
            'structure': [
                "Use clear section headers in ALL CAPS",
                "Maintain consistent formatting throughout",
                "Use bullet points (• or -) not fancy symbols",
                "Left-align all text (no center or right alignment)",
                "Single line spacing with space between sections"
            ],
            'content_guidelines': [
                "Use exact keywords from job description",
                "Include industry-standard terminology",
                "Quantify achievements with specific numbers",
                "Use action verbs to start bullet points",
                "Avoid tables, text boxes, headers/footers",
                "No images, graphics, or fancy formatting"
            ],
            'keyword_density': [
                "Maintain 2-3% keyword density",
                "Use keywords naturally in context",
                "Include both acronyms and full terms",
                "Place important keywords in first paragraph",
                "Repeat key terms 2-3 times throughout resume"
            ]
        }
    
    def _select_role_template(self, target_role: str) -> dict:
        """Select appropriate template based on target role"""
        
        role_mappings = {
            'software_engineer': {
                'summary': 'software_engineer',
                'experience': 'senior_role',
                'skills': 'technical_comprehensive',
                'formatting_rules': self._get_formatting_rules()
            },
            'data_scientist': {
                'summary': 'data_scientist', 
                'experience': 'senior_role',
                'skills': 'hybrid_technical',
                'formatting_rules': self._get_formatting_rules()
            },
            'product_manager': {
                'summary': 'product_manager',
                'experience': 'senior_role', 
                'skills': 'business_focused',
                'formatting_rules': self._get_formatting_rules()
            },
            'marketing_manager': {
                'summary': 'marketing_manager',
                'experience': 'mid_level',
                'skills': 'business_focused',
                'formatting_rules': self._get_formatting_rules()
            }
        }
        
        return role_mappings.get(target_role, {
            'summary': 'software_engineer',
            'experience': 'mid_level', 
            'skills': 'technical_comprehensive',
            'formatting_rules': self._get_formatting_rules()
        })
    
    def _extract_jd_keywords(self, job_description: str) -> list:
        """Extract key terms from job description"""
        
        # Common technical and business keywords
        common_keywords = [
            # Programming languages
            'python', 'java', 'javascript', 'typescript', 'sql', 'html', 'css', 'c++', 'c#', 'go', 'rust',
            # Frameworks
            'react', 'angular', 'vue', 'django', 'flask', 'spring', 'express', 'fastapi',
            # Cloud platforms  
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins',
            # Data & ML
            'machine learning', 'data science', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn',
            # Databases
            'postgresql', 'mysql', 'mongodb', 'redis', 'elasticsearch', 'cassandra',
            # Methodologies
            'agile', 'scrum', 'devops', 'ci/cd', 'tdd', 'microservices',
            # Business skills
            'project management', 'leadership', 'communication', 'analytical', 'problem solving',
            # Tools
            'git', 'jira', 'confluence', 'slack', 'tableau', 'power bi', 'excel'
        ]
        
        jd_lower = job_description.lower()
        found_keywords = []
        
        for keyword in common_keywords:
            if keyword in jd_lower:
                found_keywords.append(keyword)
        
        # Extract additional keywords using simple patterns
        import re
        
        # Technical terms pattern
        tech_pattern = r'\b[A-Z][a-z]*(?:\.[a-z]+|\+\+|#|\d+(?:\.\d+)?)\b'
        tech_matches = re.findall(tech_pattern, job_description)
        found_keywords.extend([match.lower() for match in tech_matches[:5]])
        
        # Remove duplicates and return top 20
        unique_keywords = list(dict.fromkeys(found_keywords))
        return unique_keywords[:20]
    
    def _customize_header(self, user_data: dict) -> str:
        """Customize header with user information"""
        
        return f"""{user_data.get('full_name', '[Your Full Name]')}
{user_data.get('professional_title', '[Professional Title]')}
{user_data.get('phone', '[Phone Number]')} | {user_data.get('email', '[Email Address]')} | {user_data.get('location', '[City, State]')}
{user_data.get('linkedin', '[LinkedIn Profile]')}""" + (f" | {user_data.get('portfolio', '')}" if user_data.get('portfolio') else "")
    
    def _customize_summary(self, user_data: dict, jd_keywords: list, target_role: str) -> str:
        """Customize professional summary with user data and keywords"""
        
        templates = self._get_summary_templates()
        base_template = templates.get(target_role, templates['software_engineer'])
        
        # Replace placeholders with user data and keywords
        customized = base_template.replace('[X]', str(user_data.get('years_experience', '5')))
        
        # Insert relevant keywords
        if len(jd_keywords) >= 3:
            customized = customized.replace('[primary programming languages]', ', '.join(jd_keywords[:2]))
            customized = customized.replace('[key technologies from JD]', ', '.join(jd_keywords[2:5]))
            customized = customized.replace('[relevant frameworks/tools]', ', '.join(jd_keywords[5:8]))
        
        return customized
    
    def _customize_experience(self, user_data: dict, jd_keywords: list) -> str:
        """Customize experience section with user data"""
        
        experience_level = user_data.get('experience_level', 'mid_level')
        templates = self._get_experience_templates()
        
        base_template = templates.get(experience_level, templates['mid_level'])
        
        # Insert keywords naturally into experience descriptions
        if jd_keywords:
            customized = base_template.replace('[technologies from JD]', ', '.join(jd_keywords[:3]))
            customized = customized.replace('[relevant technologies]', ', '.join(jd_keywords[3:6]))
        else:
            customized = base_template
        
        return customized
    
    def _customize_skills(self, user_data: dict, jd_keywords: list) -> str:
        """Customize skills section with job-relevant keywords"""
        
        skill_type = user_data.get('skill_focus', 'technical_comprehensive')
        templates = self._get_skills_templates()
        
        base_template = templates.get(skill_type, templates['technical_comprehensive'])
        
        # Organize keywords by category
        tech_keywords = [kw for kw in jd_keywords if any(tech in kw for tech in 
                        ['python', 'java', 'javascript', 'sql', 'aws', 'react', 'docker'])]
        
        if tech_keywords:
            customized = base_template.replace('[Languages from JD in order of relevance]', 
                                             ', '.join(tech_keywords[:5]))
            customized = customized.replace('[Frameworks mentioned in job description]',
                                          ', '.join([kw for kw in jd_keywords if kw not in tech_keywords[:5]])[:4])
        else:
            customized = base_template
        
        return customized
    
    def _customize_education(self, user_data: dict) -> str:
        """Customize education section"""
        
        template = self._get_education_template()
        base_template = template['format']
        
        # Replace with user education data if available
        if user_data.get('education'):
            education = user_data['education']
            customized = base_template.replace('[Degree Type]', education.get('degree', '[Degree Type]'))
            customized = customized.replace('[Field of Study]', education.get('field', '[Field of Study]'))
            customized = customized.replace('[University Name]', education.get('university', '[University Name]'))
            customized = customized.replace('[Graduation Year]', str(education.get('year', '[Year]')))
        else:
            customized = base_template
        
        return customized
    
    def _customize_additional(self, user_data: dict, jd_keywords: list) -> dict:
        """Customize additional sections based on user profile"""
        
        additional_sections = {}
        templates = self._get_additional_templates()
        
        # Add projects section if user has projects
        if user_data.get('has_projects', True):
            additional_sections['projects'] = templates['projects']
        
        # Add leadership section if user has leadership experience
        if user_data.get('has_leadership', False):
            additional_sections['leadership'] = templates['leadership']
        
        # Add volunteer section if user has volunteer experience
        if user_data.get('has_volunteer', False):
            additional_sections['volunteer'] = templates['volunteer']
        
        return additional_sections

# Usage example
def generate_sample_resume():
    """Generate a sample optimized resume"""
    
    generator = ResumeTemplateGenerator()
    
    sample_user_data = {
        'full_name': 'John Smith',
        'professional_title': 'Senior Software Engineer',
        'phone': '(555) 123-4567',
        'email': 'john.smith@email.com',
        'location': 'San Francisco, CA',
        'linkedin': 'linkedin.com/in/johnsmith',
        'portfolio': 'github.com/johnsmith',
        'years_experience': 7,
        'experience_level': 'senior_role',
        'skill_focus': 'technical_comprehensive',
        'has_projects': True,
        'has_leadership': True,
        'education': {
            'degree': 'Bachelor of Science',
            'field': 'Computer Science',
            'university': 'Stanford University',
            'year': 2017
        }
    }
    
    sample_jd = """
    We are looking for a Senior Software Engineer with expertise in Python, React, 
    AWS, and microservices architecture. The ideal candidate will have experience 
    with agile development, CI/CD pipelines, and leading technical teams.
    
    Requirements:
    - 7+ years of software development experience
    - Strong knowledge of Python, React, JavaScript, TypeScript
    - Experience with AWS cloud services, Docker, Kubernetes
    - Familiarity with PostgreSQL, Redis, MongoDB
    - Experience with agile methodologies, SCRUM
    - Leadership and mentoring experience
    - Strong problem-solving and analytical skills
    """
    
    optimized_resume = generator.generate_optimized_resume(
        sample_user_data, sample_jd, 'software_engineer'
    )
    
    return optimized_resume

if __name__ == "__main__":
    sample_resume = generate_sample_resume()
    print("=== ATS-Optimized Resume Generated ===")
    print(f"Target ATS Score: {sample_resume['ats_optimization_score']}")
    print(f"Keywords Integrated: {len(sample_resume['keyword_integration'])}")
    print("\nHeader:")
    print(sample_resume['header'])

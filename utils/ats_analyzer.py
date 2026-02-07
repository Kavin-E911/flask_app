# Professional ATS (Applicant Tracking System) Analyzer
# Advanced resume analysis with job description matching and optimization
# Based on industry-standard ATS algorithms and parsing techniques

import re
import math
from collections import Counter, defaultdict
from datetime import datetime
import json
from typing import Dict, List, Tuple, Any
import logging

# Simplified text analysis without external dependencies
def calculate_readability_score(text: str) -> int:
    """Simple readability calculation without textstat"""
    sentences = len(re.split(r'[.!?]+', text))
    words = len(text.split())
    if sentences == 0:
        return 50
    avg_sentence_length = words / sentences
    # Simplified Flesch reading ease approximation
    return max(0, min(100, 100 - (avg_sentence_length * 1.5)))

def extract_keywords_simple(text: str, keyword_list: List[str]) -> List[str]:
    """Simple keyword extraction without NLP libraries"""
    text_lower = text.lower()
    found_keywords = []
    for keyword in keyword_list:
        if keyword.lower() in text_lower:
            found_keywords.append(keyword)
    return found_keywords

class ATSAnalyzer:
    """
    Advanced ATS Resume Analyzer
    
    Features:
    - Professional ATS scoring (0-100)
    - Job description matching
    - Keyword optimization
    - Resume format analysis
    - Industry-specific recommendations
    - Real-time optimization suggestions
    """
    
    def __init__(self):
        """Initialize ATS Analyzer with industry-standard configurations"""
        
        # ATS-friendly formats and structures
        self.ats_friendly_sections = [
            'contact information', 'professional summary', 'work experience', 
            'education', 'skills', 'certifications', 'projects', 'achievements'
        ]
        
        # Common ATS keywords by category
        self.skill_categories = {
            'technical_skills': [
                'python', 'java', 'javascript', 'sql', 'html', 'css', 'react', 'angular',
                'node.js', 'django', 'flask', 'mongodb', 'postgresql', 'aws', 'azure',
                'docker', 'kubernetes', 'git', 'jenkins', 'terraform', 'linux', 'windows'
            ],
            'soft_skills': [
                'leadership', 'communication', 'teamwork', 'problem solving', 'analytical',
                'project management', 'time management', 'adaptability', 'creativity',
                'critical thinking', 'collaboration', 'presentation', 'negotiation'
            ],
            'management_skills': [
                'project management', 'team leadership', 'strategic planning', 'budgeting',
                'resource management', 'stakeholder management', 'agile', 'scrum',
                'risk management', 'quality assurance', 'performance management'
            ],
            'data_skills': [
                'data analysis', 'machine learning', 'statistics', 'tableau', 'power bi',
                'excel', 'r', 'matlab', 'tensorflow', 'pytorch', 'pandas', 'numpy',
                'data visualization', 'predictive modeling', 'big data', 'hadoop', 'spark'
            ]
        }
        
        # ATS parsing issues to check
        self.ats_issues = {
            'formatting': ['tables', 'text boxes', 'headers/footers', 'images', 'graphics'],
            'fonts': ['fancy fonts', 'small fonts', 'inconsistent fonts'],
            'structure': ['missing sections', 'unclear headings', 'poor hierarchy'],
            'content': ['special characters', 'abbreviations', 'acronyms without explanation']
        }
        
        # Industry-specific weight factors
        self.industry_weights = {
            'technology': {
                'technical_skills': 0.4,
                'experience': 0.3,
                'education': 0.1,
                'projects': 0.2
            },
            'management': {
                'leadership': 0.4,
                'experience': 0.4,
                'education': 0.1,
                'achievements': 0.1
            },
            'finance': {
                'certifications': 0.3,
                'experience': 0.4,
                'education': 0.2,
                'analytical_skills': 0.1
            },
            'marketing': {
                'creativity': 0.2,
                'experience': 0.3,
                'campaigns': 0.3,
                'analytics': 0.2
            }
        }
    
    def analyze_resume(self, resume_text: str, job_description: str = None) -> Dict[str, Any]:
        """
        Comprehensive ATS analysis of resume
        
        Args:
            resume_text (str): Full resume text
            job_description (str): Job description for matching (optional)
            
        Returns:
            Dict with detailed ATS analysis results
        """
        
        # Start analysis
        analysis_start = datetime.now()
        
        # Core analysis components
        basic_analysis = self._analyze_basic_structure(resume_text)
        keyword_analysis = self._analyze_keywords(resume_text, job_description)
        format_analysis = self._analyze_format_compatibility(resume_text)
        content_analysis = self._analyze_content_quality(resume_text)
        
        # Calculate overall ATS score
        ats_score = self._calculate_ats_score(
            basic_analysis, keyword_analysis, format_analysis, content_analysis
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            ats_score, basic_analysis, keyword_analysis, format_analysis, content_analysis
        )
        
        # Job matching analysis (if JD provided)
        job_match = None
        if job_description:
            job_match = self._analyze_job_match(resume_text, job_description)
        
        # Performance metrics
        analysis_time = (datetime.now() - analysis_start).total_seconds()
        
        return {
            'ats_score': ats_score,
            'analysis_timestamp': datetime.now().isoformat(),
            'analysis_time_seconds': round(analysis_time, 2),
            'basic_analysis': basic_analysis,
            'keyword_analysis': keyword_analysis,
            'format_analysis': format_analysis,
            'content_analysis': content_analysis,
            'job_match_analysis': job_match,
            'recommendations': recommendations,
            'optimization_required': ats_score < 80,
            'performance_metrics': {
                'keywords_found': len(keyword_analysis.get('matched_keywords', [])),
                'issues_detected': len(recommendations.get('critical_issues', [])),
                'improvement_potential': max(0, 90 - ats_score)
            }
        }
    
    def _analyze_basic_structure(self, resume_text: str) -> Dict[str, Any]:
        """Analyze basic resume structure and sections"""
        
        resume_lower = resume_text.lower()
        sections_found = []
        missing_sections = []
        
        # Check for essential sections
        section_patterns = {
            'contact': r'(email|phone|address|linkedin|github)',
            'summary': r'(summary|objective|profile|about)',
            'experience': r'(experience|employment|work history|professional)',
            'education': r'(education|degree|university|college|school)',
            'skills': r'(skills|technical|competencies|expertise)',
            'certifications': r'(certification|certificate|license)',
            'projects': r'(projects|portfolio|work samples)',
            'achievements': r'(achievements|accomplishments|awards)'
        }
        
        for section, pattern in section_patterns.items():
            if re.search(pattern, resume_lower):
                sections_found.append(section)
            else:
                if section in ['contact', 'experience', 'education', 'skills']:
                    missing_sections.append(section)
        
        # Analyze content length and structure
        word_count = len(resume_text.split())
        line_count = len(resume_text.split('\n'))
        
        # Check for proper formatting
        has_bullet_points = bool(re.search(r'[•·▪▫‣⁃]|\n\s*[-*+]', resume_text))
        has_dates = bool(re.search(r'\b(19|20)\d{2}\b', resume_text))
        has_quantifiable_results = bool(re.search(r'\d+%|\$\d+|\d+\+', resume_text))
        
        return {
            'sections_found': sections_found,
            'missing_sections': missing_sections,
            'word_count': word_count,
            'line_count': line_count,
            'has_bullet_points': has_bullet_points,
            'has_dates': has_dates,
            'has_quantifiable_results': has_quantifiable_results,
            'structure_score': min(100, (len(sections_found) / 8) * 100)
        }
    
    def _analyze_keywords(self, resume_text: str, job_description: str = None) -> Dict[str, Any]:
        """Advanced keyword analysis with job description matching"""
        
        resume_lower = resume_text.lower()
        matched_keywords = defaultdict(list)
        keyword_density = {}
        
        # Analyze keywords by category
        for category, keywords in self.skill_categories.items():
            for keyword in keywords:
                if keyword.lower() in resume_lower:
                    matched_keywords[category].append(keyword)
                    # Calculate keyword density
                    count = resume_lower.count(keyword.lower())
                    keyword_density[keyword] = count
        
        # Job description matching
        jd_match_score = 0
        jd_keywords = []
        missing_jd_keywords = []
        
        if job_description:
            jd_lower = job_description.lower()
            
            # Extract important keywords from JD
            jd_keywords = self._extract_jd_keywords(job_description)
            
            # Check which JD keywords are in resume
            matched_jd_keywords = []
            for keyword in jd_keywords:
                if keyword.lower() in resume_lower:
                    matched_jd_keywords.append(keyword)
                else:
                    missing_jd_keywords.append(keyword)
            
            # Calculate JD match score
            if jd_keywords:
                jd_match_score = (len(matched_jd_keywords) / len(jd_keywords)) * 100
        
        # Overall keyword score
        total_keywords = sum(len(keywords) for keywords in matched_keywords.values())
        keyword_score = min(100, (total_keywords / 20) * 100)  # Scale to 100
        
        return {
            'matched_keywords': dict(matched_keywords),
            'keyword_density': keyword_density,
            'total_keywords_found': total_keywords,
            'keyword_score': keyword_score,
            'jd_match_score': jd_match_score,
            'jd_keywords': jd_keywords[:10],  # Top 10 for display
            'missing_jd_keywords': missing_jd_keywords[:10],
            'keyword_distribution': {
                category: len(keywords) for category, keywords in matched_keywords.items()
            }
        }
    
    def _analyze_format_compatibility(self, resume_text: str) -> Dict[str, Any]:
        """Analyze ATS format compatibility"""
        
        format_issues = []
        format_score = 100
        
        # Check for ATS-unfriendly elements
        if re.search(r'[^\x00-\x7F]', resume_text):  # Non-ASCII characters
            format_issues.append("Contains special characters that may not parse correctly")
            format_score -= 10
        
        # Check for consistent formatting
        if not re.search(r'\n\s*[-•▪]', resume_text):  # No bullet points
            format_issues.append("Missing bullet points for better readability")
            format_score -= 5
        
        # Check for proper date formats
        date_formats = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\b', resume_text, re.IGNORECASE)
        if not date_formats:
            format_issues.append("No clear date formats found")
            format_score -= 5
        
        # Check for section headers
        headers = re.findall(r'^[A-Z\s]{3,}$', resume_text, re.MULTILINE)
        if len(headers) < 3:
            format_issues.append("Insufficient section headers for ATS parsing")
            format_score -= 10
        
        # Check for contact information
        has_email = bool(re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text))
        has_phone = bool(re.search(r'(\+\d{1,2}\s)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}', resume_text))
        
        if not has_email:
            format_issues.append("Email address not clearly formatted")
            format_score -= 15
        
        if not has_phone:
            format_issues.append("Phone number not clearly formatted")
            format_score -= 10
        
        return {
            'format_score': max(0, format_score),
            'format_issues': format_issues,
            'has_email': has_email,
            'has_phone': has_phone,
            'header_count': len(headers),
            'ats_friendly': format_score >= 80
        }
    
    def _analyze_content_quality(self, resume_text: str) -> Dict[str, Any]:
        """Analyze content quality and readability"""
        
        # Readability analysis
        try:
            readability_score = calculate_readability_score(resume_text)
        except:
            readability_score = 50  # Default moderate score
        
        # Action word analysis
        action_words = [
            'achieved', 'managed', 'led', 'developed', 'created', 'implemented',
            'improved', 'increased', 'reduced', 'optimized', 'delivered', 'executed',
            'collaborated', 'coordinated', 'designed', 'built', 'established',
            'streamlined', 'enhanced', 'generated', 'resolved', 'initiated'
        ]
        
        resume_lower = resume_text.lower()
        action_words_found = [word for word in action_words if word in resume_lower]
        
        # Quantifiable achievements
        quantifiable_pattern = r'\d+%|\$\d+[\d,]*|\d+[\d,]*\+?(?:\s+(?:million|thousand|billion|k|m|b))?'
        quantifiable_results = re.findall(quantifiable_pattern, resume_text, re.IGNORECASE)
        
        # Content length analysis
        word_count = len(resume_text.split())
        optimal_length = 400 <= word_count <= 800
        
        # Calculate content score
        content_score = 0
        if optimal_length:
            content_score += 30
        if len(action_words_found) >= 5:
            content_score += 25
        if len(quantifiable_results) >= 3:
            content_score += 25
        if readability_score >= 60:
            content_score += 20
        
        return {
            'content_score': content_score,
            'readability_score': readability_score,
            'action_words_found': action_words_found,
            'quantifiable_results': len(quantifiable_results),
            'word_count': word_count,
            'optimal_length': optimal_length,
            'content_quality': 'excellent' if content_score >= 80 else 'good' if content_score >= 60 else 'needs_improvement'
        }
    
    def _extract_jd_keywords(self, job_description: str) -> List[str]:
        """Extract key terms from job description using simple parsing"""
        
        # Simple keyword extraction using common patterns
        jd_lower = job_description.lower()
        keywords = []
        
        # Extract from skill categories
        for category_keywords in self.skill_categories.values():
            for keyword in category_keywords:
                if keyword in jd_lower:
                    keywords.append(keyword)
        
        # Extract technical terms using patterns
        tech_pattern = r'\b[A-Z][a-z]*(?:\.[a-z]+|\+\+|#|\d+(?:\.\d+)?)\b'
        tech_matches = re.findall(tech_pattern, job_description)
        keywords.extend([match.lower() for match in tech_matches[:5]])
        
        # Extract important words (basic approach)
        words = re.findall(r'\b[a-zA-Z]{4,}\b', jd_lower)
        word_freq = Counter(words)
        
        # Add frequent meaningful words
        stop_words = {'experience', 'work', 'team', 'company', 'years', 'will', 'must', 'should', 'able', 'strong'}
        for word, freq in word_freq.most_common(10):
            if word not in stop_words and len(word) > 3:
                keywords.append(word)
        
        # Remove duplicates and return most relevant
        unique_keywords = list(dict.fromkeys(keywords))
        return unique_keywords[:20]
    
    def _analyze_job_match(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """Analyze how well resume matches job description"""
        
        # Extract requirements from job description
        jd_keywords = self._extract_jd_keywords(job_description)
        resume_lower = resume_text.lower()
        
        # Check keyword matches
        matched_requirements = []
        missing_requirements = []
        
        for keyword in jd_keywords:
            if keyword in resume_lower:
                matched_requirements.append(keyword)
            else:
                missing_requirements.append(keyword)
        
        # Calculate match percentage
        match_percentage = (len(matched_requirements) / len(jd_keywords)) * 100 if jd_keywords else 0
        
        # Analyze skill gaps
        skill_gaps = self._identify_skill_gaps(resume_text, job_description)
        
        return {
            'match_percentage': round(match_percentage, 1),
            'matched_requirements': matched_requirements,
            'missing_requirements': missing_requirements[:10],
            'skill_gaps': skill_gaps,
            'recommendation': self._get_match_recommendation(match_percentage)
        }
    
    def _identify_skill_gaps(self, resume_text: str, job_description: str) -> Dict[str, List[str]]:
        """Identify specific skill gaps between resume and job requirements"""
        
        resume_lower = resume_text.lower()
        jd_lower = job_description.lower()
        
        skill_gaps = {}
        
        for category, skills in self.skill_categories.items():
            required_skills = [skill for skill in skills if skill in jd_lower]
            missing_skills = [skill for skill in required_skills if skill not in resume_lower]
            
            if missing_skills:
                skill_gaps[category] = missing_skills
        
        return skill_gaps
    
    def _calculate_ats_score(self, basic_analysis: Dict, keyword_analysis: Dict, 
                           format_analysis: Dict, content_analysis: Dict) -> int:
        """Calculate overall ATS score (0-100)"""
        
        # Weighted scoring system
        weights = {
            'structure': 0.25,    # Basic structure and sections
            'keywords': 0.30,     # Keyword optimization
            'format': 0.25,       # ATS format compatibility
            'content': 0.20       # Content quality
        }
        
        scores = {
            'structure': basic_analysis.get('structure_score', 0),
            'keywords': keyword_analysis.get('keyword_score', 0),
            'format': format_analysis.get('format_score', 0),
            'content': content_analysis.get('content_score', 0)
        }
        
        # Calculate weighted average
        ats_score = sum(scores[component] * weights[component] for component in weights)
        
        return round(max(0, min(100, ats_score)))
    
    def _generate_recommendations(self, ats_score: int, basic_analysis: Dict, 
                                keyword_analysis: Dict, format_analysis: Dict, 
                                content_analysis: Dict) -> Dict[str, List[str]]:
        """Generate specific recommendations for improvement"""
        
        recommendations = {
            'critical_issues': [],
            'high_priority': [],
            'medium_priority': [],
            'low_priority': [],
            'optimization_tips': []
        }
        
        # Critical issues (ATS blockers)
        if basic_analysis.get('missing_sections'):
            for section in basic_analysis['missing_sections']:
                recommendations['critical_issues'].append(
                    f"Add missing {section.title()} section - required for ATS parsing"
                )
        
        if not format_analysis.get('has_email'):
            recommendations['critical_issues'].append(
                "Add properly formatted email address in contact section"
            )
        
        # High priority improvements
        if keyword_analysis.get('keyword_score', 0) < 50:
            recommendations['high_priority'].append(
                "Increase keyword density - add more relevant technical and soft skills"
            )
        
        if not content_analysis.get('optimal_length'):
            word_count = content_analysis.get('word_count', 0)
            if word_count < 400:
                recommendations['high_priority'].append(
                    "Resume too short - expand experience descriptions with quantifiable achievements"
                )
            elif word_count > 800:
                recommendations['high_priority'].append(
                    "Resume too long - condense content to 1-2 pages for better ATS processing"
                )
        
        # Medium priority improvements
        if len(content_analysis.get('action_words_found', [])) < 5:
            recommendations['medium_priority'].append(
                "Use more action verbs (achieved, managed, developed, etc.) to strengthen impact"
            )
        
        if content_analysis.get('quantifiable_results', 0) < 3:
            recommendations['medium_priority'].append(
                "Add more quantifiable results (percentages, dollar amounts, numbers)"
            )
        
        # Low priority and optimization tips
        if format_analysis.get('format_score', 0) < 90:
            recommendations['low_priority'].extend(format_analysis.get('format_issues', []))
        
        # Optimization tips based on score
        if ats_score < 80:
            recommendations['optimization_tips'].extend([
                "Focus on job-specific keywords from the job description",
                "Use standard section headers (Experience, Education, Skills)",
                "Include relevant certifications and projects",
                "Quantify achievements with specific metrics",
                "Use bullet points for better readability"
            ])
        
        return recommendations
    
    def _get_match_recommendation(self, match_percentage: float) -> str:
        """Get recommendation based on job match percentage"""
        
        if match_percentage >= 80:
            return "Excellent match! Your resume aligns well with job requirements."
        elif match_percentage >= 60:
            return "Good match. Consider adding missing keywords and skills."
        elif match_percentage >= 40:
            return "Moderate match. Significant optimization needed for better alignment."
        else:
            return "Poor match. Major revisions required to meet job requirements."
    
    def optimize_resume_for_job(self, resume_text: str, job_description: str, 
                               target_score: int = 90) -> Dict[str, Any]:
        """
        Advanced resume optimization to achieve target ATS score
        
        Args:
            resume_text (str): Original resume text
            job_description (str): Target job description
            target_score (int): Target ATS score (default: 90)
            
        Returns:
            Dict with optimization suggestions and improved resume template
        """
        
        # Analyze current state
        current_analysis = self.analyze_resume(resume_text, job_description)
        current_score = current_analysis['ats_score']
        
        if current_score >= target_score:
            return {
                'optimization_needed': False,
                'current_score': current_score,
                'message': f"Resume already meets target score of {target_score}"
            }
        
        # Generate optimization plan
        optimization_plan = self._create_optimization_plan(
            current_analysis, job_description, target_score
        )
        
        # Create optimized resume template
        optimized_template = self._create_optimized_template(
            resume_text, job_description, optimization_plan
        )
        
        return {
            'optimization_needed': True,
            'current_score': current_score,
            'target_score': target_score,
            'score_improvement_potential': target_score - current_score,
            'optimization_plan': optimization_plan,
            'optimized_template': optimized_template,
            'estimated_new_score': min(100, current_score + optimization_plan['score_boost']),
            'implementation_time': optimization_plan['estimated_time'],
            'priority_actions': optimization_plan['priority_actions']
        }
    
    def _create_optimization_plan(self, analysis: Dict, job_description: str, 
                                target_score: int) -> Dict[str, Any]:
        """Create detailed optimization plan"""
        
        current_score = analysis['ats_score']
        score_gap = target_score - current_score
        
        # Extract key improvements needed
        missing_keywords = analysis['keyword_analysis'].get('missing_jd_keywords', [])
        critical_issues = analysis['recommendations'].get('critical_issues', [])
        high_priority = analysis['recommendations'].get('high_priority', [])
        
        # Calculate potential score boost
        score_boost = 0
        priority_actions = []
        
        # Keywords optimization
        if len(missing_keywords) > 0:
            keyword_boost = min(20, len(missing_keywords) * 2)
            score_boost += keyword_boost
            priority_actions.append({
                'action': 'Add missing keywords',
                'keywords': missing_keywords[:10],
                'score_boost': keyword_boost,
                'effort': 'medium'
            })
        
        # Structure improvements
        if critical_issues:
            structure_boost = 15
            score_boost += structure_boost
            priority_actions.append({
                'action': 'Fix critical structure issues',
                'issues': critical_issues,
                'score_boost': structure_boost,
                'effort': 'high'
            })
        
        # Content optimization
        if analysis['content_analysis']['content_score'] < 70:
            content_boost = 10
            score_boost += content_boost
            priority_actions.append({
                'action': 'Improve content quality',
                'improvements': ['Add quantifiable results', 'Use action verbs', 'Optimize length'],
                'score_boost': content_boost,
                'effort': 'medium'
            })
        
        # Estimate implementation time
        total_effort = sum(1 if action['effort'] == 'low' else 2 if action['effort'] == 'medium' else 3 
                          for action in priority_actions)
        estimated_time = f"{total_effort * 30}-{total_effort * 60} minutes"
        
        return {
            'score_boost': min(score_gap, score_boost),
            'priority_actions': priority_actions,
            'estimated_time': estimated_time,
            'success_probability': min(95, 60 + (score_boost / score_gap * 35)) if score_gap > 0 else 100
        }
    
    def _create_optimized_template(self, resume_text: str, job_description: str, 
                                 optimization_plan: Dict) -> Dict[str, str]:
        """Create optimized resume template with improvements"""
        
        # Extract job keywords for integration
        jd_keywords = self._extract_jd_keywords(job_description)
        
        # Create template sections
        template = {
            'header': self._optimize_header_section(resume_text),
            'professional_summary': self._optimize_summary_section(resume_text, jd_keywords),
            'experience': self._optimize_experience_section(resume_text, jd_keywords),
            'skills': self._optimize_skills_section(resume_text, jd_keywords),
            'education': self._optimize_education_section(resume_text),
            'additional_sections': self._suggest_additional_sections(jd_keywords),
            'formatting_guidelines': self._get_formatting_guidelines(),
            'keyword_integration_tips': self._get_keyword_integration_tips(jd_keywords)
        }
        
        return template
    
    def _optimize_header_section(self, resume_text: str) -> Dict[str, str]:
        """Optimize header section for ATS"""
        
        # Extract existing contact info
        email_match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text)
        phone_match = re.search(r'(\+\d{1,2}\s)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}', resume_text)
        
        return {
            'structure': """[Your Full Name]
[Professional Title matching job description]
[Phone Number] | [Email Address] | [City, State]
[LinkedIn Profile] | [Portfolio/GitHub (if relevant)]""",
            'tips': [
                "Use your full name as it appears on official documents",
                "Include a professional title that matches the target role",
                "Ensure contact information is in a standard format",
                "Add LinkedIn profile for professional networking"
            ],
            'ats_optimization': [
                "Place contact info at the top in plain text",
                "Use standard separators (| or •)",
                "Avoid fancy formatting or text boxes",
                "Include city and state for location filtering"
            ]
        }
    
    def _optimize_summary_section(self, resume_text: str, jd_keywords: List[str]) -> Dict[str, str]:
        """Optimize professional summary with job keywords"""
        
        top_keywords = jd_keywords[:8]
        
        return {
            'structure': f"""PROFESSIONAL SUMMARY

Results-driven [Job Title] with [X] years of experience in [industry/field]. 
Proven expertise in {', '.join(top_keywords[:4])} with a track record of 
[specific achievement]. Strong background in {', '.join(top_keywords[4:8])} 
and demonstrated ability to [key responsibility from job description].

Key Strengths:
• [Skill 1 from job description]
• [Skill 2 from job description]  
• [Skill 3 from job description]
• [Achievement with quantifiable result]""",
            'keyword_integration': top_keywords,
            'tips': [
                "Keep summary to 3-4 sentences maximum",
                "Include 6-8 keywords from job description naturally",
                "Start with your professional title and years of experience",
                "Highlight your most relevant achievements",
                "Use bullet points for key strengths"
            ],
            'ats_optimization': [
                "Place keywords in the first paragraph for early detection",
                "Use exact keyword phrases from job description",
                "Avoid overusing keywords (maintain natural flow)",
                "Include industry-specific terminology"
            ]
        }
    
    def _optimize_experience_section(self, resume_text: str, jd_keywords: List[str]) -> Dict[str, str]:
        """Optimize work experience section"""
        
        return {
            'structure': """PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name] | [Location] | [Start Date] - [End Date]
• [Action verb] [specific task] resulting in [quantifiable outcome]
• [Action verb] [responsibility] using [relevant technology/skill] to achieve [result]
• [Action verb] [project/initiative] that [impact with numbers/percentages]
• [Leadership/collaboration example with measurable results]

[Previous Job Title] | [Company Name] | [Location] | [Start Date] - [End Date]
• [Achievement with specific metrics and keywords from job description]
• [Process improvement or innovation with quantified results]
• [Team leadership or cross-functional collaboration example]""",
            'action_verbs': [
                'Achieved', 'Developed', 'Implemented', 'Managed', 'Led', 'Created',
                'Improved', 'Increased', 'Reduced', 'Optimized', 'Delivered', 'Executed',
                'Collaborated', 'Coordinated', 'Designed', 'Built', 'Established'
            ],
            'quantification_examples': [
                "Increased sales by 25% over 6 months",
                "Managed team of 12 developers",
                "Reduced processing time by 40%",
                "Delivered $2M+ projects on time",
                "Improved customer satisfaction by 30%"
            ],
            'tips': [
                "Use reverse chronological order",
                "Start each bullet with a strong action verb",
                "Include specific numbers, percentages, and dollar amounts",
                "Integrate job description keywords naturally",
                "Focus on achievements, not just responsibilities"
            ]
        }
    
    def _optimize_skills_section(self, resume_text: str, jd_keywords: List[str]) -> Dict[str, str]:
        """Optimize skills section with job-relevant keywords"""
        
        # Categorize keywords
        technical_keywords = [kw for kw in jd_keywords if any(tech in kw.lower() 
                             for tech in ['python', 'java', 'sql', 'aws', 'cloud', 'data'])]
        
        return {
            'structure': """TECHNICAL SKILLS

Programming Languages: [Languages from job description]
Frameworks & Libraries: [Frameworks mentioned in JD]
Databases: [Database technologies from JD]
Cloud Platforms: [Cloud services from JD]
Tools & Software: [Specific tools mentioned in JD]

CORE COMPETENCIES

• [Soft skill 1 from job description]
• [Soft skill 2 from job description]
• [Domain expertise from JD]
• [Methodology mentioned in JD]""",
            'prioritized_keywords': jd_keywords[:15],
            'skills_categories': {
                'technical': technical_keywords,
                'software': [kw for kw in jd_keywords if 'software' in kw.lower()],
                'methodologies': [kw for kw in jd_keywords if any(method in kw.lower() 
                                for method in ['agile', 'scrum', 'waterfall', 'devops'])]
            },
            'tips': [
                "List skills in order of relevance to job description",
                "Use exact terminology from job posting",
                "Group related skills together",
                "Include both technical and soft skills",
                "Avoid rating skills with bars or numbers"
            ]
        }
    
    def _optimize_education_section(self, resume_text: str) -> Dict[str, str]:
        """Optimize education section"""
        
        return {
            'structure': """EDUCATION

[Degree Type] in [Field of Study] | [University Name] | [Graduation Year]
• Relevant Coursework: [Courses related to job description]
• Academic Projects: [Projects relevant to target role]
• Honors/Awards: [If applicable and recent]

CERTIFICATIONS (if applicable)

• [Certification Name] | [Issuing Organization] | [Year]
• [Professional License] | [Valid through Date]""",
            'tips': [
                "List education in reverse chronological order",
                "Include relevant coursework for entry-level positions",
                "Highlight academic projects related to target role",
                "Add certifications that match job requirements",
                "Include GPA only if 3.5+ and recent graduate"
            ]
        }
    
    def _suggest_additional_sections(self, jd_keywords: List[str]) -> Dict[str, str]:
        """Suggest additional resume sections based on job requirements"""
        
        suggestions = {}
        
        # Check if projects section would be beneficial
        if any(keyword in jd_keywords for keyword in ['project', 'portfolio', 'development']):
            suggestions['projects'] = """PROJECTS

[Project Name] | [Technologies Used] | [Date]
• [Brief description with impact and technologies from job description]
• [Link to GitHub/portfolio if applicable]"""
        
        # Check if publications/speaking would be relevant
        if any(keyword in jd_keywords for keyword in ['research', 'publication', 'speaking']):
            suggestions['publications'] = """PUBLICATIONS & SPEAKING

• [Publication Title], [Journal/Conference], [Year]
• [Speaking engagement], [Event], [Year]"""
        
        return suggestions
    
    def _get_formatting_guidelines(self) -> List[str]:
        """Get ATS-friendly formatting guidelines"""
        
        return [
            "Use standard fonts (Arial, Calibri, Times New Roman)",
            "Font size 10-12 points for body text, 14-16 for headers",
            "Use standard section headers (EXPERIENCE, EDUCATION, SKILLS)",
            "Save as both .docx and .pdf versions",
            "Use bullet points (• or -) instead of fancy symbols",
            "Avoid tables, text boxes, headers, and footers",
            "Use consistent date formats (MM/YYYY or Month YYYY)",
            "Keep margins between 0.5-1 inch",
            "Use single line spacing with space between sections",
            "Left-align all text (avoid center or right alignment)"
        ]
    
    def _get_keyword_integration_tips(self, jd_keywords: List[str]) -> Dict[str, Any]:
        """Get tips for natural keyword integration"""
        
        return {
            'primary_keywords': jd_keywords[:5],
            'integration_strategies': [
                "Use exact phrases from job description when possible",
                "Integrate keywords naturally in context",
                "Include keywords in professional summary and experience",
                "Use both acronyms and full terms (e.g., 'AI' and 'Artificial Intelligence')",
                "Don't overuse keywords (maintain 2-3% keyword density)"
            ],
            'keyword_placement': {
                'professional_summary': jd_keywords[:3],
                'experience_section': jd_keywords[:8],
                'skills_section': jd_keywords[:10],
                'throughout_resume': jd_keywords[:15]
            },
            'natural_integration_examples': [
                f"Utilized {jd_keywords[0] if jd_keywords else '[keyword]'} to achieve [specific result]",
                f"Led {jd_keywords[1] if len(jd_keywords) > 1 else '[keyword]'} initiatives resulting in [outcome]",
            ]
        }
    
    def quick_ats_check(self, resume_text: str) -> Dict[str, Any]:
        """
        Quick ATS compatibility check (under 3 seconds)
        
        Args:
            resume_text (str): Resume text to analyze
            
        Returns:
            Dict with quick analysis results
        """
        
        analysis_start = datetime.now()
        
        # Quick structure check
        resume_lower = resume_text.lower()
        word_count = len(resume_text.split())
        
        # Essential sections check
        sections_score = 0
        essential_sections = ['contact', 'experience', 'education', 'skills']
        section_patterns = {
            'contact': r'(email|phone|@)',
            'experience': r'(experience|employment|work)',
            'education': r'(education|degree|university)',
            'skills': r'(skills|technical|competencies)'
        }
        
        for section in essential_sections:
            if re.search(section_patterns[section], resume_lower):
                sections_score += 25
        
        # Quick format check
        format_score = 70  # Base score
        if len(resume_text.split('\n')) < 5:
            format_score -= 20  # Too short
        if word_count < 100:
            format_score -= 30  # Too few words
        if word_count > 1000:
            format_score += 10  # Good length
        
        # Quick keyword check (basic)
        common_keywords = ['experience', 'skills', 'developed', 'managed', 'led', 'achieved']
        keyword_score = sum(1 for keyword in common_keywords if keyword in resume_lower) * 5
        keyword_score = min(keyword_score, 30)
        
        # Calculate quick score
        quick_score = min(100, (sections_score + format_score + keyword_score) // 2)
        
        analysis_time = (datetime.now() - analysis_start).total_seconds()
        
        return {
            'score': quick_score,
            'analysis_time': round(analysis_time, 2),
            'sections_found': sections_score // 25,
            'sections_total': 4,
            'word_count': word_count,
            'recommendations': self._get_quick_recommendations(quick_score),
            'needs_full_analysis': quick_score < 80
        }
    
    def _get_quick_recommendations(self, score: int) -> List[str]:
        """Get quick recommendations based on score"""
        
        if score >= 80:
            return ["Great start! Run full analysis for detailed optimization"]
        elif score >= 60:
            return [
                "Add more detailed experience descriptions",
                "Include more relevant skills",
                "Ensure all essential sections are present"
            ]
        else:
            return [
                "Add contact information (email, phone)",
                "Include experience section with job details", 
                "Add education and skills sections",
                "Increase content length (aim for 300+ words)"
            ]

# Performance testing and validation
def test_ats_analyzer():
    """Test ATS analyzer with sample resume and job description"""
    
    analyzer = ATSAnalyzer()
    
    sample_resume = """
    John Smith
    Software Engineer
    john.smith@email.com | (555) 123-4567 | New York, NY
    
    PROFESSIONAL SUMMARY
    Experienced software engineer with 5 years of experience in web development.
    
    EXPERIENCE
    Software Engineer | Tech Company | 2020-2025
    - Developed web applications using JavaScript and Python
    - Worked on database optimization projects
    
    EDUCATION
    Bachelor of Science in Computer Science | University | 2020
    
    SKILLS
    Python, JavaScript, SQL, HTML, CSS
    """
    
    sample_jd = """
    We are looking for a Senior Software Engineer with expertise in Python, React, 
    AWS, and microservices architecture. The ideal candidate will have experience 
    with agile development, CI/CD pipelines, and leading technical teams.
    
    Requirements:
    - 5+ years of software development experience
    - Strong knowledge of Python, React, JavaScript
    - Experience with AWS cloud services
    - Familiarity with Docker and Kubernetes
    - Experience with agile methodologies
    - Leadership and mentoring experience
    """
    
    # Run analysis
    results = analyzer.analyze_resume(sample_resume, sample_jd)
    
    print("=== ATS Analysis Results ===")
    print(f"ATS Score: {results['ats_score']}/100")
    print(f"Analysis Time: {results['analysis_time_seconds']}s")
    print(f"Optimization Required: {results['optimization_required']}")
    
    if results['job_match_analysis']:
        print(f"Job Match: {results['job_match_analysis']['match_percentage']}%")
    
    print("\nCritical Issues:")
    for issue in results['recommendations']['critical_issues']:
        print(f"- {issue}")
    
    print("\nHigh Priority Improvements:")
    for improvement in results['recommendations']['high_priority']:
        print(f"- {improvement}")
    
    # Test optimization
    if results['optimization_required']:
        print("\n=== Running Optimization ===")
        optimization = analyzer.optimize_resume_for_job(sample_resume, sample_jd)
        print(f"Estimated New Score: {optimization['estimated_new_score']}/100")
        print(f"Implementation Time: {optimization['implementation_time']}")

if __name__ == "__main__":
    test_ats_analyzer()

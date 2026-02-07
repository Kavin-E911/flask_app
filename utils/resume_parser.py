"""
Simple Resume Parser - Fallback Implementation
"""
import os
import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class ResumeParser:
    """Simple fallback resume parser"""
    
    def __init__(self):
        self.supported_formats = ['.pdf', '.docx', '.txt', '.doc']
        logger.info("Simple ResumeParser initialized")
    
    def parse_resume(self, file_path):
        """Parse resume file and extract basic information"""
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            
            filename = os.path.basename(file_path)
            file_ext = os.path.splitext(filename)[1].lower()
            
            if file_ext not in self.supported_formats:
                raise ValueError(f"Unsupported file format: {file_ext}")
            
            # Extract text based on file type
            text_content = ""
            if file_ext == '.txt':
                text_content = self._extract_text_from_txt(file_path)
            elif file_ext == '.pdf':
                text_content = self._extract_text_from_pdf(file_path)
            elif file_ext in ['.docx', '.doc']:
                text_content = self._extract_text_from_docx(file_path)
            
            # Simple parsing
            resume_data = self._parse_text_content(text_content)
            resume_data['filename'] = filename
            resume_data['file_type'] = file_ext
            resume_data['parsed_at'] = datetime.now().isoformat()
            
            return resume_data
            
        except Exception as e:
            logger.error(f"Error parsing resume: {str(e)}")
            return {
                'error': str(e),
                'filename': filename if 'filename' in locals() else 'unknown',
                'parsed_at': datetime.now().isoformat()
            }
    
    def _extract_text_from_txt(self, file_path):
        """Extract text from .txt file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            with open(file_path, 'r', encoding='latin-1') as file:
                return file.read()
    
    def _extract_text_from_pdf(self, file_path):
        """Extract text from .pdf file"""
        try:
            import PyPDF2
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except ImportError:
            return "PDF parsing not available - PyPDF2 not installed"
        except Exception as e:
            return f"Error extracting PDF text: {str(e)}"
    
    def _extract_text_from_docx(self, file_path):
        """Extract text from .docx file"""
        try:
            from docx import Document
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except ImportError:
            return "DOCX parsing not available - python-docx not installed"
        except Exception as e:
            return f"Error extracting DOCX text: {str(e)}"
    
    def _parse_text_content(self, text):
        """Parse text content to extract resume information"""
        if not text or text.startswith("Error"):
            return {
                'full_text': text,
                'skills': [],
                'experience': '',
                'education': '',
                'contact': {},
                'summary': 'Resume parsing failed or not available'
            }
        
        # Simple keyword-based extraction
        lines = text.split('\n')
        
        # Extract basic information
        skills = self._extract_skills(text)
        experience = self._extract_experience(text)
        education = self._extract_education(text)
        contact = self._extract_contact(text)
        
        return {
            'full_text': text,
            'skills': skills,
            'experience': experience,
            'education': education,
            'contact': contact,
            'summary': f"Resume contains {len(skills)} skills, {len(experience)} experience entries, {len(education)} education entries",
            'word_count': len(text.split()),
            'line_count': len(lines)
        }
    
    def _extract_skills(self, text):
        """Extract skills from text"""
        common_skills = [
            'python', 'java', 'javascript', 'html', 'css', 'react', 'angular', 'vue',
            'node.js', 'express', 'django', 'flask', 'spring', 'mongodb', 'mysql',
            'postgresql', 'redis', 'docker', 'kubernetes', 'aws', 'azure', 'gcp',
            'git', 'github', 'gitlab', 'jenkins', 'ci/cd', 'agile', 'scrum',
            'machine learning', 'data science', 'tensorflow', 'pytorch', 'pandas',
            'numpy', 'scikit-learn', 'sql', 'nosql', 'rest api', 'graphql'
        ]
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in common_skills:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return found_skills
    
    def _extract_experience(self, text):
        """Extract work experience from text"""
        # Simple pattern matching for years
        import re
        
        # Look for date patterns like "2020-2023", "2020 - 2023", "Jan 2020 - Dec 2023"
        date_patterns = [
            r'\b(19|20)\d{2}\s*[-–]\s*(19|20)\d{2}\b',
            r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(19|20)\d{2}\s*[-–]\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(19|20)\d{2}\b'
        ]
        
        experiences = []
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            for pattern in date_patterns:
                if re.search(pattern, line):
                    # Try to find job title and company in nearby lines
                    context_lines = lines[max(0, i-2):i+3]
                    experiences.append({
                        'period': line.strip(),
                        'context': ' '.join(context_lines).strip()
                    })
        
        return experiences
    
    def _extract_education(self, text):
        """Extract education from text"""
        education_keywords = [
            'university', 'college', 'degree', 'bachelor', 'master', 'phd',
            'graduation', 'graduated', 'education', 'school', 'institute'
        ]
        
        text_lower = text.lower()
        education = []
        lines = text.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in education_keywords):
                education.append(line.strip())
        
        return education
    
    def _extract_contact(self, text):
        """Extract contact information from text"""
        import re
        
        contact = {}
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact['email'] = emails[0]
        
        # Phone pattern
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        phones = re.findall(phone_pattern, text)
        if phones:
            contact['phone'] = phones[0]
        
        # LinkedIn pattern
        linkedin_pattern = r'linkedin\.com/in/[A-Za-z0-9-]+'
        linkedin = re.findall(linkedin_pattern, text)
        if linkedin:
            contact['linkedin'] = linkedin[0]
        
        return contact

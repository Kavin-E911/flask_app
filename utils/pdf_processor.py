"""
PDF Resume Processing Module
Handles PDF upload, text extraction, and optimized PDF generation
"""

import os
import io
import tempfile
from datetime import datetime
from typing import Dict, Any, Tuple
import logging

# PDF processing imports
try:
    import PyPDF2
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    print("✅ PDF processing libraries imported successfully")
except ImportError as e:
    print(f"❌ PDF library import error: {e}")
    PyPDF2 = None

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PDFResumeProcessor:
    """
    Professional PDF Resume Processor
    
    Features:
    - PDF upload and text extraction
    - ATS-optimized PDF generation
    - Multiple template styles
    - Professional formatting
    """
    
    def __init__(self):
        """Initialize PDF processor with ATS-optimized settings"""
        
        # PDF extraction settings
        self.max_file_size = 5 * 1024 * 1024  # 5MB limit
        self.allowed_extensions = {'.pdf'}
        
        # ATS-optimized PDF generation settings
        self.page_size = letter  # Standard US letter size for ATS
        self.margins = {
            'top': 0.75 * inch,
            'bottom': 0.75 * inch,
            'left': 0.75 * inch,
            'right': 0.75 * inch
        }
        
        # ATS-friendly fonts and styles
        self.styles = self._setup_ats_styles()
        
        # Output directory for generated PDFs
        self.output_dir = os.path.join(os.path.dirname(__file__), '..', 'generated_resumes')
        os.makedirs(self.output_dir, exist_ok=True)
    
    def _setup_ats_styles(self) -> Dict[str, Any]:
        """Setup ATS-friendly PDF styles"""
        
        styles = getSampleStyleSheet()
        
        # Custom ATS-optimized styles
        ats_styles = {
            'header_name': ParagraphStyle(
                'HeaderName',
                parent=styles['Title'],
                fontSize=16,
                spaceAfter=6,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold',
                textColor=colors.black
            ),
            'header_contact': ParagraphStyle(
                'HeaderContact',
                parent=styles['Normal'],
                fontSize=11,
                spaceAfter=12,
                alignment=TA_CENTER,
                fontName='Helvetica'
            ),
            'section_header': ParagraphStyle(
                'SectionHeader',
                parent=styles['Heading2'],
                fontSize=12,
                spaceBefore=12,
                spaceAfter=6,
                fontName='Helvetica-Bold',
                textColor=colors.black,
                borderWidth=1,
                borderColor=colors.black,
                borderPadding=2
            ),
            'content': ParagraphStyle(
                'Content',
                parent=styles['Normal'],
                fontSize=10,
                spaceAfter=6,
                fontName='Helvetica',
                leftIndent=0,
                bulletIndent=12
            ),
            'bullet_point': ParagraphStyle(
                'BulletPoint',
                parent=styles['Normal'],
                fontSize=10,
                spaceAfter=3,
                fontName='Helvetica',
                leftIndent=18,
                bulletIndent=6
            )
        }
        
        return ats_styles
    
    def extract_text_from_pdf(self, pdf_file) -> Tuple[str, Dict[str, Any]]:
        """
        Extract text from uploaded PDF file
        
        Args:
            pdf_file: Uploaded PDF file object
            
        Returns:
            Tuple of (extracted_text, metadata)
        """
        
        try:
            # Validate file
            if not self._validate_pdf_file(pdf_file):
                raise ValueError("Invalid PDF file")
            
            # Reset file pointer
            pdf_file.seek(0)
            
            # Extract text using PyPDF2
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            extracted_text = ""
            page_count = len(pdf_reader.pages)
            
            for page_num in range(page_count):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                extracted_text += page_text + "\n"
            
            # Clean and normalize text
            cleaned_text = self._clean_extracted_text(extracted_text)
            
            # Extract metadata
            metadata = {
                'page_count': page_count,
                'file_size': len(pdf_file.read()),
                'extraction_timestamp': datetime.now().isoformat(),
                'word_count': len(cleaned_text.split()),
                'character_count': len(cleaned_text)
            }
            
            # Reset file pointer again
            pdf_file.seek(0)
            
            logger.info(f"Successfully extracted {len(cleaned_text)} characters from {page_count} pages")
            
            return cleaned_text, metadata
            
        except Exception as e:
            logger.error(f"PDF extraction error: {e}")
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def _validate_pdf_file(self, pdf_file) -> bool:
        """Validate uploaded PDF file"""
        
        # Check file size
        pdf_file.seek(0, os.SEEK_END)
        file_size = pdf_file.tell()
        pdf_file.seek(0)
        
        if file_size > self.max_file_size:
            raise ValueError(f"File size ({file_size} bytes) exceeds maximum allowed ({self.max_file_size} bytes)")
        
        if file_size == 0:
            raise ValueError("Empty file uploaded")
        
        # Basic PDF header check
        pdf_file.seek(0)
        header = pdf_file.read(8)
        pdf_file.seek(0)
        
        if not header.startswith(b'%PDF-'):
            raise ValueError("File is not a valid PDF")
        
        return True
    
    def _clean_extracted_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        
        # Remove excessive whitespace
        import re
        
        # Replace multiple spaces with single space
        text = re.sub(r'\s+', ' ', text)
        
        # Fix common extraction issues
        text = text.replace('\n ', '\n')  # Remove spaces after newlines
        text = re.sub(r'\n+', '\n', text)  # Replace multiple newlines with single
        
        # Remove weird characters that might break ATS
        text = re.sub(r'[^\x00-\x7F]+', '', text)  # Remove non-ASCII
        
        return text.strip()
    
    def generate_optimized_pdf(self, resume_data: Dict[str, Any], 
                             output_filename: str = None) -> str:
        """
        Generate ATS-optimized PDF resume
        
        Args:
            resume_data: Structured resume data from template generator
            output_filename: Optional custom filename
            
        Returns:
            Path to generated PDF file
        """
        
        try:
            # Generate filename if not provided
            if not output_filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"optimized_resume_{timestamp}.pdf"
            
            output_path = os.path.join(self.output_dir, output_filename)
            
            # Create PDF document
            doc = SimpleDocTemplate(
                output_path,
                pagesize=self.page_size,
                topMargin=self.margins['top'],
                bottomMargin=self.margins['bottom'],
                leftMargin=self.margins['left'],
                rightMargin=self.margins['right']
            )
            
            # Build PDF content
            story = []
            
            # Header section
            story.extend(self._build_header_section(resume_data))
            
            # Professional summary
            if resume_data.get('professional_summary'):
                story.extend(self._build_summary_section(resume_data['professional_summary']))
            
            # Experience section
            if resume_data.get('experience'):
                story.extend(self._build_experience_section(resume_data['experience']))
            
            # Skills section
            if resume_data.get('skills'):
                story.extend(self._build_skills_section(resume_data['skills']))
            
            # Education section
            if resume_data.get('education'):
                story.extend(self._build_education_section(resume_data['education']))
            
            # Additional sections
            if resume_data.get('additional_sections'):
                story.extend(self._build_additional_sections(resume_data['additional_sections']))
            
            # Build PDF
            doc.build(story)
            
            logger.info(f"Generated optimized PDF: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"PDF generation error: {e}")
            raise Exception(f"Failed to generate optimized PDF: {str(e)}")
    
    def _build_header_section(self, resume_data: Dict[str, Any]) -> list:
        """Build header section with contact info"""
        
        story = []
        
        # Name
        name = resume_data.get('name', 'Your Name')
        story.append(Paragraph(name, self.styles['header_name']))
        
        # Professional title
        title = resume_data.get('professional_title', 'Professional Title')
        story.append(Paragraph(title, self.styles['header_contact']))
        
        # Contact information
        contact_info = []
        if resume_data.get('phone'):
            contact_info.append(resume_data['phone'])
        if resume_data.get('email'):
            contact_info.append(resume_data['email'])
        if resume_data.get('location'):
            contact_info.append(resume_data['location'])
        if resume_data.get('linkedin'):
            contact_info.append(resume_data['linkedin'])
        
        if contact_info:
            contact_text = " | ".join(contact_info)
            story.append(Paragraph(contact_text, self.styles['header_contact']))
        
        story.append(Spacer(1, 12))
        
        return story
    
    def _build_summary_section(self, summary_text: str) -> list:
        """Build professional summary section"""
        
        story = []
        story.append(Paragraph("PROFESSIONAL SUMMARY", self.styles['section_header']))
        story.append(Paragraph(summary_text, self.styles['content']))
        story.append(Spacer(1, 12))
        
        return story
    
    def _build_experience_section(self, experience_text: str) -> list:
        """Build experience section"""
        
        story = []
        story.append(Paragraph("PROFESSIONAL EXPERIENCE", self.styles['section_header']))
        
        # Split experience into paragraphs and format
        experience_parts = experience_text.split('\n\n')
        for part in experience_parts:
            if part.strip():
                # Check if it's a bullet point
                if part.strip().startswith('•') or part.strip().startswith('-'):
                    story.append(Paragraph(part, self.styles['bullet_point']))
                else:
                    story.append(Paragraph(part, self.styles['content']))
        
        story.append(Spacer(1, 12))
        
        return story
    
    def _build_skills_section(self, skills_text: str) -> list:
        """Build skills section"""
        
        story = []
        story.append(Paragraph("TECHNICAL SKILLS", self.styles['section_header']))
        story.append(Paragraph(skills_text, self.styles['content']))
        story.append(Spacer(1, 12))
        
        return story
    
    def _build_education_section(self, education_text: str) -> list:
        """Build education section"""
        
        story = []
        story.append(Paragraph("EDUCATION", self.styles['section_header']))
        story.append(Paragraph(education_text, self.styles['content']))
        story.append(Spacer(1, 12))
        
        return story
    
    def _build_additional_sections(self, additional_sections: Dict[str, str]) -> list:
        """Build additional sections"""
        
        story = []
        
        for section_name, section_content in additional_sections.items():
            if section_content and section_content.strip():
                # Format section name
                formatted_name = section_name.upper().replace('_', ' ')
                story.append(Paragraph(formatted_name, self.styles['section_header']))
                story.append(Paragraph(section_content, self.styles['content']))
                story.append(Spacer(1, 12))
        
        return story
    
    def create_sample_optimized_resume(self) -> str:
        """Create a sample optimized resume for testing"""
        
        sample_data = {
            'name': 'Sarah Johnson',
            'professional_title': 'Senior Software Engineer',
            'phone': '(555) 123-4567',
            'email': 'sarah.johnson@email.com',
            'location': 'San Francisco, CA',
            'linkedin': 'linkedin.com/in/sarahjohnson',
            'professional_summary': """Results-driven Senior Software Engineer with 6+ years of experience in full-stack development using Python, JavaScript, and React. Proven expertise in cloud platforms (AWS, Azure) with a track record of delivering scalable applications that improved system performance by 40% and reduced operational costs by $200K annually. Strong background in agile methodologies, CI/CD pipelines, and team leadership with demonstrated ability to mentor junior developers and drive technical excellence.""",
            'experience': """SOFTWARE ENGINEER | TechCorp Inc. | San Francisco, CA | 2021 - Present
• Developed and maintained 15+ microservices using Python, Django, and FastAPI, serving 1M+ daily active users
• Implemented automated CI/CD pipelines using Jenkins and Docker, reducing deployment time by 60%
• Led cross-functional team of 8 developers in agile environment, delivering projects 25% ahead of schedule
• Optimized database queries and system architecture, improving application response time by 40%

JUNIOR SOFTWARE ENGINEER | StartupTech | San Francisco, CA | 2019 - 2021
• Built responsive web applications using React, Node.js, and MongoDB for 50K+ users
• Collaborated with UX/UI team to implement user-centered design principles, increasing user engagement by 35%
• Participated in code reviews and maintained 95%+ code coverage through comprehensive testing""",
            'skills': """Programming Languages: Python, JavaScript, TypeScript, SQL, HTML5, CSS3
Frameworks & Libraries: React, Django, Flask, Node.js, Express.js, Redux
Databases: PostgreSQL, MongoDB, Redis, MySQL
Cloud Platforms: AWS (EC2, S3, Lambda, RDS), Azure, Google Cloud Platform
DevOps & Tools: Docker, Kubernetes, Jenkins, Git, Terraform, Linux
Methodologies: Agile, Scrum, Test-Driven Development, Microservices Architecture""",
            'education': """BACHELOR OF SCIENCE IN COMPUTER SCIENCE | University of California, Berkeley | 2019
• Relevant Coursework: Data Structures, Algorithms, Software Engineering, Database Systems
• Senior Project: Machine Learning application for predictive analytics (Python, TensorFlow)
• Academic Honors: Dean's List (3.8 GPA)""",
            'additional_sections': {
                'certifications': """• AWS Certified Solutions Architect - Associate | Amazon Web Services | 2023
• Certified Scrum Master (CSM) | Scrum Alliance | 2022""",
                'projects': """TASK MANAGEMENT API | Personal Project | 2023
• Built RESTful API using Python/FastAPI with JWT authentication and PostgreSQL database
• Implemented automated testing and deployment pipeline, achieving 98% uptime
• GitHub: github.com/sarahjohnson/task-api"""
            }
        }
        
        return self.generate_optimized_pdf(sample_data, "sample_optimized_resume.pdf")

# Test the PDF processor
if __name__ == "__main__":
    processor = PDFResumeProcessor()
    
    try:
        # Create sample resume
        sample_path = processor.create_sample_optimized_resume()
        print(f"✅ Sample optimized resume generated: {sample_path}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

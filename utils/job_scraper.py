"""
Simple Job Scraper - Fallback Implementation
"""
import logging
import random
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class JobScraper:
    """Simple fallback job scraper with mock data"""
    
    def __init__(self):
        self.platforms = ['Indeed', 'LinkedIn', 'Glassdoor', 'Monster', 'ZipRecruiter']
        logger.info("Simple JobScraper initialized")
    
    def search_jobs(self, keywords="", location="", count=10):
        """Search for jobs - returns mock data"""
        try:
            logger.info(f"Searching for jobs: {keywords} in {location}")
            
            # Generate mock job data
            jobs = []
            for i in range(min(count, 20)):  # Limit to 20 jobs
                job = self._generate_mock_job(keywords, location, i)
                jobs.append(job)
            
            logger.info(f"Found {len(jobs)} jobs")
            return jobs
            
        except Exception as e:
            logger.error(f"Error searching jobs: {str(e)}")
            return []
    
    def _generate_mock_job(self, keywords, location, index):
        """Generate a mock job posting"""
        
        # Sample job titles
        job_titles = [
            "Software Engineer", "Data Scientist", "Product Manager", 
            "Full Stack Developer", "DevOps Engineer", "UI/UX Designer",
            "Backend Developer", "Frontend Developer", "Machine Learning Engineer",
            "Sales Manager", "Marketing Specialist", "Business Analyst"
        ]
        
        # Sample companies
        companies = [
            "TechCorp", "DataSoft", "InnovateLabs", "CloudTech", "StartupXYZ",
            "MegaCorp", "DigitalSolutions", "AI Innovations", "WebDev Inc",
            "FutureTech", "GrowthCo", "NextGen Systems"
        ]
        
        # Sample locations
        locations = [
            "New York, NY", "San Francisco, CA", "Seattle, WA", "Austin, TX",
            "Boston, MA", "Chicago, IL", "Denver, CO", "Remote", "Los Angeles, CA"
        ]
        
        # Sample descriptions
        descriptions = [
            "We are looking for a talented professional to join our growing team. You will work on exciting projects and collaborate with cross-functional teams to deliver high-quality solutions.",
            "Join our innovative company and help us build the future of technology. We offer competitive salary, excellent benefits, and opportunities for professional growth.",
            "Seeking an experienced individual to contribute to our mission of creating cutting-edge products. Must have strong problem-solving skills and passion for technology.",
            "Great opportunity to work with a dynamic team on challenging projects. We value creativity, collaboration, and continuous learning.",
            "Looking for a motivated professional to help drive our business forward. Excellent communication skills and ability to work in a fast-paced environment required."
        ]
        
        # Generate job data
        title = random.choice(job_titles)
        if keywords:
            # Try to match keywords
            if any(keyword.lower() in title.lower() for keyword in keywords.split()):
                pass  # Keep the title
            else:
                title = f"{keywords} {title}"
        
        company = random.choice(companies)
        job_location = location if location else random.choice(locations)
        description = random.choice(descriptions)
        
        # Generate salary
        salary_ranges = [
            (50000, 80000), (80000, 120000), (120000, 180000), (180000, 250000)
        ]
        salary_range = random.choice(salary_ranges)
        salary = random.randint(salary_range[0], salary_range[1])
        
        # Generate date
        days_ago = random.randint(1, 30)
        date_posted = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        return {
            'id': f"job_{index}_{random.randint(1000, 9999)}",
            'title': title,
            'company': company,
            'location': job_location,
            'description': description,
            'salary': f"{salary:,}",
            'salary_min': salary_range[0],
            'salary_max': salary_range[1],
            'date_posted': date_posted,
            'job_type': random.choice(['Full-time', 'Part-time', 'Contract', 'Remote']),
            'experience_level': random.choice(['Entry', 'Mid', 'Senior', 'Executive']),
            'apply_url': f"https://example.com/apply/{index}",
            'source': random.choice(self.platforms),
            'requirements': [
                "Bachelor's degree or equivalent experience",
                "Strong communication skills",
                "Ability to work in a team environment",
                "Problem-solving abilities"
            ],
            'benefits': [
                "Health insurance",
                "401(k) matching",
                "Flexible work hours",
                "Professional development opportunities"
            ]
        }
    
    def get_job_details(self, job_id):
        """Get detailed job information"""
        try:
            # Mock implementation
            return {
                'id': job_id,
                'detailed_description': "This is a detailed job description with comprehensive information about the role, responsibilities, and requirements.",
                'company_info': "Leading technology company with global presence.",
                'interview_process': "Initial screening, technical interview, final interview",
                'last_updated': datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error getting job details: {str(e)}")
            return None

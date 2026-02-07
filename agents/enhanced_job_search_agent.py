"""
Simple Job Search Agent - Fallback Implementation
"""
import logging
from utils.job_scraper import JobScraper
from utils.advanced_euri_client import AdvancedEuriClient

logger = logging.getLogger(__name__)

class EnhancedJobSearchAgent:
    """Simple fallback job search agent"""
    
    def __init__(self):
        self.job_scraper = JobScraper()
        self.ai_client = AdvancedEuriClient()
        logger.info("Simple EnhancedJobSearchAgent initialized")
    
    def search_jobs(self, resume_data=None, keywords="", location="", platforms=None, count=10):
        """Search for jobs"""
        try:
            if platforms is None:
                platforms = ['Indeed', 'LinkedIn', 'Glassdoor']
            
            logger.info(f"Searching for jobs: {keywords} in {location}")
            
            # Use job scraper to get jobs
            jobs = self.job_scraper.search_jobs(keywords, location, count)
            
            # If we have resume data, we could potentially rank/filter jobs
            if resume_data and jobs:
                jobs = self._rank_jobs_by_relevance(jobs, resume_data)
            
            logger.info(f"Found {len(jobs)} jobs from {len(platforms)} platforms")
            return jobs
            
        except Exception as e:
            logger.error(f"Error searching jobs: {str(e)}")
            return []
    
    def _rank_jobs_by_relevance(self, jobs, resume_data):
        """Rank jobs by relevance to resume"""
        try:
            resume_skills = resume_data.get('skills', [])
            resume_text = resume_data.get('full_text', '').lower()
            
            for job in jobs:
                relevance_score = 0
                job_text = f"{job['title']} {job['description']}".lower()
                
                # Check skill matches
                for skill in resume_skills:
                    if skill.lower() in job_text:
                        relevance_score += 10
                
                # Check for keywords in resume
                if any(word in job_text for word in resume_text.split()[:20]):
                    relevance_score += 5
                
                job['relevance_score'] = relevance_score
            
            # Sort by relevance score
            return sorted(jobs, key=lambda x: x.get('relevance_score', 0), reverse=True)
            
        except Exception as e:
            logger.error(f"Error ranking jobs: {str(e)}")
            return jobs
    
    def get_job_recommendations(self, resume_data, count=5):
        """Get personalized job recommendations"""
        try:
            if not resume_data:
                return []
            
            # Extract skills and experience from resume
            skills = resume_data.get('skills', [])
            experience = resume_data.get('experience', [])
            
            # Generate search terms based on resume
            search_terms = []
            if skills:
                search_terms.extend(skills[:3])  # Top 3 skills
            
            # Search for jobs
            recommendations = []
            for term in search_terms:
                jobs = self.search_jobs(
                    resume_data=resume_data,
                    keywords=term,
                    location="Remote",
                    count=3
                )
                recommendations.extend(jobs)
            
            # Remove duplicates and limit results
            seen_jobs = set()
            unique_recommendations = []
            for job in recommendations:
                job_key = (job['title'], job['company'])
                if job_key not in seen_jobs:
                    seen_jobs.add(job_key)
                    unique_recommendations.append(job)
            
            return unique_recommendations[:count]
            
        except Exception as e:
            logger.error(f"Error getting job recommendations: {str(e)}")
            return []

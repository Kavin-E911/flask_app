#!/usr/bin/env python3
"""
Test script for the ATS Resume Analysis System
"""

import sys
import os

# Add the parent directory to sys.path to import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'jobsearch agent', 'job_search_assistant'))

from utils.ats_analyzer import ATSAnalyzer
from utils.resume_template_generator import ResumeTemplateGenerator

def test_ats_analyzer():
    """Test the ATS analyzer functionality"""
    print("🔍 Testing ATS Analyzer...")
    
    # Initialize the analyzer
    analyzer = ATSAnalyzer()
    
    # Sample resume content for testing
    sample_resume = """
    John Doe
    Software Engineer
    
    Experience:
    - 5 years of experience in Python development
    - Worked with Django, Flask, and FastAPI
    - Database experience with PostgreSQL and MongoDB
    - CI/CD pipelines using Jenkins and Docker
    
    Education:
    Bachelor's in Computer Science
    
    Skills:
    Python, JavaScript, React, Node.js, AWS, Docker, Kubernetes
    """
    
    # Sample job description
    job_description = """
    We are looking for a Senior Software Engineer with:
    - 3+ years of Python experience
    - Experience with web frameworks like Django or Flask
    - Knowledge of cloud platforms (AWS preferred)
    - Database design and optimization skills
    - CI/CD and DevOps experience
    """
    
    try:
        # Test basic analysis
        print("📊 Running basic ATS analysis...")
        result = analyzer.analyze_resume(sample_resume)
        print(f"✅ Basic analysis score: {result['ats_score']}/100")
        
        # Test with job description
        print("📊 Running analysis with job description...")
        result_with_job = analyzer.analyze_resume(sample_resume, job_description)
        print(f"✅ Analysis with job match score: {result_with_job['ats_score']}/100")
        if result_with_job.get('job_match_analysis'):
            print(f"📈 Job match available: {len(result_with_job['job_match_analysis'])} components")
        
        # Test quick check
        print("⚡ Running quick ATS check...")
        quick_result = analyzer.quick_ats_check(sample_resume)
        print(f"✅ Quick check score: {quick_result['score']}/100")
        
        return True
        
    except Exception as e:
        print(f"❌ ATS Analyzer test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_resume_template_generator():
    """Test the resume template generator"""
    print("\n🎨 Testing Resume Template Generator...")
    
    try:
        # Initialize the generator
        generator = ResumeTemplateGenerator()
        
        # Test template generation
        print("📄 Generating Software Engineer template...")
        user_data = {
            "name": "Jane Smith",
            "email": "jane.smith@email.com",
            "phone": "(555) 123-4567",
            "experience_years": 5,
            "skills": ["Python", "Django", "React", "AWS"],
            "previous_roles": ["Junior Developer", "Software Developer"]
        }
        
        job_description = """
        We are looking for a Software Engineer with Python experience.
        Must have experience with Django and React.
        AWS experience preferred.
        """
        
        template = generator.generate_optimized_resume(
            user_data, job_description, "software_engineer"
        )
        
        print(f"✅ Template generated successfully")
        print(f"🎯 Target ATS score: {template.get('ats_optimization_score', 'N/A')}")
        print(f"🔑 Keywords integrated: {len(template.get('keyword_integration', []))}")
        
        return True
        
    except Exception as e:
        print(f"❌ Resume Template Generator test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_integration():
    """Test the integration between ATS analyzer and template generator"""
    print("\n🔗 Testing Integration...")
    
    try:
        analyzer = ATSAnalyzer()
        generator = ResumeTemplateGenerator()
        
        # Low-scoring resume for optimization
        low_score_resume = """
        Name: Bob Johnson
        Job: Programmer
        
        I worked at some companies doing programming stuff.
        I know some languages.
        """
        
        # Analyze the resume
        analysis = analyzer.analyze_resume(low_score_resume)
        print(f"📊 Initial score: {analysis['ats_score']}/100")
        
        if analysis['ats_score'] < 80:
            print("🔧 Score is below 80, generating optimized template...")
            
            # Generate optimized template
            optimized_data = generator.generate_optimized_resume(
                {
                    "name": "Bob Johnson",
                    "email": "bob.johnson@email.com",
                    "phone": "(555) 987-6543",
                    "experience_years": 3,
                    "skills": ["Python", "JavaScript", "SQL"],
                    "previous_roles": ["Developer", "Programmer"]
                },
                "Software Engineer position requiring Python and JavaScript experience",
                "software_engineer"
            )
            
            # Create a simple optimized resume text for testing
            optimized_text = f"""
            Bob Johnson
            Software Engineer
            bob.johnson@email.com | (555) 987-6543
            
            PROFESSIONAL SUMMARY
            {optimized_data['professional_summary']}
            
            EXPERIENCE
            Software Developer - Previous Company (2020-2023)
            • Developed applications using Python and JavaScript
            • Worked on database optimization with SQL
            • Collaborated with cross-functional teams
            
            SKILLS
            {', '.join(['Python', 'JavaScript', 'SQL', 'Git', 'Agile'])}
            
            EDUCATION
            Bachelor's Degree in Computer Science
            """
            
            # Analyze the optimized version
            optimized_analysis = analyzer.analyze_resume(optimized_text)
            print(f"📈 Optimized score: {optimized_analysis['ats_score']}/100")
            
            improvement = optimized_analysis['ats_score'] - analysis['ats_score']
            print(f"🚀 Improvement: +{improvement} points")
            
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🚀 Starting ATS System Tests")
    print("=" * 50)
    
    # Run all tests
    tests = [
        ("ATS Analyzer", test_ats_analyzer),
        ("Resume Template Generator", test_resume_template_generator),
        ("Integration", test_integration)
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name} test...")
        try:
            if test_func():
                print(f"✅ {test_name} test PASSED")
                passed += 1
            else:
                print(f"❌ {test_name} test FAILED")
                failed += 1
        except Exception as e:
            print(f"❌ {test_name} test FAILED with exception: {e}")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All tests passed! ATS system is ready for use.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

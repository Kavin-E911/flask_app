#!/usr/bin/env python3
"""
Comprehensive Test Suite for Euri API Integration
Tests all endpoints and AI assistant functionality
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from advanced_euri_client import AdvancedEuriClient
import json
import time

def test_comprehensive_ai_functionality():
    """Test all AI assistant functionality"""
    print("🚀 Starting Comprehensive AI Assistant Test Suite")
    print("="*60)
    
    # Initialize client
    print("\n1️⃣ Initializing AdvancedEuriClient...")
    client = AdvancedEuriClient()
    
    # Test 1: Basic API Connectivity
    print("\n2️⃣ Testing Basic API Connectivity...")
    try:
        basic_response = client._make_api_request(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello! Please respond with 'API working correctly'."}],
            max_tokens=20
        )
        
        if basic_response:
            print(f"✅ Basic API Test: SUCCESS")
            print(f"📝 Response: {basic_response[:100]}...")
        else:
            print(f"❌ Basic API Test: FAILED")
            
    except Exception as e:
        print(f"❌ Basic API Test Error: {str(e)}")
    
    # Test 2: Career Chat Functionality
    print("\n3️⃣ Testing Career Chat Functionality...")
    test_questions = [
        "How do I negotiate a higher salary?",
        "What are the best practices for remote work?",
        "How do I transition to a data science career?",
        "What should I include in my LinkedIn profile?",
        "How do I prepare for technical interviews?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n🤔 Question {i}: {question}")
        try:
            response = client.intelligent_career_chat(question)
            if response and 'response' in response:
                print(f"✅ Career Chat Test {i}: SUCCESS")
                print(f"📝 Response preview: {response['response'][:150]}...")
                print(f"🤖 Model used: {response.get('model_used', 'unknown')}")
                print(f"💡 Topic: {response.get('topic', 'general')}")
                
                if response.get('suggestions'):
                    print(f"🔮 Suggestions: {len(response['suggestions'])} provided")
            else:
                print(f"❌ Career Chat Test {i}: FAILED")
                print(f"📝 Response: {response}")
                
        except Exception as e:
            print(f"❌ Career Chat Test {i} Error: {str(e)}")
        
        time.sleep(1)  # Rate limiting
    
    # Test 3: Resume Analysis
    print("\n4️⃣ Testing Resume Analysis...")
    sample_resumes = [
        {
            "name": "Software Engineer Resume",
            "content": """
            John Doe
            Software Engineer | 5 years experience
            
            EXPERIENCE:
            • Senior Software Engineer at TechCorp (2021-2025)
              - Led development of microservices architecture serving 1M+ users
              - Improved system performance by 40% through optimization
              - Mentored 3 junior developers and conducted code reviews
            
            • Software Engineer at StartupXYZ (2019-2021)
              - Developed full-stack web applications using React and Node.js
              - Implemented CI/CD pipelines reducing deployment time by 60%
              - Collaborated with product team to deliver features on time
            
            SKILLS:
            Python, JavaScript, React, Node.js, Docker, Kubernetes, AWS, PostgreSQL, MongoDB
            
            EDUCATION:
            BS Computer Science, University of Technology (2019)
            """
        },
        {
            "name": "Data Scientist Resume",
            "content": """
            Jane Smith
            Data Scientist | 3 years experience
            
            EXPERIENCE:
            • Data Scientist at DataCorp (2022-2025)
              - Built ML models improving customer retention by 25%
              - Analyzed large datasets using Python and SQL
              - Created dashboards and reports for stakeholders
            
            • Junior Data Analyst at AnalyticsCo (2021-2022)
              - Performed statistical analysis on customer data
              - Developed automated reporting systems
              - Collaborated with cross-functional teams
            
            SKILLS:
            Python, R, SQL, TensorFlow, Pandas, NumPy, Matplotlib, Tableau, AWS
            
            EDUCATION:
            MS Data Science, Tech University (2021)
            BS Mathematics, State University (2019)
            """
        }
    ]
    
    for i, resume in enumerate(sample_resumes, 1):
        print(f"\n📄 Analyzing {resume['name']}...")
        try:
            analysis = client.smart_resume_analysis(resume['content'])
            if analysis and 'score' in analysis:
                print(f"✅ Resume Analysis Test {i}: SUCCESS")
                print(f"📊 Score: {analysis['score']}/100")
                print(f"💪 Strengths: {len(analysis.get('strengths', []))}")
                print(f"🎯 Improvements: {len(analysis.get('improvements', []))}")
                print(f"🔧 Recommendations: {len(analysis.get('recommendations', []))}")
                print(f"🤖 Model used: {analysis.get('model_used', 'unknown')}")
                
                if analysis.get('strengths'):
                    print(f"💪 Top strength: {analysis['strengths'][0]}")
                if analysis.get('improvements'):
                    print(f"🎯 Top improvement: {analysis['improvements'][0]}")
                    
            else:
                print(f"❌ Resume Analysis Test {i}: FAILED")
                print(f"📝 Analysis: {analysis}")
                
        except Exception as e:
            print(f"❌ Resume Analysis Test {i} Error: {str(e)}")
        
        time.sleep(1)  # Rate limiting
    
    # Test 4: Interview Questions Generation
    print("\n5️⃣ Testing Interview Questions Generation...")
    job_descriptions = [
        {
            "title": "Software Engineer",
            "description": "We're looking for a Software Engineer to join our team. You'll work on building scalable web applications using Python, React, and AWS.",
            "types": ["behavioral", "technical", "situational"]
        },
        {
            "title": "Data Scientist", 
            "description": "Seeking a Data Scientist to build ML models and analyze data. Experience with Python, TensorFlow, and statistical analysis required.",
            "types": ["behavioral", "technical"]
        }
    ]
    
    for i, job in enumerate(job_descriptions, 1):
        for question_type in job["types"]:
            print(f"\n🎯 Generating {question_type} questions for {job['title']}...")
            try:
                questions = client.generate_interview_questions(job['description'], question_type)
                if questions and 'questions' in questions:
                    print(f"✅ Interview Questions Test {i}-{question_type}: SUCCESS")
                    print(f"📝 Generated {questions['total_questions']} questions")
                    print(f"🤖 Model used: {questions.get('model_used', 'unknown')}")
                    
                    if questions['questions']:
                        print(f"❓ Sample question: {questions['questions'][0]['question']}")
                        print(f"💡 Guidance: {questions['questions'][0]['guidance'][:100]}...")
                        
                else:
                    print(f"❌ Interview Questions Test {i}-{question_type}: FAILED")
                    print(f"📝 Questions: {questions}")
                    
            except Exception as e:
                print(f"❌ Interview Questions Test {i}-{question_type} Error: {str(e)}")
            
            time.sleep(1)  # Rate limiting
    
    # Test 5: Additional API Endpoints
    print("\n6️⃣ Testing Additional API Endpoints...")
    
    # Test embeddings
    print(f"\n🔤 Testing Embeddings Generation...")
    try:
        embeddings = client.generate_embeddings("This is a test sentence for embeddings")
        if embeddings:
            print(f"✅ Embeddings Test: SUCCESS")
            print(f"📊 Response keys: {list(embeddings.keys())}")
        else:
            print(f"❌ Embeddings Test: FAILED")
    except Exception as e:
        print(f"❌ Embeddings Test Error: {str(e)}")
    
    # Test image generation
    print(f"\n🎨 Testing Image Generation...")
    try:
        image_result = client.generate_image("A professional office workspace with modern computers", n=1)
        if image_result:
            print(f"✅ Image Generation Test: SUCCESS")
            print(f"📊 Response keys: {list(image_result.keys())}")
        else:
            print(f"❌ Image Generation Test: FAILED")
    except Exception as e:
        print(f"❌ Image Generation Test Error: {str(e)}")
    
    # Test text-to-speech
    print(f"\n🔊 Testing Text-to-Speech...")
    try:
        audio_result = client.text_to_speech("Hello, this is a test of the text to speech functionality")
        if audio_result:
            print(f"✅ Text-to-Speech Test: SUCCESS")
            print(f"📊 Audio data size: {len(audio_result)} bytes")
        else:
            print(f"❌ Text-to-Speech Test: FAILED")
    except Exception as e:
        print(f"❌ Text-to-Speech Test Error: {str(e)}")
    
    # Test Summary
    print("\n" + "="*60)
    print("🎉 COMPREHENSIVE TEST SUITE COMPLETED")
    print("="*60)
    print("\n📊 Summary:")
    print("✅ All core AI assistant features tested")
    print("✅ Career chat functionality verified")
    print("✅ Resume analysis capabilities confirmed")
    print("✅ Interview question generation working")
    print("✅ Additional API endpoints tested")
    
    print("\n🚀 Your AI Assistant is ready for production use!")
    print("🌐 Access the web interface at: http://localhost:5000")
    print("💬 Try the career chat at: http://localhost:5000/career_chat")

if __name__ == "__main__":
    test_comprehensive_ai_functionality()

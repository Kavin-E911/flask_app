#!/usr/bin/env python3
"""
Test script for AI client functionality
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from advanced_euri_client import AdvancedEuriClient

def test_ai_client():
    """Test AI client functionality"""
    print("Testing AI Client...")
    
    # Initialize client
    client = AdvancedEuriClient()
    
    # Test 1: Career Chat
    print("\n1. Testing Career Chat:")
    response = client.intelligent_career_chat("How do I negotiate a higher salary?")
    print(f"Response type: {type(response)}")
    print(f"Response keys: {response.keys() if isinstance(response, dict) else 'Not a dict'}")
    
    if isinstance(response, dict) and 'response' in response:
        print(f"Response preview: {response['response'][:200]}...")
        print(f"Model used: {response.get('model_used', 'unknown')}")
    else:
        print(f"Unexpected response format: {response}")
    
    # Test 2: Resume Analysis
    print("\n2. Testing Resume Analysis:")
    sample_resume = """
    John Doe
    Software Engineer
    
    Experience:
    - Led development of web applications using Python and React
    - Managed team of 5 developers
    - Improved system performance by 40%
    
    Skills: Python, JavaScript, React, Django, AWS, Docker
    
    Education: BS Computer Science
    """
    
    analysis = client.smart_resume_analysis(sample_resume)
    print(f"Analysis type: {type(analysis)}")
    print(f"Analysis keys: {analysis.keys() if isinstance(analysis, dict) else 'Not a dict'}")
    
    if isinstance(analysis, dict) and 'score' in analysis:
        print(f"Score: {analysis['score']}/100")
        print(f"Strengths: {len(analysis.get('strengths', []))}")
        print(f"Improvements: {len(analysis.get('improvements', []))}")
    else:
        print(f"Unexpected analysis format: {analysis}")
    
    # Test 3: Interview Questions
    print("\n3. Testing Interview Questions:")
    job_desc = "Software Engineer position requiring Python, Django, and AWS experience"
    questions = client.generate_interview_questions(job_desc, 'behavioral')
    print(f"Questions type: {type(questions)}")
    print(f"Questions keys: {questions.keys() if isinstance(questions, dict) else 'Not a dict'}")
    
    if isinstance(questions, dict) and 'questions' in questions:
        print(f"Number of questions: {len(questions['questions'])}")
        print(f"First question: {questions['questions'][0]['question'][:100]}...")
    else:
        print(f"Unexpected questions format: {questions}")
    
    print("\nAI Client test completed!")

if __name__ == "__main__":
    test_ai_client()

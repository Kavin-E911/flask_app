#!/usr/bin/env python3
"""
Quick test to verify Flask app can start
"""

import sys
import os

# Test basic imports
try:
    print("🔍 Testing basic imports...")
    from app import app
    print("✅ Flask app imported successfully")
    
    from utils.ats_analyzer import ATSAnalyzer
    print("✅ ATS Analyzer imported successfully")
    
    from utils.resume_template_generator import ResumeTemplateGenerator
    print("✅ Resume Template Generator imported successfully")
    
    # Test basic functionality
    analyzer = ATSAnalyzer()
    generator = ResumeTemplateGenerator()
    
    print("✅ All components initialized successfully")
    
    # Test a quick analysis
    test_resume = "John Doe\nSoftware Engineer\ntest@email.com\n\nExperience with Python and JavaScript"
    result = analyzer.quick_ats_check(test_resume)
    print(f"✅ Quick ATS check working: {result['score']}/100")
    
    print("\n🎉 All systems ready! Flask app should start successfully.")
    print("🚀 You can now run: python app.py")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

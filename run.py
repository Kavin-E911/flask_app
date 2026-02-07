#!/usr/bin/env python3
"""
Flask Application Runner
Run the Job Search Assistant Flask web application
"""

import os
import sys
from pathlib import Path

# Add the project directory to the Python path
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

# Import the Flask app
from app import app

if __name__ == '__main__':
    # Set environment variables
    os.environ['FLASK_ENV'] = 'development'
    os.environ['FLASK_DEBUG'] = '1'
    
    # Run the Flask app
    print("🚀 Starting Job Search Assistant Flask Application...")
    print("📱 Application will be available at: http://localhost:5000")
    print("🔗 Dashboard: http://localhost:5000/")
    print("💼 Job Search: http://localhost:5000/job_search")
    print("📄 Resume Analysis: http://localhost:5000/resume_analysis")
    print("🎤 Interview Prep: http://localhost:5000/interview_prep")
    print("💬 Career Chat: http://localhost:5000/career_chat")
    print("🔖 Saved Jobs: http://localhost:5000/saved_jobs")
    print("\n" + "="*60)
    
    # Run the app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True,
        threaded=True
    )

#!/usr/bin/env python3
"""
Simple startup script for the Flask Job Search Assistant
"""

import os
import sys

# Add the current directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

try:
    from app import app
    print("🚀 Starting Flask Job Search Assistant...")
    print("🌐 Access the application at: http://localhost:5000")
    print("📝 Features available:")
    print("   - AI Career Chat Assistant")
    print("   - Resume Analysis & Optimization")
    print("   - Interview Preparation")
    print("   - Job Search Strategies")
    print("   - Skill Development Recommendations")
    print("")
    print("Press Ctrl+C to stop the server")
    
    # Start the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Make sure all dependencies are installed:")
    print("pip install -r requirements.txt")
    
except Exception as e:
    print(f"❌ Error starting application: {e}")
    import traceback
    traceback.print_exc()

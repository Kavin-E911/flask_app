#!/usr/bin/env python3
"""
Test Euri API Connection with Official Documentation
"""
import requests
import json

def test_euri_api():
    """Test the Euri API with the official endpoint"""
    
    api_key = "euri-2b48a7d2a891efb879331b6d82c9defee94f56867f277352c513da2dfd214a83"
    
    # Official endpoint from documentation
    endpoint = "https://api.euron.one/api/v1/euri/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Test different models
    test_models = [
        "gpt-4o",
        "gpt-4-turbo", 
        "gpt-4",
        "gpt-3.5-turbo",
        "claude-3-5-sonnet-20240620",
        "claude-3-opus-20240229",
        "gemini-1.5-pro"
    ]
    
    print(f"🔍 Testing official Euri API endpoint: {endpoint}")
    print(f"🔑 API Key: {api_key[:15]}...")
    
    for model in test_models:
        print(f"\n🤖 Testing model: {model}")
        
        payload = {
            "model": model,
            "messages": [
                {"role": "user", "content": "Hello, this is a test message. Please respond briefly."}
            ],
            "max_tokens": 50,
            "temperature": 0.7
        }
        
        try:
            response = requests.post(endpoint, headers=headers, json=payload, timeout=30)
            print(f"📊 Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ SUCCESS!")
                print(f"📝 Response keys: {list(data.keys())}")
                
                if 'choices' in data and len(data['choices']) > 0:
                    choice = data['choices'][0]
                    if 'message' in choice:
                        content = choice['message']['content']
                        print(f"💬 Response: {content[:100]}...")
                    elif 'text' in choice:
                        content = choice['text']
                        print(f"💬 Response: {content[:100]}...")
                    else:
                        print(f"💬 Choice format: {choice}")
                        
                elif 'response' in data:
                    content = data['response']
                    print(f"💬 Response: {content[:100]}...")
                    
                else:
                    print(f"💬 Full response: {data}")
                
                # Test successful - model works
                print(f"🎉 Model {model} is working correctly!")
                break
                
            else:
                try:
                    error_data = response.json()
                    print(f"❌ Error: {error_data}")
                except:
                    print(f"❌ Error: {response.text}")
                    
        except requests.exceptions.Timeout:
            print(f"⏱️ Timeout error")
            
        except requests.exceptions.RequestException as e:
            print(f"🌐 Network error: {str(e)}")
            
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")
    
    print("\n" + "="*50)
    print("🧪 Testing other Euri API endpoints...")
    
    # Test embeddings endpoint
    print(f"\n🔍 Testing embeddings endpoint...")
    embeddings_endpoint = "https://api.euron.one/api/v1/euri/embeddings"
    embeddings_payload = {
        "input": "Hello world",
        "model": "text-embedding-3-small"
    }
    
    try:
        response = requests.post(embeddings_endpoint, headers=headers, json=embeddings_payload, timeout=30)
        print(f"📊 Embeddings Status: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ Embeddings API working!")
        else:
            print(f"❌ Embeddings Error: {response.text}")
    except Exception as e:
        print(f"❌ Embeddings Error: {str(e)}")
    
    # Test text-to-speech endpoint
    print(f"\n🔍 Testing text-to-speech endpoint...")
    tts_endpoint = "https://api.euron.one/api/v1/euri/audio/speech"
    tts_payload = {
        "input": "Hello, this is a test message",
        "model": "playai-tts",
        "voice": "Fritz-PlayAI"
    }
    
    try:
        response = requests.post(tts_endpoint, headers=headers, json=tts_payload, timeout=30)
        print(f"📊 TTS Status: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ Text-to-Speech API working!")
        else:
            print(f"❌ TTS Error: {response.text}")
    except Exception as e:
        print(f"❌ TTS Error: {str(e)}")
    
    print("\n🎯 Test complete!")

if __name__ == "__main__":
    test_euri_api()

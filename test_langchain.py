"""
Test script to verify Langchain is working with OpenAI
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# Load environment variables from .env file
load_dotenv()

def test_langchain_openai():
    """Test basic Langchain functionality with OpenAI"""
    
    # Initialize the ChatOpenAI model
    model = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create a simple test message
    message = HumanMessage(content="Say 'Langchain is working!' in a friendly way.")
    
    # Send the message and get the response
    response = model.invoke([message])
    
    print("✓ Langchain with OpenAI is working!")
    print(f"Response: {response.content}")
    
    return True

if __name__ == "__main__":
    try:
        test_langchain_openai()
    except Exception as e:
        print(f"✗ Error testing Langchain: {e}")

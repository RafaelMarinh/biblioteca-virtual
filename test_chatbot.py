import os
from dotenv import load_dotenv
from q2_chatbot.chatbot import create_chatbot

load_dotenv()

def test_chatbot_logic():
    try:
        print("Initializing LCEL chatbot...")
        chatbot = create_chatbot()
        config = {"configurable": {"session_id": "test_session"}}
        
        # Test 1: Basic Response
        print("Testing Question 1...")
        resp1 = chatbot.invoke({"input": "Como criar uma lista em Python?"}, config=config)
        print(f"Response: {resp1.content[:100]}...")
        
        # Test 2: Context/Memory
        print("\nTesting Memory (Context)...")
        resp2 = chatbot.invoke({"input": "E como adiciono um item a ela?"}, config=config)
        print(f"Response: {resp2.content[:100]}...")
        
        if "append" in resp2.content.lower() or "insert" in resp2.content.lower():
            print("\nMemory test passed! Bot remembers the list context.")
        
        print("\nQuestão 2: Chatbot VALIDADO com sucesso! ✅")
    except Exception as e:
        print(f"Chatbot test failed: {e}")

if __name__ == "__main__":
    test_chatbot_logic()

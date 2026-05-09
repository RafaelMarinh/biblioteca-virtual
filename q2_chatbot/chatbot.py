import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# In-memory storage for session histories
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

def create_chatbot():
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7, openai_api_key=api_key)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert Python programming assistant. Help users learn Python with clear explanations and code examples."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    # Modern Chain using LCEL
    chain = prompt | llm
    
    # Wrap with history management
    with_message_history = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="history",
    )
    
    return with_message_history

def run_chatbot():
    print("=" * 60)
    print("Python Programming Chatbot (powered by GPT-4) - LCEL Version")
    print("=" * 60)
    print("\nI'm here to help you with Python! Type 'sair' to quit.\n")
    
    chatbot = create_chatbot()
    config = {"configurable": {"session_id": "default_user"}}
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit", "sair"]:
                print("\nGoodbye! 👋")
                break
            if not user_input: continue
            
            response = chatbot.invoke({"input": user_input}, config=config)
            print(f"\nBot: {response.content}\n")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    run_chatbot()

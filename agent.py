"""
E-commerce Customer Support Agent using LangChain.
Compatible with old openai 0.28.1 and old langchain 0.0.309
"""

import os
from langchain.agents import AgentExecutor, initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory

# Import tool functions
from tools import (
    calculator_tool,
    web_search_tool,
    order_status_tool,
    product_search_tool,
    faq_tool
)


class EcommerceAgent:
    """
    LangChain-powered customer support agent for e-commerce.
    Works with old openai 0.28.1 package.
    """
    
    def __init__(self, api_key: str = None, model: str = "gpt-4o-mini", temperature: float = 0):
        """
        Initialize the agent.
        
        Args:
            api_key: OpenAI API key
            model: LLM model to use
            temperature: LLM temperature
        """
        # Set API key for old openai
        if api_key:
            os.environ['OPENAI_API_KEY'] = api_key
        elif 'OPENAI_API_KEY' not in os.environ:
            raise ValueError("OpenAI API key not provided and not found in environment")
        
        # Initialize LLM (old openai 0.28.1 compatible)
        self.llm = ChatOpenAI(
            model_name=model,
            temperature=temperature,
            openai_api_key=os.environ['OPENAI_API_KEY']
        )
        
        # Define tools
        self.tools = self._create_tools()
        
        # Create memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Create agent
        self.agent_executor = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10
        )
    
    def _create_tools(self) -> list:
        """Create LangChain Tool objects."""
        tools = [
            Tool(
                name="calculator",
                func=lambda x: calculator_tool(*x.split(',')),
                description="""Perform mathematical calculations. 
                Input format: 'operation,number1,number2'
                Example: 'add,5,3' or 'multiply,10,0.15'
                Operations: add, subtract, multiply, divide"""
            ),
            Tool(
                name="web_search",
                func=web_search_tool,
                description="""Search the web for current information using DuckDuckGo.
                Use this for: latest prices, reviews, news, comparisons.
                Input: search query as string"""
            ),
            Tool(
                name="order_status",
                func=order_status_tool,
                description="""Check order status and tracking information.
                Input: order ID (just the number, e.g., '12345')
                Returns: order details, status, delivery date, tracking ID"""
            ),
            Tool(
                name="product_search",
                func=product_search_tool,
                description="""Search for products in inventory.
                Input: product name or keyword (e.g., 'iPhone', 'laptop', 'AirPods')
                Returns: matching products with price, stock, description"""
            ),
            Tool(
                name="faq",
                func=faq_tool,
                description="""Search FAQ database for company policies and common questions.
                Use for: return policy, shipping, payment, warranty questions.
                Input: question or keyword"""
            )
        ]
        return tools
    
    def run(self, query: str) -> str:
        """
        Process a user query.
        
        Args:
            query: User's question or request
        
        Returns:
            Agent's response
        """
        try:
            # Old langchain uses .run() not .invoke()
            result = self.agent_executor.run(query)
            return result
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def clear_memory(self):
        """Clear conversation history."""
        self.memory.clear()
        print("🗑️ Conversation memory cleared")
    
    def get_memory(self) -> list:
        """Get current conversation history."""
        return self.memory.chat_memory.messages


def create_agent(api_key: str = None) -> EcommerceAgent:
    """Create agent instance."""
    return EcommerceAgent(api_key=api_key)


# Example usage
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    # Create agent
    print("🔧 Initializing agent...")
    agent = create_agent()
    print("✅ Agent ready!\n")
    
    # Test queries
    print("🧪 Testing E-commerce Agent\n")
    
    # Test 1
    print("Test 1: Order Status")
    print("-" * 60)
    response = agent.run("What's the status of order #12345?")
    print(f"\n✅ Response: {response}\n")
    
    # Test 2
    print("\nTest 2: Product Search")
    print("-" * 60)
    response = agent.run("Do you have iPhone 15 in stock?")
    print(f"\n✅ Response: {response}\n")
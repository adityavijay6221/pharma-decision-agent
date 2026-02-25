from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from tools.sales_tool import analyze_sales_data
from tools.risk_tool import generate_risk_summary
from tools.retrieval_tool import retrieve_context


# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# ---------------- TOOLS ---------------- #

@tool
def sales_analysis_tool(region: str):
    """Analyze pharma sales data for a region and return top SKUs and risks."""
    return analyze_sales_data(region)


@tool
def context_tool(query: str):
    """Retrieve qualitative market and guideline context."""
    return retrieve_context(query)


@tool
def risk_summary_tool(region: str):
    """Generate risk and tradeoff summary."""
    data = analyze_sales_data(region)
    return generate_risk_summary(data["top_skus"], data["risk_items"])


tools = [sales_analysis_tool, context_tool, risk_summary_tool]

# ---------------- PROMPT ---------------- #

prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are a pharma decision intelligence agent.

You MUST:
1. Call the sales tool first
2. Call the risk tool
3. Call the context tool
4. Then produce final recommendation

Output must include:
- Recommended SKUs
- Reasons
- Risks
- Tradeoffs
- Confidence level
"""),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

# ---------------- AGENT ---------------- #

agent = create_tool_calling_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)


def run_agent(question: str, region: str):
    full_query = f"""
Business Question: {question}
Region: {region}
"""

    result = agent_executor.invoke({"input": full_query})
    return result["output"]

if __name__ == "__main__":
    question = "Which SKUs should we prioritize for the next quarter and why?"
    region = "Delhi NCR"

    answer = run_agent(question, region)
    print("\n=== AGENT ANSWER ===")
    print(answer)

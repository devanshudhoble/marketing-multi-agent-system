from google.adk.agents import LlmAgent, SequentialAgent

MODEL = "groq/llama-3.1-8b-instant"

# --------------------------------
# Marketing Analyst Agent
# --------------------------------
marketing_analyst_agent = LlmAgent(
    name="MarketingAnalystAgent",
    model=MODEL,
    description="Analyzes marketing campaign performance and identifies issues.",
    instruction="""
You are a marketing analyst.

Given campaign details:
1. Identify key performance problems
2. Explain possible reasons
3. Summarize insights clearly

Return only analysis insights.
""",
    output_key="analysis_insights"
)

# --------------------------------
# Marketing Strategist Agent
# --------------------------------
marketing_strategist_agent = LlmAgent(
    name="MarketingStrategistAgent",
    model=MODEL,
    description="Creates marketing strategy based on analysis insights.",
    instruction="""
You are a marketing strategist.

Based on the following campaign analysis:
{analysis_insights}

1. Propose improvement strategies
2. Recommend marketing channels
3. Suggest optimization actions

Return a clear action plan.
""",
    output_key="marketing_strategy"
)

# --------------------------------
# Sequential Workflow (Multi-Agent)
# --------------------------------
marketing_workflow_agent = SequentialAgent(
    name="MarketingMultiAgentWorkflow",
    sub_agents=[
        marketing_analyst_agent,
        marketing_strategist_agent
    ],
    description="Sequential execution of marketing analysis and strategy creation"
)

# Root agent (mandatory)
root_agent = marketing_workflow_agent

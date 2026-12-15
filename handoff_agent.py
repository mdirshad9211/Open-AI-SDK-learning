from agents import Agent, Runner
from dotenv import load_dotenv

load_dotenv()




cutting_agent = Agent(
    name="Cutting Agent",
    instructions="""
    You are a cutting expert.
    Analyze cutting techniques, patterns, and provide advice on fabric cutting.
    """,
)

stitching_agent = Agent(
    name="Stitching Agent",
    instructions="""
    You are a stitching expert.
    Analyze stitching techniques, thread choices, and provide advice on sewing.
    """,
)


tailor_agent = Agent(
    name="Tailor Agent",
    instructions="""
    You are a tailor expert.
    Analyze clothing designs, fabric choices, stitching techniques,
    and provide fashion advice.
    """,
    handoff_description="""
    You have two specialist agents available:
    1. Cutting Agent
    2. Stitching Agent
    Use these agents to analyze tailoring-related questions.
    Delegate cutting questions to the Cutting Agent.
    Delegate stitching questions to the Stitching Agent.
    """,
    hand_off_agents=[cutting_agent, stitching_agent]
)



result = Runner.run_sync(tailor_agent, "How do I cut fabric for a blazer?")


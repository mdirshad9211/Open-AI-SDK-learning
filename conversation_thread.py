from agents import Agent, Runner
from dotenv import load_dotenv

load_dotenv()


# 1. Batting Agent
batting_agent = Agent(
    name="Batting Agent",
    instructions="""
    You are a cricket batting expert.
    Analyze batting performance, strike rate,
    runs scored, boundaries and partnerships.
    Provide simple and useful cricket insights.
    """
)


# 2. Bowling Agent
bowling_agent = Agent(
    name="Bowling Agent",
    instructions="""
    You are a cricket bowling expert.
    Analyze bowling performance, economy rate,
    wickets, bowling strategy and overs.
    Provide simple and useful cricket insights.
    """
)


# 3. Match Analysis Agent
match_analysis_agent = Agent(
    name="Match Analysis Agent",
    instructions="""
    You are a cricket match analyst.
    Analyze the overall match situation,
    team performance, winning chances and
    important turning points.
    """
)


# 4. Main Cricket Manager Agent
cricket_manager = Agent(
    name="Cricket Manager",
    instructions="""
    You are the main cricket manager agent.

    You have three specialist agents available:
    1. Batting Agent
    2. Bowling Agent
    3. Match Analysis Agent

    Delegate batting questions to the Batting Agent.
    Delegate bowling questions to the Bowling Agent.
    Delegate overall match analysis to the Match Analysis Agent.

    Combine their responses and provide a clear final answer.
    Do not invent actual match statistics.
    """,
    tools=[
        batting_agent.as_tool(
            tool_name="batting_expert",
            tool_description="Analyze batting performance and batting statistics."
        ),
        bowling_agent.as_tool(
            tool_name="bowling_expert",
            tool_description="Analyze bowling performance and bowling statistics."
        ),
        match_analysis_agent.as_tool(
            tool_name="match_analyst",
            tool_description="Analyze the overall cricket match and team performance."
        )
    ]
)


# 5. Multi-turn Chat Loop (Conversation Thread)
thread = []  # Stores the entire conversation history

print("Cricket Manager is ready! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    # Add your new message to the thread
    thread.append({"role": "user", "content": user_input})

    # Pass the full thread to Runner
    result = Runner.run_sync(cricket_manager, thread)

    print("\nAI:", result.final_output, "\n")

    # Save the updated conversation (user msg + tool calls + AI reply)
    thread = result.to_input_list()
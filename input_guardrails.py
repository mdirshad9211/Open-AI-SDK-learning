from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
from dotenv import load_dotenv

load_dotenv()


# 0. Simple Input Guardrail
@input_guardrail(run_in_parallel=False)
async def cricket_guardrail(ctx, agent, input):
    text = str(input).lower()
    is_cricket = any(word in text for word in ["cricket", "runs", "overs", "wickets", "batting", "bowling"])

    return GuardrailFunctionOutput(
        output_info="Only cricket questions are allowed.",
        tripwire_triggered=not is_cricket,
    )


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
    input_guardrails=[cricket_guardrail],  # <-- Just added this line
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


# Run the main agent
try:
    result = Runner.run_sync(
        cricket_manager,
        """
        Analyze this cricket match:

        India scored 185/6 in 20 overs.
        Rohit Sharma scored 65 runs from 38 balls.
        Virat Kohli scored 45 runs from 30 balls.

        Australia scored 170/8 in 20 overs.
        Pat Cummins took 3 wickets.
        Jasprit Bumrah took 2 wickets.

        Analyze the batting, bowling and overall match performance.
        """
    )
    print(result.final_output)

except InputGuardrailTripwireTriggered as e:
    print("Blocked:", e.guardrail_result.output.output_info)
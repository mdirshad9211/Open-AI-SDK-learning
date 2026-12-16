from agents import Agent, Runner, output_guardrail, GuardrailFunctionOutput, OutputGuardrailTripwireTriggered
from dotenv import load_dotenv

load_dotenv()


# 0. Simple Output Guardrail
@output_guardrail
async def safety_output_guardrail(ctx, agent, output):
    text = str(output).lower()
    has_unsafe_advice = any(word in text for word in ["skip permit", "skip inspection", "ignore safety"])

    return GuardrailFunctionOutput(
        output_info="Output contained unsafe construction advice.",
        tripwire_triggered=has_unsafe_advice,
    )


# 1. Construction Agent
construction_agent = Agent(
    name="Construction Agent",
    instructions="""
    You are a construction expert.
    Analyze construction projects, materials, costs,
    timelines, and safety measures.
    Provide simple and useful construction insights.
    """,
    output_guardrails=[safety_output_guardrail],  # <-- Attached here
)


# 2. Run the agent
try:
    result = Runner.run_sync(
        construction_agent,
        """
        Analyze this construction project:
        The project involves building a 10-story office building with a total area of 50,000 square feet.
        The construction will take 18 months to complete.
        The budget for the project is $2,000,000.
        """
    )
    print(result.final_output)

except OutputGuardrailTripwireTriggered as e:
    print("Blocked:", e.guardrail_result.output.output_info)
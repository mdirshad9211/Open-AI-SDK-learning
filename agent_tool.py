from agents import Agent, Runner, FunctionTool 
from dotenv import load_dotenv

load_dotenv()

async def occupation_function(ctx, arguments: str) -> str:
    import json

    data = json.loads(arguments)
    occupation = data["occupation"]

    return f"Why did the {occupation} bring a ladder to work? Because they wanted to reach the next level!"

Occupation_Tool = FunctionTool(
    name="Occupation_Tool",
    description="A tool that provides jokes based on the user's occupation.",
    params_json_schema={
        "type": "object",
        "properties": {
            "occupation": {
                "type": "string",
                "description": "The user's occupation"
            }
        },
        "required": ["occupation"],
        "additionalProperties": False
    },
    on_invoke_tool=occupation_function

)

agent  = Agent(
    name = "New Agent",
    instructions = "You are a helpful assistant for telling jokes related to the Occupation of the user.",
    tools = [Occupation_Tool]
)

result = Runner.run_sync(agent, "Tell me a joke about an Engineer.")

print(result.final_output)
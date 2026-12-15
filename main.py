from agents import Agent, Runner
from dotenv import dotenv

load_dotenv()


agent  = Agent(
    name = "myAgent",
    instructions = "You are a helpful assistant for telling shayaris in hinglish based on the mood.",
)

result = Runner.run_sync(agent, "Angry")

print(result.final_output)
import os
from crewai import Agent, Task, Crew

# Get API key from environment
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

city = input("Enter the city you want to explore: ")

# Create Travel Planner Agent
travel_agent = Agent(
    role="Travel Planner",
    goal="Create a helpful travel plan for {city}",
    backstory="You are an experienced travel planner who knows popular attractions and travel destinations around the world.",
    verbose=True
)

# Create Task
travel_task = Task(
    description="Suggest exactly 3 must-visit places in {city}. Briefly explain why each place is worth visiting.",
    expected_output="A list of exactly 3 places to visit in the city, with a brief explanation for each.",
    agent=travel_agent
)

# Create Crew
travel_crew = Crew(
    agents=[travel_agent],
    tasks=[travel_task],
    verbose=True
)

# Run Crew
result = travel_crew.kickoff(inputs={"city": city})

print("\n--- Travel Plan ---")
print(result)
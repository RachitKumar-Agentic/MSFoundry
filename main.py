from dis import Instruction
import os
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from dotenv import load_dotenv
from azure.ai.projects.models import AgentId, PromptAgentDefinition

load_dotenv()

MODEL_NAME = os.getenv("MODEL_DEPLOYMENT_NAME")
ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")


coach_agent_name = "fitness-coach"
foundry_client = AIProjectClient(credential=DefaultAzureCredential(),endpoint=ENDPOINT)
# coach_agent = foundry_client.agents.create_version(
#         agent_name=coach_agent_name, 
#         definition=PromptAgentDefinition(
#             instructions="You are a friendly and motivating fitness coach. You help people create workout plans, give exercise tips, and encourage healthy habits. Always be supportive and positive.",
#             model=MODEL_NAME))
# print(f"Agent created (id: {coach_agent.id}, name: {coach_agent.name}, version: {coach_agent.version})")




is_chatting = True
client = foundry_client.get_openai_client()
conversation = client.conversations.create()
while is_chatting:

    user_message = input("You: ")
    coach_reply = client.responses.create(
        conversation=conversation.id,
        extra_body={
                    "agent_reference": {
                        "name": coach_agent_name,
                        "type": "agent_reference"
                    }
                },
                input=user_message

    )

    print(f"Coach: {coach_reply.output_text}")
    is_chatting = input("True or False ")




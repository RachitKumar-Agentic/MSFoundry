import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential

from azure.ai.projects import AIProjectClient

from azure.ai.projects.models import PromptAgentDefinition, WebSearchPreviewTool

load_dotenv()

AGENT="live-search-assistant"
my_endpoint=os.getenv("FOUNDRY_PROJECT_ENDPOINT")
my_model = os.getenv("MODEL_DEPLOYMENT_NAME")

foundry_client = AIProjectClient(credential=DefaultAzureCredential(),endpoint=my_endpoint)
chat_client = foundry_client.get_openai_client()


#commenting the below lines which is used to create a agent with model and tool = webSearchPrviewTool = web search
# search_agent = foundry_client.agents.create_version(
#     agent_name="live-search-assistant", 
#     definition=PromptAgentDefinition(
#         instructions="you are a reasearch assistant that seaches the web to find current, accurate answers to user questions",
#         model=my_model,
#         tools=[
#             WebSearchPreviewTool()
#         ]
#     )
# )

chat_session = chat_client.conversations.create()
print(chat_session.id)

message = "Hi, Who are you"

chat_response = chat_client.responses.create(
    input=message,
    conversation=chat_session.id,
    extra_body={
        "agent_reference":{
            "name":AGENT,
            "type":"agent_reference"
        }
    }
)

print(chat_response.output_text)

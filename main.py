import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import  AIProjectClient



load_dotenv()

my_endpoint=os.getenv("FOUNDRY_PROJECT_ENDPOINT")
subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID")       # Azure subscription ID
resource_group = os.getenv("RESOURCE_GROUP")         # Resource group name
account_name = os.getenv("FOUNDRY_ACCOUNT_NAME") 
my_model = os.getenv("MODEL_DEPLOYMENT_NAME")

print(f"Endpoint:   {my_endpoint}")
print(f"Model:      {my_model}")
if not my_endpoint or not my_model:
    print("WARNING: One or more values are empty. Fill in your .env file before continuing.")

foundry_client = AIProjectClient(endpoint=my_endpoint,credential=DefaultAzureCredential())
chat_client = foundry_client.get_openai_client()
ai_respone = chat_client.responses.create(
    model=my_model,
    instructions="You are a friendly and knowledgeable assistant who gives clear, concise answers.",
    input="What are three practical uses of AI in everyday life?")

print(ai_respone.output_text)



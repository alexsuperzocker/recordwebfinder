from dotenv import load_dotenv
from os import getenv
import discogs_client

load_dotenv()

AGENT_NAME = getenv("AGENT")
TOKEN = getenv("TOKEN")

client = discogs_client.Client(user_agent=AGENT_NAME, user_token=TOKEN)

me = client.identity()

for item in me.wantlist:
    print(item)
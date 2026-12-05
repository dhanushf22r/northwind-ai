# Concept 4: retries and fallbacks: production chains assume things WILL fail.
# Setup: as 02.  PREDICT FIRST: the first model name is fake. What happens?
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

def model(name):
    return ChatOpenAI(model=name, temperature=0, max_retries=0,
                      base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])

primary = model("this-model-does-not-exist").with_retry(stop_after_attempt=2)  # try twice
backup = model("openai/gpt-4o-mini")                                            # then fall back
robust = primary.with_fallbacks([backup])

chain = ChatPromptTemplate.from_messages([("user", "One word: is this urgent? {ticket}")]) | robust | StrOutputParser()
print(chain.invoke({"ticket": "Reefer unit failed, frozen stock thawing"}))

# CHANGE ONE THING: remove .with_fallbacks([backup]). What error do you get now?

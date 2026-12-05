# Concept 2: your first LCEL chain: prompt | model | parser. The | pipes one step's output into the next.
# Setup: pip install langchain langchain-openai     OPENROUTER_API_KEY in .env
# PREDICT FIRST: what type of object does chain.invoke() return here?
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

llm = ChatOpenAI(model="openai/gpt-4o-mini", temperature=0,
                 base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
prompt = ChatPromptTemplate.from_messages([
    ("system", "You summarise Northwind support tickets in one short sentence."),
    ("user", "{ticket}"),
])
chain = prompt | llm | StrOutputParser()

result = chain.invoke({"ticket": "Pallet NW-1189 still at Leeds after 6 days, customer threatening to leave"})
print(type(result).__name__, "->", result)

# CHANGE ONE THING: remove StrOutputParser(). What type do you get back now?

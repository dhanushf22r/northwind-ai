# Concept 5: invoke one, batch many, stream tokens. Same chain, three ways to run it.
# Setup: as 02.  PREDICT FIRST: is batch() faster than calling invoke() 5 times in a loop? Why?
import os, time
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

llm = ChatOpenAI(model="openai/gpt-4o-mini", temperature=0,
                 base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
chain = ChatPromptTemplate.from_messages([("user", "Category in one word: {ticket}")]) | llm | StrOutputParser()
tickets = [{"ticket": t} for t in ["charged twice", "box crushed", "parcel late", "pallet lost", "wrong address"]]

start = time.time(); [chain.invoke(t) for t in tickets]; print(f"loop : {time.time()-start:.1f}s")
start = time.time(); print(chain.batch(tickets)); print(f"batch: {time.time()-start:.1f}s")
for piece in chain.stream({"ticket": "my invoice is wrong and the box was crushed"}):
    print(piece, end="|", flush=True)    # tokens arrive one by one
print()

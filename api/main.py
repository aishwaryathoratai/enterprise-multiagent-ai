from fastapi import FastAPI
from pydantic import BaseModel
from graph.workflow import app
api=FastAPI()

class Query(BaseModel):
  question: str

@api.post("/chat")
async def chat(query:Query):
  response = app.invoke({"query": query.question})
  return response


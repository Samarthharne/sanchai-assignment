from fastapi import FastAPI
from pydantic import BaseModel
from agent import process_query

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

@app.get("/")
async def root():
    return {"message": "Weather API Server"}

@app.post("/chat", response_model=QueryResponse)
async def chat(request: QueryRequest):
    response_text = process_query(request.query)
    return QueryResponse(response=response_text)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
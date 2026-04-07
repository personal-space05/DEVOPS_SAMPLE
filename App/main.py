from fastapi import FastAPI, Request
from orchestrator.pipeline import run_pipeline
from prometheus_client import start_http_server, Counter

app = FastAPI()

REQUEST_COUNT = Counter('requests_total', 'Total Requests')

# Metrics server
start_http_server(9000)

@app.get("/")
def home():
    return {"message": "AI DevOps Agent Running"}

@app.post("/webhook")
async def webhook(req: Request):
    REQUEST_COUNT.inc()
    data = await req.json()

    repo = data['repository']['clone_url']
    branch = data['ref']

    run_pipeline(repo, branch)

    return {"message": "Pipeline triggered"}
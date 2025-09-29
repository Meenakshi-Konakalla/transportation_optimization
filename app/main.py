import strawberry
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from strawberry.fastapi import GraphQLRouter
from fastapi.responses import JSONResponse

from typing import List
import uuid
import logging
import os
import time

from .solver import compute_optimization


LOG_FILE_PATH = "/app/logs/optimization_logs.log"

os.makedirs("/app/logs", exist_ok=True)

OPTIMIZER_ID = os.getenv("OPTIMIZER_ID", "unknown")

logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format='%(asctime)s %(levelname)s:%(message)s'
)



@strawberry.type
class OptimizationResult:
    allocation: List[List[int]]
    totalCost: int

@strawberry.type
class Query:
    hello: str = "Transportation Optimization Service Ready"


@strawberry.type
class Mutation:
    @strawberry.mutation
    def optimize(
        self,
        supply: List[int],
        demand: List[int],
        cost: List[List[int]]
    ) -> OptimizationResult:
        start_time = time.perf_counter()
        allocation, total_cost = compute_optimization(supply, demand, cost)
        duration = time.perf_counter() - start_time

        request_id = str(uuid.uuid4())
        log_entry = (
            f"[{request_id}] OPTIMIZER={OPTIMIZER_ID} "
            f"SUPPLY={supply} DEMAND={demand} "
            f"COST={cost} TOTAL_COST={total_cost} TIME={duration:.4f}s"
        )

        logging.info(log_entry)

        return OptimizationResult(allocation=allocation, totalCost=total_cost)


schema = strawberry.Schema(query=Query, mutation=Mutation)


app = FastAPI()

app.include_router(GraphQLRouter(schema), prefix="/graphql")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/logs", response_class=PlainTextResponse)
async def read_logs():
    if not os.path.exists(LOG_FILE_PATH):
        return "No logs found."
    with open(LOG_FILE_PATH, "r") as file:
        return file.read()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.delete("/logs")
async def clear_logs():
    open(LOG_FILE_PATH, 'w').close()
    return JSONResponse(content={"status": "logs cleared"})


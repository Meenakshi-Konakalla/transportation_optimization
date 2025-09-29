# 🚚 Transportation Optimization Service (SOA Project)

## 📌 Project Summary

This project solves the **Transportation Problem** — determining the most cost-effective way to ship goods from multiple suppliers to multiple destinations — using operations research techniques.

It is implemented as a **GraphQL microservice** using **FastAPI**, and exposed through a **web-based UI**. Each request is **logged for traceability**, and the system is fully containerized using Docker.

✅ How to Present This

"Our project includes three main service endpoints: a GraphQL-based optimization engine, a RESTful log viewer, and a client-facing UI served through FastAPI. Each layer performs a distinct responsibility, demonstrating SOA principles like separation of concerns, contract-based interaction, and stateless execution."
---

## 📦 Technologies Used

- 🔧 **FastAPI** – Lightweight ASGI web framework
- 🍓 **Strawberry GraphQL** – GraphQL schema, contract, and endpoint
- 📊 **NumPy** – Matrix operations and optimization logic
- 🖥️ **HTML + JavaScript (Bootstrap)** – Frontend form
- 📦 **Docker** – Containerized deployment
- 🪵 **Logging** – All service requests are stored in `optimization_logs.log`

---

## ⚙️ Features

✅ Solve unbalanced or balanced transportation problems  
✅ GraphQL interface (via `optimize` mutation)  
✅ Frontend input validation  
✅ Allocation matrix displayed in tabular form  
✅ Logging with request ID, inputs, and cost  
✅ Log viewer via browser  
✅ Fully Dockerized (portable and demo-ready)

---

## 🧮 Optimization Techniques Used

1. **Vogel’s Approximation Method (VAM)**  
   → Builds an initial feasible solution using penalty-based heuristics

2. **MODI Method (Modified Distribution Method)**  
   → Optimizes the initial solution by reducing transportation costs

---

## 📁 Project Structure

transportation-optimization/
├── app/
│ ├── main.py # FastAPI + GraphQL logic + logging
│ ├── solver.py # Core logic: VAM + MODI
│ ├── templates/
│ │ └── index.html # Frontend form and result display
│ └── static/ # (Optional) CSS or assets
├── logs/ # Log file stored here (via volume mount)
│ └── optimization_logs.log
├── requirements.txt # Python dependencies
├── Dockerfile # Container configuration
├── README.md # This file


---

## 🚀 How to Run (Using Docker)

### Step 1: Build the container

```bash
docker build -t transportation-service .

docker run -d -p 8000:8000 -v ./logs:/app/logs transportation-service

http://localhost:8000

http://localhost:8000/graphql

http://localhost:8000/health


🖥️ How to Use

1. Fill in the following:
Supply: Comma-separated (e.g., 20,30,50)

Demand: Comma-separated (e.g., 30,40,30)

Cost Matrix: One row per line, comma-separated (e.g.)

2. Click Optimize
You'll see a Total Cost

Plus a matrix showing item allocation from sources to destinations

✅ Input Validation Features (Frontend)
Rejects blank input

Ensures only numeric input is allowed

Verifies cost matrix matches supply/demand dimensions

Errors shown clearly via alert() or in the results area

📜 Logs
All successful optimization runs are recorded in a log file:

Includes:
Unique Request ID

Supply, Demand, and Cost matrix

Total Cost calculated

How to view logs:
Click “Show Logs” button in UI

Or access: http://localhost:8000/logs

Or check file: logs/optimization_logs.log


| SOA Phase     | Project Component                                   |
| ------------- | --------------------------------------------------- |
| ✅ **Phase 1** | Identified as `transportation-optimization-service` |
| ✅ **Phase 2** | GraphQL contract (`optimize` mutation)              |
| ✅ **Phase 3** | Implemented + Dockerized + Demoable UI and Logs     |


🧪 GraphQL Contract
Mutation: /graphql

mutation {
  optimize(
    supply: [20,30,50],
    demand: [30,40,30],
    cost: [[8,6,10], [9,12,13], [14,9,16]]
  ) {
    allocation
    totalCost
  }
}

Response example:
{
  "data": {
    "optimize": {
      "allocation": [[20,0,0],[10,20,0],[0,20,30]],
      "totalCost": 1010
    }
  }
}

## 🧠 Health Check

The app exposes a health endpoint:

GET /health → {"status": "ok"}

Useful for container orchestration or monitoring systems.


to clear logs-
manually
curl -X DELETE http://localhost:8000/logs

📝 Suggested Demo Flow
Launch app via Docker

Visit http://localhost:8000

Input example data, click Optimize

Show output and allocation matrix

Click Show Logs and explain log-based observability

Visit /graphql and show contract

Conclude by mapping to SOA architecture

✍️ Author
Meenakshi, Rajashree, Pratiksha
SOA AAT Project — 2025
Transportation Optimization using GraphQL + Docker + FastAPI


"# transportation_optimization" 

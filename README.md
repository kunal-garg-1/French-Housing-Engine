# 🏡 Île-de-France Real Estate Valuation Engine

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?logo=scikit-learn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?logo=render&logoColor=white)

## 📌 Overview
The **Île-de-France Real Estate Valuation Engine** is an end-to-end, full-stack machine learning microservice designed to predict property values in the French housing market. 

Built with a focus on robust backend architecture, this project serves a minimalist, responsive frontend (styled with Tailwind CSS) powered by a high-performance REST API. The entire environment is containerized via Docker and deployed continuously via Render. 

## 🏗️ Architecture & Tech Stack
- **AI/Machine Learning:** Scikit-Learn (Random Forest Regressor), Joblib
- **Backend API:** FastAPI, Uvicorn
- **Frontend:** HTML5, Tailwind CSS, JavaScript (Fetch API)
- **DevOps/Deployment:** Docker, Render CI/CD

## 🚀 Engineering Challenges & Optimizations
Building a production-ready ML deployment requires navigating strict cloud environment constraints. Key architectural decisions made during development include:

* **Model Pruning & Payload Optimization:** Initial iterations of the Random Forest model resulted in a 233MB binary, triggering Git LFS (Large File Storage) bandwidth paywalls and CI/CD timeouts. By strictly pruning the decision trees (`max_depth=12` and `n_estimators=50`), the model footprint was aggressively optimized down to **~5MB**. This bypassed LFS constraints and allowed for instantaneous cloud deployment while maintaining a high R-squared accuracy score.
* **Build Context Shielding:** To prevent Out-Of-Memory (OOM) crashes on cloud free-tier servers during the `COPY . .` execution, strict `.dockerignore` policies were implemented. This prevented large, hidden `.git` histories from bloating the Linux container.
* **Docker Layer Caching:** The `Dockerfile` was specifically optimized by copying and installing the `requirements.txt` dependencies *before* the application code. This utilizes Docker's layer caching mechanism, preventing the need to reinstall dependencies during rapid code iterations and saving significant development time.

## 📂 Project Structure
```text
.
├── templates/
    ├── index.html               # HTML UI styled with Tailwind CSS
├── idf_real_estate_model.pkl    # Optimized Random Forest model binary
├── model_columns.pkl            # Serialized feature columns for alignment
├── Dockerfile                   # Container configuration
├── .dockerignore                # Build context optimization
├── requirements.txt             # Python 
└── main.py                      # FastAPI application and endpoint routing
```

## 💻 Local Setup & Installation

If you wish to run this engine locally, you can easily do so using Docker.

1. Clone the repository
```text
git clone https://github.com/kunal-garg-1/French-Housing-Engine.git
cd French-Housing-Engine
```


2. Build the Docker Image
```text
docker build -t housing-engine .
```


3. Run the Container
```text
docker run -p 8000:8000 housing-engine
```

The web interface will now be accessible at http://localhost:8000 and the interactive API documentation at http://localhost:8000/docs.


Developed by Kunal Garg

B.Tech in Artificial Intelligence & Data Science


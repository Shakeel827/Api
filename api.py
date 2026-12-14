# api.py
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import database  # your existing database.py

# FastAPI instance
app = FastAPI(title="Jobs API")

# Enable CORS for your frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace "*" with your frontend URL if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# API Endpoints
# ---------------------------

# Root endpoint
@app.get("/")
def root():
    return {"message": "Jobs API is running!"}

# GET all jobs
@app.get("/jobs")
def get_jobs(limit: int = Query(100, ge=1, le=500), offset: int = Query(0, ge=0)):
    try:
        rows = database.get_all_jobs(limit=limit, offset=offset)
        jobs = [
            {
                "id": row[0],
                "title": row[1],
                "company": row[2],
                "location": row[3],
                "job_type": row[4],
                "description": row[5],
                "application_link": row[6],
                "created_at": row[7]
            }
            for row in rows
        ]
        return {"jobs": jobs}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

# GET search/filter jobs
@app.get("/jobs/search")
def search_jobs(
    title: str = Query(None),
    company: str = Query(None),
    location: str = Query(None),
    job_type: str = Query(None),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0)
):
    try:
        rows = database.search_jobs(title, company, location, job_type, limit, offset)
        filtered = [
            {
                "id": row[0],
                "title": row[1],
                "company": row[2],
                "location": row[3],
                "job_type": row[4],
                "description": row[5],
                "application_link": row[6],
                "created_at": row[7]
            }
            for row in rows
        ]
        return {"jobs": filtered}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")


# GET single job by ID
@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    try:
        job = database.get_job_by_id(job_id)
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        return {
            "id": job[0],
            "title": job[1],
            "company": job[2],
            "location": job[3],
            "job_type": job[4],
            "description": job[5],
            "application_link": job[6],
            "created_at": job[7]
        }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")

# ---------------------------
# Run server
# ---------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8009, reload=True)

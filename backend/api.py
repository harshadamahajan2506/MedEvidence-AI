from processing.pipeline import retrieve_and_process
from fastapi import FastAPI, Query
from retrieval.main import retrieve_research_papers

app = FastAPI(
    title="MedEvidence AI API",
    description="API for retrieving and ranking medical research papers from PubMed",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "MedEvidence AI API is running"
    }


@app.get("/search")
def search_papers(
    q: str = Query(..., min_length=3, description="Research query"),
    limit: int = Query(10, ge=1, le=50)
):
    papers = retrieve_research_papers(q, limit)

    return {
        "query": q,
        "total_papers": len(papers),
        "papers": papers
    }
@app.get("/process")
def process_research_papers(
    q: str = Query(..., min_length=3),
    limit: int = Query(10, ge=1, le=50)
):
    papers = retrieve_and_process(q, limit)

    return {
        "query": q,
        "total_processed": len(papers),
        "papers": papers
    }
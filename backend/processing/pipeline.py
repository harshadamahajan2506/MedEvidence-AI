
from retrieval.main import retrieve_research_papers
from processing.text_preprocessing import process_paper


def retrieve_and_process(query, limit=10):
    # Step 1: Retrieve and rank papers
    papers = retrieve_research_papers(query, limit)

    # Step 2: Process each paper
    processed_papers = []

    for paper in papers:
        processed = process_paper(paper)

        # Preserve ranking information
        processed["relevance_score"] = paper.get("relevance_score", 0)
        processed["matched_keywords"] = paper.get("matched_keywords", [])

        processed_papers.append(processed)

    return processed_papers

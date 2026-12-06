
from retrieval.pubmed_search import search_pubmed
from retrieval.paper_fetch import fetch_papers
from retrieval.ranking import rank_papers


def retrieve_research_papers(query, max_results=10):

    print("\nSearching PubMed...")

    # Step 1: Search PubMed and get paper IDs
    pmid_list = search_pubmed(query, max_results)

    if not pmid_list:
        print("No papers found.")
        return []

    print("Paper IDs retrieved:", len(pmid_list))

    # Step 2: Fetch article details
    print("\nFetching paper details...")

    papers = fetch_papers(pmid_list)

    if not papers:
        print("No article details retrieved.")
        return []

    print("Papers fetched:", len(papers))

    # Step 3: Rank papers
    print("\nRanking papers...")

    ranked_papers = rank_papers(query, papers)

    return ranked_papers


if __name__ == "__main__":

    research_query = "Type 2 diabetes and exercise"

    results = retrieve_research_papers(research_query, 10)

    print("\n========== FINAL RANKED PAPERS ==========")

    for index, paper in enumerate(results, start=1):

        print(f"\nRank: {index}")
        print("Title:", paper["title"])
        print("PMID:", paper["pmid"])
        print("Relevance Score:", paper["relevance_score"])
        print("Matched Keywords:", paper["matched_keywords"])
        print("Journal:", paper["journal"])
        print("Year:", paper["publication_year"])
        print("PubMed URL:", paper["pubmed_url"])

    print("\nTotal ranked papers:", len(results))

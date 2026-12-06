
from Bio import Entrez


# NCBI requires an email address for API usage
Entrez.email = "harshadamahajan2506@gmail.com"


def search_pubmed(query, max_results=10):
    """
    Search PubMed using a research query.
    Returns a list of matching PubMed IDs (PMIDs).
    """

    try:
        # Send search request to PubMed
        handle = Entrez.esearch(
            db="pubmed",
            term=query,
            retmax=max_results,
            sort="relevance"
        )

        # Read the response returned by PubMed
        search_results = Entrez.read(handle)

        # Close the connection
        handle.close()

        # Extract matching PubMed IDs
        pmid_list = search_results["IdList"]

        return pmid_list

    except Exception as error:
        print("Error while searching PubMed:", error)
        return []


# Run this file directly to test PubMed search
if __name__ == "__main__":

    research_query = "Type 2 diabetes and exercise"

    results = search_pubmed(research_query, max_results=10)

    print("\nResearch Query:", research_query)
    print("\nRetrieved PubMed IDs:")

    for pmid in results:
        print(pmid)

    print("\nTotal papers retrieved:", len(results))

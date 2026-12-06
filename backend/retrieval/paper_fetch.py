
from Bio import Entrez

Entrez.email = "your_email@example.com"


def fetch_papers(pmid_list):

    if not pmid_list:
        print("No PubMed IDs provided.")
        return []

    try:
        # Fetch detailed records from PubMed
        with Entrez.efetch(
            db="pubmed",
            id=",".join(pmid_list),
            retmode="xml"
        ) as handle:

            records = Entrez.read(handle)

        # Access actual PubMed article records
        articles = records.get("PubmedArticle", [])

        papers = []

        for record in articles:

            medline = record["MedlineCitation"]
            article = medline["Article"]

            pmid = str(medline["PMID"])

            title = str(article.get("ArticleTitle", ""))

            # Extract abstract
            abstract_data = article.get("Abstract", {})
            abstract_parts = abstract_data.get("AbstractText", [])

            abstract = " ".join(
                str(part) for part in abstract_parts
            )

            # Extract authors
            authors = []

            for author in article.get("AuthorList", []):

                if "LastName" in author:
                    name = (
                        str(author.get("ForeName", ""))
                        + " "
                        + str(author["LastName"])
                    )
                    authors.append(name.strip())

                elif "CollectiveName" in author:
                    authors.append(str(author["CollectiveName"]))

            # Extract publication year
            pub_date = article["Journal"]["JournalIssue"]["PubDate"]

            year = str(
                pub_date.get(
                    "Year",
                    pub_date.get("MedlineDate", "Unknown")
                )
            )

            # Extract journal
            journal = str(article["Journal"].get("Title", ""))

            paper = {
                "pmid": pmid,
                "title": title,
                "authors": authors,
                "abstract": abstract,
                "publication_year": year,
                "journal": journal,
                "pubmed_url": (
                    f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
                )
            }

            papers.append(paper)

        print("Total XML articles received:", len(articles))

        return papers

    except Exception as error:
        print("Error while fetching papers:", repr(error))
        return []


if __name__ == "__main__":

    test_pmids = [
        "30553010",
        "38771888",
        "29999107"
    ]

    results = fetch_papers(test_pmids)

    for paper in results:

        print("\n--------------------------------")
        print("PMID:", paper["pmid"])
        print("Title:", paper["title"])
        print("Authors:", ", ".join(paper["authors"]))
        print("Year:", paper["publication_year"])
        print("Journal:", paper["journal"])
        print("Abstract:", paper["abstract"][:500])
        print("PubMed URL:", paper["pubmed_url"])

    print("\nTotal papers fetched:", len(results))
if __name__ == "__main__":
    test_pmids = ["30553010", "38771888", "29999107"]

    results = fetch_papers(test_pmids)

    for i, paper in enumerate(results, start=1):
        print("\n========== PAPER", i, "==========")
        print("PMID:", paper["pmid"])
        print("Title:", paper["title"])
        print("Authors:", ", ".join(paper["authors"]))
        print("Year:", paper["publication_year"])
        print("Journal:", paper["journal"])
        print("Description:", paper["abstract"])
        print("PubMed URL:", paper["pubmed_url"])

    print("\nTotal papers fetched:", len(results))
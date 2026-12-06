
import re

STOP_WORDS = {
    "and", "or", "the", "of", "in", "on",
    "for", "with", "to", "a", "an", "is", "are"
}


def tokenize(text):
    """Convert text into lowercase keywords."""
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    return set(words) - STOP_WORDS


def rank_papers(query, papers):
    """Rank papers using title and abstract keyword matches."""

    query_keywords = tokenize(query)

    ranked_papers = []

    for paper in papers:
        title_keywords = tokenize(paper.get("title", ""))
        abstract_keywords = tokenize(paper.get("abstract", ""))

        title_matches = query_keywords & title_keywords
        abstract_matches = query_keywords & abstract_keywords

        score = (len(title_matches) * 3) + len(abstract_matches)

        ranked_paper = paper.copy()
        ranked_paper["relevance_score"] = score
        ranked_paper["matched_keywords"] = sorted(
            title_matches | abstract_matches
        )

        ranked_papers.append(ranked_paper)

    ranked_papers.sort(
        key=lambda paper: paper["relevance_score"],
        reverse=True
    )

    return ranked_papers

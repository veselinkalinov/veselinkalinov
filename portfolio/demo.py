"""Illustrate two validation rules with synthetic data."""

from hashlib import sha256


def revision(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def editorial_status(content: str, approved_revision: str) -> str:
    if revision(content) != approved_revision:
        return "review_required"
    return "approval_matches"


def citation_status(cited_ids: set[str], selected_ids: set[str]) -> str:
    if not cited_ids <= selected_ids:
        return "citation_outside_source_set"
    return "citations_valid"


def main() -> None:
    article = "Example: a fictional tool offers a one-week preview."
    reviewed = revision(article)
    selected = {"synthetic-source-a"}
    cases = (
        ("Reviewed article", editorial_status(article, reviewed), "approval_matches"),
        ("Edited article", editorial_status(article + " The price changed.", reviewed), "review_required"),
        ("Known citation", citation_status({"synthetic-source-a"}, selected), "citations_valid"),
        (
            "Unknown citation",
            citation_status({"synthetic-source-b"}, selected),
            "citation_outside_source_set",
        ),
    )
    for case, observed, expected in cases:
        if observed != expected:
            raise SystemExit(f"{case}: expected {expected}, got {observed}")
        print(f"{case}: {observed}")


if __name__ == "__main__":
    main()

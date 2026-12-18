"""Compare lexical and concept-vector retrieval on an offline fictional corpus."""
import re
from math import sqrt

from demo import citation_status

DOCUMENTS = {
    "approval": "An editorial approval applies to the exact article revision.",
    "expiry": "The trial entitlement expires fourteen days after signup.",
    "billing": "A billing receipt lists the advertised trial price and currency.",
    "privacy": "Internal drafts stay in the private workspace.",
    "backup": "Export a copy before clearing your workspace preferences.",
}
CONCEPTS = {
    "approval": {"approval", "signoff", "review", "approved", "revision"},
    "expiry": {"expires", "ends", "expiration", "fourteen", "duration"},
    "billing": {"receipt", "invoice", "price", "currency"},
    "privacy": {"private", "confidential", "draft", "drafts"},
    "backup": {"backup", "copy", "export", "preferences"},
}
CASES = (
    ("When does the trial end? What is the duration?", "expiry"),
    ("Does signoff survive a revision?", "approval"),
    ("Where do confidential drafts stay?", "privacy"),
    ("How do I export a backup?", "backup"),
    ("Can I view a receipt for the trial?", "billing"),
    ("Is there a swimming pool?", None),
)


def words(text):
    return set(re.findall(r"[a-z]+", text.lower()))


def vector(tokens):
    return [int(bool(tokens & aliases)) for aliases in CONCEPTS.values()]


def similarity(left, right):
    norm = sqrt(sum(left) * sum(right))
    return sum(a * b for a, b in zip(left, right)) / norm if norm else 0.0


def retrieve(query, hybrid=False):
    tokens = words(query)
    scored = []
    for doc_id, passage in DOCUMENTS.items():
        doc_tokens = words(passage)
        lexical = len(tokens & doc_tokens) / max(1, len(tokens | doc_tokens))
        concept = similarity(vector(tokens), vector(doc_tokens))
        score = 0.45 * lexical + 0.55 * concept if hybrid else lexical
        if score >= 0.10:
            scored.append((score, doc_id))
    return [doc_id for _, doc_id in sorted(scored, key=lambda item: (-item[0], item[1]))]


def main():
    for hybrid in (False, True):
        hits = 0
        false_answers = 0
        answerable = sum(expected is not None for _, expected in CASES)
        for query, expected in CASES:
            ranked = retrieve(query, hybrid)
            top = ranked[0] if ranked else None
            hits += expected is not None and top == expected
            false_answers += expected is None and top is not None
            print(f"{'hybrid' if hybrid else 'lexical'} | expected={expected or '-'} | top={top or '-'} | {query}")
        print(f"Hits@1: {hits}/{answerable}; false retrievals on unanswerable queries: {false_answers}")
    assert retrieve(CASES[0][0], True)[0] == "expiry"
    assert not retrieve(CASES[-1][0], True)

    # A passage can have a valid ID and still supply no evidence for a claim.
    selected = {"expiry", "billing"}
    assert citation_status({"billing"}, selected) == "citations_valid"
    assert "fourteen" not in words(DOCUMENTS["billing"])
    assert citation_status(set(), selected) == "citations_valid"
    print("Citation billing exists. Its passage does not contain the stated duration.")
    print("An empty citation set passes membership; a required-evidence rule must reject it separately.")


if __name__ == "__main__":
    main()

import spacy
import pytextrank  # noqa: F401  # registers the textrank pipeline component

TEXTS = [
    "Compatibility of systems of linear constraints over the set of natural numbers.",
    "Criteria of compatibility of a system of linear Diophantine equations.",
    "The study of graph coloring and independent sets in random graphs.",
    "Sparse matrix factorization methods for large scale linear systems.",
]


def _phrase_view(doc):
    return [(p.text, p.count, round(p.rank, 6), [(c.start, c.end) for c in p.chunks])
            for p in doc._.phrases]


def test_n_process_matches_serial():
    nlp = spacy.load("en_core_web_sm")
    nlp.add_pipe("textrank")
    serial = [_phrase_view(d) for d in nlp.pipe(TEXTS, n_process=1)]
    parallel = [_phrase_view(d) for d in nlp.pipe(TEXTS, n_process=2)]
    assert serial == parallel
    assert all(len(v) > 0 for v in serial)

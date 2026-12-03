from src.evidence import split_sentences, select_evidence


def test_split_sentences_handles_basic_punctuation():
    assert split_sentences("First sentence. Second sentence!") == [
        "First sentence.", "Second sentence!"
    ]


def test_evidence_selection_returns_at_most_requested_count():
    text = (
        "Libraries provide books and digital services. "
        "Residents can borrow books online. "
        "Hospitals provide medical treatment. "
        "Digital library access helps remote readers."
    )
    selected = select_evidence(text, top_k=2)
    assert len(selected) == 2
    assert all(sentence in split_sentences(text) for sentence in selected)


def test_empty_text_returns_empty_evidence():
    assert select_evidence("", top_k=3) == []

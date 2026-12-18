def recall(hits,expected):
    """
    Each test has one relevant product.
    Count it once even with several chunks
    """
    return float(
        expected in {h["id"] for h in hits}
    )

def passes(answer,expected):
    """
    A simple formatting check.
    Human review is still needed for factual accuracy.
    """
    if expected=="NONE":
        return answer.strip()=="Insufficient Information."
    return f"[{expected}]" in answer
def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    prec = sum([1 if recommended[i] in relevant else 0 for i in range(k)])/k

    recall = sum([1 if recommended[i] in relevant else 0 for i in range(k)])/len(relevant)

    return [prec, recall]
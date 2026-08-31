def classification_metrics(labels: list[bool], alarms: list[bool]) -> dict[str, float]:
    tp = sum(1 for y, a in zip(labels, alarms) if y and a)
    fp = sum(1 for y, a in zip(labels, alarms) if not y and a)
    fn = sum(1 for y, a in zip(labels, alarms) if y and not a)
    tn = sum(1 for y, a in zip(labels, alarms) if not y and not a)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    fpr = fp / (fp + tn) if fp + tn else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "precision": precision, "recall": recall, "f1": f1, "fpr": fpr}

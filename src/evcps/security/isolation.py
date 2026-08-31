def isolate_sources(trust: dict[str, float], threshold: float = 0.25) -> set[str]:
    return {src for src, value in trust.items() if value < threshold}

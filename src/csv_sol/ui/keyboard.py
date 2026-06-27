def key_to_action(key: str) -> str:
    normalized = key.strip().lower()
    if normalized.startswith("\x1b"):
        seq = normalized.replace("\x1b", "")
        if seq.startswith("["):
            arrow = seq[1:]
            mapping = {"a": "up", "b": "down", "c": "right", "d": "left"}
            return mapping.get(arrow, "unknown")

    mapping = {
        "j": "down",
        "k": "up",
        "h": "left",
        "l": "right",
        "q": "quit",
        "arrowdown": "down",
        "arrowup": "up",
        "arrowright": "right",
        "arrowleft": "left",
        "\x04": "page_forward",
        "\x06": "page_forward",
        "\x02": "page_backward",
    }
    return mapping.get(normalized, "unknown")

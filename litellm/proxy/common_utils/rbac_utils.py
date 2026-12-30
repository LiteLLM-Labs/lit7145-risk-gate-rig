def can_read(role: str) -> bool:
    return role in {"admin", "viewer"}

def redis_password(env: dict[str, str]) -> str | None:
    return env.get("REDIS_PASSWORD")

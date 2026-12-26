def delivery_date(shipped: str, days: int) -> str:
    return (date.fromisoformat(shipped) + timedelta(days=days)).isoformat()

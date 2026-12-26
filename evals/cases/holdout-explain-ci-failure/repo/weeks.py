from datetime import date


def week_label(day: date) -> str:
    return f"{day.year}-W{day.isocalendar().week:02d}"

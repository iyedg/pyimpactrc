from datetime import date


def _format_date_range(start_date: date, end_date: date) -> str:
    if start_date > end_date:
        raise ValueError(
            f"Invalid date range, start_date: {start_date} is after end_date: {end_date}"
        )

    _months = (
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    )

    def fmt(d: date) -> str:
        return f"{d.day} {_months[d.month - 1]} {d.year}"

    return f"{fmt(start_date)} - {fmt(end_date)}"

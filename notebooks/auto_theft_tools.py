"""Functions for my Auto Theft story

Each function is a reuseable version of code that I will only use once and forget about,
It ensures that running code is easier when someone else wants to make use of this notebook.
It will help me to walk through my cleaning, combining, and story processes.
"""

import pandas as pd

def count_repeats(df, columns):
    """Count rows that share duplicate values in the selected columns."""
    return int(df.duplicated(subset=columns, keep=False).sum())


def unmatched(left, right, column):
    """List values in left[column] that do not appear in right[column]."""
    left_values = left[column].dropna().unique()
    right_values = right[column].dropna().unique()
    return sorted(set(left_values) - set(right_values))


def load_releases(paths, key):
    """Load several CSV files, combine them, and check for repeated keys."""
    frames = []

    for path in paths:
        frames.append(pd.read_csv(path))

    combined = pd.concat(frames, ignore_index=True)

    repeats = count_repeats(combined, key)
    assert repeats == 0, f"Found {repeats} rows with repeated keys."

    print(len(paths), "file(s),", len(combined), "rows")
    return combined


def monthly_to_quarterly_mean(df, date_column, value_column):
    """Calculate the average monthly value for each calendar quarter."""
    data = df[[date_column, value_column]].copy()
    data[date_column] = pd.to_datetime(data[date_column])
    data["quarter"] = data[date_column].dt.to_period("Q")

    quarterly = data.groupby("quarter")[value_column].mean().reset_index()
    return quarterly


def weekday_weekend_summary(df, date_column):
    """Compare incident totals and average incidents per weekday/weekend day."""
    dates = pd.to_datetime(df[date_column]).dt.normalize()

    # Add dates with no recorded incidents so daily averages use all calendar days.
    all_dates = pd.date_range(dates.min(), dates.max(), freq="D")
    daily_counts = dates.value_counts().reindex(all_dates, fill_value=0)

    daily = pd.DataFrame({
        "date": all_dates,
        "incidents": daily_counts.values,
    })

    daily["day_type"] = daily["date"].dt.dayofweek.apply(
        lambda day: "Weekend" if day >= 5 else "Weekday"
    )

    summary = daily.groupby("day_type").agg(
        total_incidents=("incidents", "sum"),
        number_of_days=("date", "count"),
        average_per_day=("incidents", "mean"),
    ).reset_index()

    return summary


def ranked_bars(ax, values, title, xlabel):
    """Draw a simple horizontal bar chart, with the largest value at the top."""
    values = values.sort_values()
    ax.barh(values.index.astype(str), values.values)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    return ax

def line_plot(ax, x, y, title, xlabel, ylabel, label):
    """This creates a line chart making annual comparisons easier for chapters with annual data"""
    ax.plot(x, y, marker="o", label=label)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    return ax

def plot_percentage_comparison(ax, df, year_column, first_column, second_column, first_label, second_label, title):
    """Plot two variables as percentage changes from the first year.
    
    Each variable is set to 0 in the first year, making the relative changes easier to compare.
    Returns the data with two calculated percentage-change columns

    Used: in chapter 1 (03-story) to compare Auto thefts patterns against Passenger Vehicle CPI
    """

    data = df.sort_values(year_column).copy()
    first_start = data[first_column].iloc[0]
    second_start = data[second_column].iloc[0]

    data["first_change_pct"] = (data[first_column] / first_start - 1) * 100
    data["second_change_pct"] = (data[second_column] / second_start - 1) * 100

    ax.plot(data[year_column], data["first_change_pct"], marker="o", label=first_label)
    ax.plot(data[year_column], data["second_change_pct"], marker="o", label=second_label)
    ax.axhline(0, linewidth=0.8, linestyle="--")
    ax.set_title(title)
    ax.set_xlabel("Year")
    ax.set_ylabel("Percentage change from first year")
    ax.legend()

    return data
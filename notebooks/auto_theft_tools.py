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

def key_numbers(annual_summary, annual_changes, neighbourhood_summary, weekday_summary, hourly_pct):
    """Display the main numbers reported in the Toronto auto theft 03-story notebook.
    
    Used in: Story notebook '03-story' to highlight the change in values when notebook is refreshed with new data.
    """

    # Chapter 1: Annual auto theft trends: rise and fall
    highest_theft = annual_summary.loc[annual_summary["theft_count"].idxmax()]
    largest_increase = annual_changes.loc[annual_changes["theft_change_pct"].idxmax()]
    largest_decline = annual_changes.loc[annual_changes["theft_change_pct"].idxmin()]

    # Chapter 2: Neighbourhoods theft patterns
    highest_neighbourhood = neighbourhood_summary.loc[neighbourhood_summary["theft_count"].idxmax()]
    highest_rate = neighbourhood_summary.loc[neighbourhood_summary["thefts_per_1000"].idxmax()]

    # Chapter 3: Weekday, weekend and hourly patterns
    weekday_avg = weekday_summary.loc[weekday_summary["day_type"] == "Weekday", "average_per_day"].iloc[0]
    weekend_avg = weekday_summary.loc[weekday_summary["day_type"] == "Weekend", "average_per_day"].iloc[0]

    return pd.Series({
        "study period": f"{annual_summary['year'].min()} to {annual_summary['year'].max()}",
        "highest theft year": f"{int(highest_theft['year'])} ({int(highest_theft['theft_count']):,})",
        "largest annual increase": f"{int(largest_increase['year'])} ({largest_increase['theft_change_pct']:.2f}%)",
        "largest annual decline": f"{int(largest_decline['year'])} ({largest_decline['theft_change_pct']:.2f}%)",
        "highest theft neighbourhood": highest_neighbourhood["neighbourhood"],
        "highest neighbourhood theft count": int(highest_neighbourhood["theft_count"]),
        "highest average annual theft rate": f"{highest_rate['neighbourhood']} ({highest_rate['thefts_per_1000']:.2f} per 1,000)",
        "weekday average": f"{weekday_avg:.2f} per day",
        "weekend average": f"{weekend_avg:.2f} per day",
        "peak weekday hour": f"{int(hourly_pct['Weekday'].idxmax()):02d}:00",
        "peak weekend hour": f"{int(hourly_pct['Weekend'].idxmax()):02d}:00",
    }, name="key number")
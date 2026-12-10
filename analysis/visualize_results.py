"""
Generate research figures for the Tang poetry
imagery knowledge graph.

Usage:
    python analysis/visualize_results.py
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


# --------------------------------------------------
# Project paths
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data"
RESULTS = ROOT / "analysis" / "results"
VALIDATION = ROOT / "analysis" / "validation"
FIGURES = ROOT / "analysis" / "figures"


# --------------------------------------------------
# Visual style
# --------------------------------------------------

COLORS = {
    "Retained": "#668578",
    "Substituted": "#BB9275",
    "Explicated": "#7893AB",
    "Generalized": "#B5A17B",
    "Added": "#A99BB0",
    "Omitted": "#A8B5AC",
    "Specified": "#D4C7B8"
}

BACKGROUND = "#FAF9F6"
TEXT = "#34443D"
GRID = "#DDE2DD"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "text.color": TEXT,
    "axes.labelcolor": TEXT,
    "xtick.color": TEXT,
    "ytick.color": TEXT,
    "axes.facecolor": BACKGROUND,
    "figure.facecolor": BACKGROUND,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none"
})


# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def read_csv(path):
    """Read CSV data."""

    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as f:

        return list(csv.DictReader(f))


def save_figure(fig, filename):
    """Export a figure in PNG and SVG formats."""

    FIGURES.mkdir(parents=True, exist_ok=True)

    for extension in ["png", "svg"]:

        path = FIGURES / f"{filename}.{extension}"

        fig.savefig(
            path,
            dpi=300,
            bbox_inches="tight",
            facecolor=BACKGROUND,
            pad_inches=0.25
        )

        print(f"Saved: {path.name}")

    plt.close(fig)


# --------------------------------------------------
# Figure 1: Translation outcome distribution
# --------------------------------------------------

def figure_1_outcome_distribution():
    """Visualize the seven translation outcomes."""

    rows = read_csv(
        VALIDATION / "outcome_distribution.csv"
    )

    poems = read_csv(DATA / "poems.csv")

    rows = sorted(
        rows,
        key=lambda row: int(row["count"]),
        reverse=True
    )

    outcomes = [
        row["outcome"]
        for row in rows
    ]

    counts = [
        int(row["count"])
        for row in rows
    ]

    total = sum(counts)

    if not total:
        raise ValueError("No rendering records found.")

    percentages = [
        count / total * 100
        for count in counts
    ]

    colors = [
        COLORS.get(outcome, "#999999")
        for outcome in outcomes
    ]

    # Create horizontal bar chart
    fig, ax = plt.subplots(figsize=(11, 6.5))

    fig.subplots_adjust(
        left=0.18,
        right=0.96,
        top=0.76,
        bottom=0.20
    )

    positions = range(len(outcomes))

    bars = ax.barh(
        positions,
        counts,
        color=colors,
        height=0.62,
        edgecolor="none"
    )

    ax.set_yticks(positions)
    ax.set_yticklabels(outcomes)
    ax.invert_yaxis()

    # Add count and percentage labels
    for bar, count, percentage in zip(
        bars, counts, percentages
    ):

        ax.text(
            count + max(counts) * 0.015,
            bar.get_y() + bar.get_height() / 2,
            f"{count} ({percentage:.2f}%)",
            va="center",
            fontsize=11,
            color=TEXT
        )

    # Axis settings
    ax.set_xlim(0, max(counts) * 1.27)

    ax.set_xlabel(
        "Number of image renderings",
        labelpad=12
    )

    ax.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    ax.set_axisbelow(True)

    ax.grid(
        axis="x",
        linestyle="--",
        color=GRID,
        linewidth=0.8
    )

    ax.tick_params(axis="both", length=0)

    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    # Title and subtitle
    fig.text(
        0.07,
        0.93,
        "Translation Outcome Distribution",
        fontsize=23,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.875,
        "Imagery in Tang Poetry and Its English Translations",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.825,
        f"{len(poems)} poems | {total} image renderings",
        fontsize=10,
        color="#68766D"
    )

    # Overall retention statistics
    retained = sum(
        count
        for outcome, count in zip(outcomes, counts)
        if outcome == "Retained"
    )

    non_retained = total - retained

    fig.text(
        0.07,
        0.09,
        f"Retained: {retained / total:.2%}"
        f"   |   Non-Retained: {non_retained / total:.2%}",
        fontsize=12,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.035,
        "Source: Final CSV annotations | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_01_outcome_distribution"
    )

# --------------------------------------------------
# Figure 2: Translation outcomes by poem
# --------------------------------------------------

def figure_2_outcomes_by_poem():
    """Compare retained and non-Retained renderings."""

    rows = read_csv(
        RESULTS / "E3_poems_by_changed_images.csv"
    )

    # Sort by changed count, percentage and title
    rows = sorted(
        rows,
        key=lambda row: (
            -int(row["changed"]),
            -int(row["percentChanged"]),
            row["poemLabel"]
        )
    )

    titles = [
        row["poemLabel"]
        for row in rows
    ]

    totals = [
        int(row["renderings"])
        for row in rows
    ]

    changed = [
        int(row["changed"])
        for row in rows
    ]

    retained = [
        total - change
        for total, change in zip(totals, changed)
    ]

    # Wrap long English poem titles
    from textwrap import fill

    titles = [
        fill(title, width=38)
        for title in titles
    ]

    fig, ax = plt.subplots(figsize=(13, 12))

    fig.subplots_adjust(
        left=0.36,
        right=0.94,
        top=0.84,
        bottom=0.10
    )

    positions = range(len(rows))

    # Retained renderings
    ax.barh(
        positions,
        retained,
        height=0.65,
        color=COLORS["Retained"],
        label="Retained"
    )

    # Non-Retained renderings
    ax.barh(
        positions,
        changed,
        left=retained,
        height=0.65,
        color="#BB9275",
        label="Non-Retained"
    )

    # Add count labels inside the bars
    for i, (r, c, t) in enumerate(
        zip(retained, changed, totals)
    ):

        if r > 0:
            ax.text(
                r / 2,
                i,
                str(r),
                ha="center",
                va="center",
                color="white",
                fontsize=10
            )

        if c > 0:
            ax.text(
                r + c / 2,
                i,
                str(c),
                ha="center",
                va="center",
                color=TEXT,
                fontsize=10
            )

        # Total renderings
        ax.text(
            t + 0.25,
            i,
            str(t),
            va="center",
            fontsize=10,
            color=TEXT
        )

    # Axis settings
    ax.set_yticks(positions)
    ax.set_yticklabels(titles, fontsize=10)
    ax.invert_yaxis()

    ax.set_xlim(0, max(totals) * 1.12)

    ax.set_xlabel(
        "Number of image renderings",
        labelpad=12
    )

    ax.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    ax.set_axisbelow(True)

    ax.grid(
        axis="x",
        linestyle="--",
        color=GRID,
        linewidth=0.8
    )

    ax.tick_params(axis="both", length=0)

    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    # Legend
    handles, labels = ax.get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper left",
        bbox_to_anchor=(0.065, 0.895),
        ncol=2,
        frameon=False,
        fontsize=11
    )

    # Title and subtitle
    fig.text(
        0.07,
        0.965,
        "Translation Outcomes by Poem",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.93,
        "Retained and non-Retained image renderings",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.045,
        f"{len(rows)} poems | "
        f"{sum(totals)} image renderings | "
        f"{sum(changed)} non-Retained renderings",
        fontsize=10,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.02,
        "Source: E3 SPARQL results | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_02_outcomes_by_poem"
    )

# --------------------------------------------------
# Figure 3: Non-Retained rate by poem
# --------------------------------------------------

def figure_3_non_retained_rate():
    """Compare relative frequencies across poems."""

    from textwrap import fill
    from matplotlib.ticker import PercentFormatter

    rows = read_csv(
        RESULTS / "E3_poems_by_changed_images.csv"
    )

    # Sort by exact non-Retained rate
    rows = sorted(
        rows,
        key=lambda row: (
            -int(row["changed"]) / int(row["renderings"]),
            -int(row["changed"]),
            row["poemLabel"]
        )
    )

    titles = [
        fill(row["poemLabel"], width=38)
        for row in rows
    ]

    totals = [
        int(row["renderings"])
        for row in rows
    ]

    changed = [
        int(row["changed"])
        for row in rows
    ]

    rates = [
        c / t * 100
        for c, t in zip(changed, totals)
    ]

    # Calculate the overall corpus rate
    overall_rate = (
        sum(changed) / sum(totals) * 100
    )

    # Highlight poems above the overall rate
    colors = [
        "#BB9275" if rate > overall_rate
        else COLORS["Retained"]
        for rate in rates
    ]

    fig, ax = plt.subplots(figsize=(13, 12))

    fig.subplots_adjust(
        left=0.36,
        right=0.92,
        top=0.84,
        bottom=0.10
    )

    positions = range(len(rows))

    bars = ax.barh(
        positions,
        rates,
        color=colors,
        height=0.65,
        edgecolor="none"
    )

    # Overall corpus reference line
    ax.axvline(
        overall_rate,
        color="#68766D",
        linestyle="--",
        linewidth=1.5,
        label=f"Overall corpus rate: {overall_rate:.2f}%",
        zorder=3
    )

    # Add percentage and count labels
    for bar, rate, c, t in zip(
        bars, rates, changed, totals
    ):

        ax.text(
            rate + 1.5,
            bar.get_y() + bar.get_height() / 2,
            f"{rate:.1f}% ({c}/{t})",
            va="center",
            fontsize=10,
            color=TEXT
        )

    # Axis settings
    ax.set_yticks(positions)
    ax.set_yticklabels(titles, fontsize=10)
    ax.invert_yaxis()

    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 20))

    ax.xaxis.set_major_formatter(
        PercentFormatter(xmax=100)
    )

    ax.set_xlabel(
        "Percentage of non-Retained renderings",
        labelpad=12
    )

    ax.set_axisbelow(True)

    ax.grid(
        axis="x",
        linestyle="--",
        color=GRID,
        linewidth=0.8
    )

    ax.tick_params(axis="both", length=0)

    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    # Reference line legend
    handles, labels = ax.get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper left",
        bbox_to_anchor=(0.065, 0.895),
        frameon=False,
        fontsize=11
    )

    # Title and subtitle
    fig.text(
        0.07,
        0.965,
        "Non-Retained Rate by Poem",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.93,
        "Relative frequency of non-Retained image renderings",
        fontsize=12,
        color="#68766D"
    )

    # Explanatory notes
    fig.text(
        0.07,
        0.065,
        "Ochre: above the overall corpus rate | "
        "Green: at or below the overall corpus rate",
        fontsize=10,
        color=TEXT
    )

    fig.text(
        0.07,
        0.042,
        f"{len(rows)} poems | "
        f"{sum(changed)} non-Retained / "
        f"{sum(totals)} total renderings",
        fontsize=10,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.02,
        "Source: E3 SPARQL results | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_03_non_retained_rate"
    )

# --------------------------------------------------
# Figure 4: Omitted images by poem
# --------------------------------------------------

def figure_4_omitted_images():
    """Visualize omitted image renderings per poem."""

    from textwrap import fill

    rows = read_csv(
        RESULTS / "A1_omitted_images_per_poem.csv"
    )

    poems = read_csv(DATA / "poems.csv")

    rows = sorted(
        rows,
        key=lambda row: (
            -int(row["omitted"]),
            row["poemLabel"]
        )
    )

    titles = [
        fill(row["poemLabel"], width=38)
        for row in rows
    ]

    counts = [
        int(row["omitted"])
        for row in rows
    ]

    total_omissions = sum(counts)
    total_poems = len(poems)
    affected_poems = len(rows)

    unaffected_poems = (
        total_poems - affected_poems
    )

    affected_rate = (
        affected_poems / total_poems * 100
    )

    fig, ax = plt.subplots(figsize=(11, 7))

    fig.subplots_adjust(
        left=0.36,
        right=0.92,
        top=0.76,
        bottom=0.23
    )

    positions = range(len(rows))

    bars = ax.barh(
        positions,
        counts,
        color="#BB9275",
        height=0.60,
        edgecolor="none"
    )

    # Add count labels
    for bar, count in zip(bars, counts):

        ax.text(
            count + 0.06,
            bar.get_y() + bar.get_height() / 2,
            str(count),
            va="center",
            fontsize=12,
            color=TEXT
        )

    # Axis settings
    ax.set_yticks(positions)
    ax.set_yticklabels(titles, fontsize=11)
    ax.invert_yaxis()

    ax.set_xlim(
        0,
        max(counts, default=1) * 1.25
    )

    ax.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    ax.set_xlabel(
        "Number of omitted image renderings",
        labelpad=12
    )

    ax.set_axisbelow(True)

    ax.grid(
        axis="x",
        linestyle="--",
        color=GRID,
        linewidth=0.8
    )

    ax.tick_params(axis="both", length=0)

    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    # Title and subtitle
    fig.text(
        0.07,
        0.94,
        "Omitted Images by Poem",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.885,
        "Distribution of omitted poetic imagery "
        "in English translations",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.825,
        f"{total_omissions} omitted renderings | "
        f"{affected_poems} affected poems",
        fontsize=11,
        fontweight="bold"
    )

    # Corpus-level summary
    fig.text(
        0.07,
        0.125,
        f"Poems with omissions: "
        f"{affected_poems}/{total_poems} "
        f"({affected_rate:.2f}%)",
        fontsize=12,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.085,
        f"Poems without recorded omissions: "
        f"{unaffected_poems}/{total_poems} "
        f"({100 - affected_rate:.2f}%)",
        fontsize=11,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.03,
        "Source: A1 SPARQL results | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_04_omitted_images"
    )

# --------------------------------------------------
# Figure 5: Sensory modality shifts
# --------------------------------------------------

def figure_5_modality_shifts():
    """Visualize sensory modality preservation and shifts."""

    from collections import Counter

    renderings = read_csv(DATA / "renderings.csv")

    realizations = read_csv(
        DATA / "realizations.csv"
    )

    evidence = read_csv(
        VALIDATION / "B1_evidence.csv"
    )

    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    comparable = 0
    unchanged = 0
    shifted = 0

    excluded_unpaired = 0
    excluded_missing = 0

    # Calculate modality statistics from the source CSV
    for row in renderings:

        source_id = row["source_realization_id"]
        target_id = row["target_realization_id"]

        if not source_id or not target_id:
            excluded_unpaired += 1
            continue

        source = realization_index[source_id]
        target = realization_index[target_id]

        from_modality = source["sensory_modality"]
        to_modality = target["sensory_modality"]

        if not from_modality or not to_modality:
            excluded_missing += 1
            continue

        comparable += 1

        if from_modality == to_modality:
            unchanged += 1
        else:
            shifted += 1

    if comparable == 0:
        raise ValueError(
            "No comparable sensory modality records."
        )

    if shifted != len(evidence):
        raise ValueError(
            "B1 evidence does not match the current data. "
            "Please rerun query validation."
        )

    shift_rate = shifted / comparable * 100
    unchanged_rate = unchanged / comparable * 100

    # Count observed transition types
    transitions = Counter(
        (
            row["source_modality"],
            row["target_modality"]
        )
        for row in evidence
    )

    # Create the figure
    fig = plt.figure(figsize=(12, 7.5))

    # Donut chart
    ax = fig.add_axes([0.06, 0.27, 0.43, 0.48])

    ax.pie(
        [unchanged, shifted],
        colors=[
            COLORS["Retained"],
            COLORS["Substituted"]
        ],
        startangle=90,
        counterclock=False,
        wedgeprops={
            "width": 0.28,
            "edgecolor": BACKGROUND,
            "linewidth": 0.8
        }
    )

    ax.text(
        0,
        0.08,
        f"{shift_rate:.2f}%",
        ha="center",
        va="center",
        fontsize=31,
        fontweight="bold",
        color=TEXT
    )

    ax.text(
        0,
        -0.15,
        "Modality shifted",
        ha="center",
        va="center",
        fontsize=11,
        color="#68766D"
    )

    ax.set_aspect("equal")

    # Title and subtitle
    fig.text(
        0.07,
        0.94,
        "Sensory Modality Shifts",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.885,
        "Sensory transformations in Tang poetry translation",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.83,
        f"{comparable} comparable image renderings",
        fontsize=11,
        fontweight="bold"
    )

    # Overall statistics
    fig.text(
        0.55,
        0.73,
        f"{unchanged} unchanged ({unchanged_rate:.2f}%)",
        fontsize=15,
        fontweight="bold",
        color=COLORS["Retained"]
    )

    fig.text(
        0.55,
        0.67,
        f"{shifted} shifted ({shift_rate:.2f}%)",
        fontsize=15,
        fontweight="bold",
        color=COLORS["Substituted"]
    )

    # Observed sensory transitions
    fig.text(
        0.55,
        0.57,
        "Observed Modality Shifts",
        fontsize=13,
        fontweight="bold"
    )

    y = 0.51

    for (source, target), count in sorted(
        transitions.items()
    ):

        fig.text(
            0.55,
            y,
            f"{source} → {target}  ({count})",
            fontsize=12,
            color=TEXT
        )

        y -= 0.045

        labels = sorted({
            row["image_label"]
            for row in evidence
            if row["source_modality"] == source
            and row["target_modality"] == target
        })

        fig.text(
            0.57,
            y,
            ", ".join(labels),
            fontsize=11,
            color="#68766D"
        )

        y -= 0.075

    # Denominator and exclusion notes
    fig.text(
        0.07,
        0.165,
        f"Comparable records: "
        f"{comparable}/{len(renderings)}",
        fontsize=11,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.115,
        f"Excluded: {excluded_unpaired} unpaired records "
        f"and {excluded_missing} records with missing modalities.",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.075,
        "The shift rate includes only paired renderings "
        "with both modalities annotated.",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.03,
        "Source: B1 validation | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_05_modality_shifts"
    )

# --------------------------------------------------
# Figure 6: Symbolism loss
# --------------------------------------------------

def figure_6_symbolism_loss():
    """Visualize symbolism loss and translation outcomes."""

    from collections import Counter

    renderings = read_csv(DATA / "renderings.csv")
    realizations = read_csv(DATA / "realizations.csv")
    images = read_csv(DATA / "images.csv")

    evidence = read_csv(
        VALIDATION / "C1_evidence.csv"
    )

    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    image_index = {
        row["image_id"]: row
        for row in images
    }

    symbolic_types = {
        "ConventionalSymbol",
        "PersonalSymbol"
    }

    symbolic_total = 0
    assessed = 0
    unassessed = 0
    not_lost = 0
    lost = 0

    outcome_counts = Counter()
    lost_ids = Counter()

    # Calculate symbolism statistics from source CSV
    for row in renderings:

        source_id = row["source_realization_id"]

        if not source_id:
            continue

        source = realization_index[source_id]
        image = image_index[source["image_id"]]

        if image["symbolism"] not in symbolic_types:
            continue

        symbolic_total += 1

        lost_value = (
            row["symbolism_lost"]
            .strip()
            .lower()
        )

        if lost_value == "true":

            assessed += 1
            lost += 1

            outcome_counts[row["outcome"]] += 1
            lost_ids[row["rendering_id"]] += 1

        elif lost_value == "false":

            assessed += 1
            not_lost += 1

        else:

            unassessed += 1

    if assessed == 0:
        raise ValueError(
            "No assessed symbolic renderings."
        )

    # Check that validation evidence is up to date
    evidence_ids = Counter(
        row["rendering_id"]
        for row in evidence
    )

    evidence_outcomes = Counter(
        row["outcome"]
        for row in evidence
    )

    if (
        lost_ids != evidence_ids
        or outcome_counts != evidence_outcomes
    ):
        raise ValueError(
            "C1 evidence does not match the current data. "
            "Please rerun query validation."
        )

    loss_rate = lost / assessed * 100
    not_lost_rate = not_lost / assessed * 100

    # Sort translation outcomes
    ordered = sorted(
        outcome_counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    outcomes = [
        item[0] for item in ordered
    ]

    counts = [
        item[1] for item in ordered
    ]

    colors = [
        COLORS.get(outcome, "#999999")
        for outcome in outcomes
    ]

    # Create figure
    fig = plt.figure(figsize=(12, 8))

    # Donut chart
    ax1 = fig.add_axes(
        [0.06, 0.30, 0.40, 0.45]
    )

    ax1.pie(
        [not_lost, lost],
        colors=[
            COLORS["Retained"],
            COLORS["Substituted"]
        ],
        startangle=90,
        counterclock=False,
        wedgeprops={
            "width": 0.28,
            "edgecolor": BACKGROUND,
            "linewidth": 0.8
        }
    )

    ax1.text(
        0,
        0.08,
        f"{loss_rate:.2f}%",
        ha="center",
        va="center",
        fontsize=30,
        fontweight="bold",
        color=TEXT
    )

    ax1.text(
        0,
        -0.15,
        "Symbolism lost",
        ha="center",
        va="center",
        fontsize=11,
        color="#68766D"
    )

    ax1.set_aspect("equal")

    # Donut chart labels
    fig.text(
        0.08,
        0.285,
        f"Not marked lost: {not_lost} "
        f"({not_lost_rate:.2f}%)",
        fontsize=11,
        color=COLORS["Retained"],
        fontweight="bold"
    )

    fig.text(
        0.08,
        0.245,
        f"Lost: {lost} ({loss_rate:.2f}%)",
        fontsize=11,
        color=COLORS["Substituted"],
        fontweight="bold"
    )

    # Outcome distribution bar chart
    ax2 = fig.add_axes(
        [0.59, 0.32, 0.32, 0.36]
    )

    positions = range(len(outcomes))

    bars = ax2.barh(
        positions,
        counts,
        color=colors,
        height=0.60,
        edgecolor="none"
    )

    ax2.set_yticks(positions)
    ax2.set_yticklabels(outcomes, fontsize=11)
    ax2.invert_yaxis()

    # Label each outcome
    for bar, count in zip(bars, counts):

        percentage = count / lost * 100

        ax2.text(
            count + max(counts, default=1) * 0.04,
            bar.get_y() + bar.get_height() / 2,
            f"{count} ({percentage:.0f}%)",
            va="center",
            fontsize=10,
            color=TEXT
        )

    ax2.set_xlim(
        0,
        max(counts, default=1) * 1.40
    )

    ax2.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    ax2.set_xlabel(
        "Number of renderings",
        labelpad=10
    )

    ax2.set_axisbelow(True)

    ax2.grid(
        axis="x",
        linestyle="--",
        color=GRID,
        linewidth=0.8
    )

    ax2.tick_params(axis="both", length=0)

    ax2.spines["left"].set_visible(False)
    ax2.spines["bottom"].set_color(GRID)

    if not outcomes:
        ax2.text(
            0.5,
            0.5,
            "No symbolism loss recorded",
            transform=ax2.transAxes,
            ha="center",
            va="center",
            fontsize=10
        )

    # Title and subtitle
    fig.text(
        0.07,
        0.94,
        "Symbolism Loss in Translation",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.89,
        "Symbolic transformations in Tang poetry "
        "and its English translations",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.835,
        f"{symbolic_total} symbolic source renderings | "
        f"{assessed} assessed",
        fontsize=11,
        fontweight="bold"
    )

    fig.text(
        0.52,
        0.75,
        "Symbolism Loss by Translation Outcome",
        fontsize=12,
        fontweight="bold"
    )

    # Denominator and interpretation
    retained_lost = outcome_counts["Retained"]

    if lost:

        fig.text(
            0.07,
            0.165,
            f"{retained_lost} of {lost} symbolism loss records "
            f"({retained_lost / lost:.0%}) "
            "are classified as Retained.",
            fontsize=11,
            fontweight="bold"
        )

    fig.text(
        0.07,
        0.115,
        f"Excluded from the loss rate: "
        f"{unassessed} unassessed symbolic rendering(s).",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.075,
        "Image retention does not necessarily "
        "imply symbolic preservation.",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.03,
        "Source: C1 validation | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_06_symbolism_loss"
    )

# --------------------------------------------------
# Figure 7: Juxtaposition in translation
# --------------------------------------------------

def figure_7_juxtaposition():
    """Visualize line-level juxtaposition transformations."""

    from collections import Counter

    lines = read_csv(DATA / "lines.csv")

    line_renderings = read_csv(
        DATA / "line_renderings.csv"
    )

    evidence = read_csv(
        VALIDATION / "D1_evidence.csv"
    )

    line_index = {
        row["line_id"]: row
        for row in lines
    }

    juxtaposed = 0
    assessed = 0
    preserved = 0
    broken = 0
    unassessed = 0

    broken_ids = Counter()

    # Calculate juxtaposition statistics
    for row in line_renderings:

        source = line_index[
            row["source_line_id"]
        ]

        if source["connection_mode"] != "Juxtaposed":
            continue

        juxtaposed += 1

        value = (
            row["juxtaposition_broken"]
            .strip()
            .lower()
        )

        if value == "true":

            assessed += 1
            broken += 1

            broken_ids[row["line_rendering_id"]] += 1

        elif value == "false":

            assessed += 1
            preserved += 1

        else:

            unassessed += 1

    if assessed == 0:
        raise ValueError(
            "No assessed juxtaposed line renderings."
        )

    # Check validation evidence
    evidence_ids = Counter(
        row["line_rendering_id"]
        for row in evidence
    )

    if broken_ids != evidence_ids:
        raise ValueError(
            "D1 evidence does not match the current data. "
            "Please rerun query validation and check "
            "annotation consistency."
        )

    broken_rate = broken / assessed * 100
    preserved_rate = preserved / assessed * 100

    # Count recorded connective expressions
    connective_counts = Counter(
        row["added_connective"]
        for row in evidence
        if row["added_connective"].strip()
    )

    # Create figure
    fig = plt.figure(figsize=(12, 8))

    # Donut chart
    ax = fig.add_axes(
        [0.06, 0.30, 0.43, 0.46]
    )

    ax.pie(
        [preserved, broken],
        colors=[
            COLORS["Retained"],
            COLORS["Substituted"]
        ],
        startangle=90,
        counterclock=False,
        wedgeprops={
            "width": 0.28,
            "edgecolor": BACKGROUND,
            "linewidth": 0.8
        }
    )

    ax.text(
        0,
        0.08,
        f"{broken_rate:.2f}%",
        ha="center",
        va="center",
        fontsize=30,
        fontweight="bold",
        color=TEXT
    )

    ax.text(
        0,
        -0.15,
        "Juxtaposition broken",
        ha="center",
        va="center",
        fontsize=11,
        color="#68766D"
    )

    ax.set_aspect("equal")

    # Overall statistics
    fig.text(
        0.54,
        0.73,
        f"{preserved} preserved "
        f"({preserved_rate:.2f}%)",
        fontsize=15,
        fontweight="bold",
        color=COLORS["Retained"]
    )

    fig.text(
        0.54,
        0.67,
        f"{broken} broken "
        f"({broken_rate:.2f}%)",
        fontsize=15,
        fontweight="bold",
        color=COLORS["Substituted"]
    )

    # Illustrative case
    case = next(
        (
            row for row in evidence
            if row["source_line_id"]
            == "niaomingjian_zh_L1"
        ),
        None
    )

    if case:

        fig.text(
            0.54,
            0.56,
            "Illustrative Case",
            fontsize=14,
            fontweight="bold"
        )

        fig.text(
            0.54,
            0.515,
            "Birds Calling in the Ravine, L1",
            fontsize=11,
            color="#68766D"
        )

        fig.text(
            0.54,
            0.46,
            "Source: Juxtaposed",
            fontsize=12,
            color=TEXT
        )

        fig.text(
            0.54,
            0.415,
            "Human stillness | Falling blossoms",
            fontsize=11,
            color=TEXT
        )

        fig.text(
            0.54,
            0.35,
            "Target: Explicitly connected",
            fontsize=12,
            color=TEXT
        )

        fig.text(
            0.54,
            0.30,
            f"Added connective: "
            f"{case['added_connective']}",
            fontsize=12,
            fontweight="bold",
            color=COLORS["Substituted"]
        )

    # Title and subtitle
    fig.text(
        0.07,
        0.94,
        "Juxtaposition in Translation",
        fontsize=24,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.89,
        "Structural transformations of poetic imagery "
        "in English translations",
        fontsize=12,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.835,
        f"{assessed} assessed juxtaposed line renderings",
        fontsize=11,
        fontweight="bold"
    )

    # Denominator and interpretation
    fig.text(
        0.07,
        0.18,
        f"Juxtaposed line renderings: "
        f"{juxtaposed}/{len(line_renderings)} | "
        f"Unassessed: {unassessed}",
        fontsize=11,
        fontweight="bold"
    )

    fig.text(
        0.07,
        0.13,
        f"{len(connective_counts)} distinct recorded "
        "connective expressions or expression groups.",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.075,
        "Image retention does not necessarily imply "
        "the preservation of poetic structure.",
        fontsize=10,
        color="#68766D"
    )

    fig.text(
        0.07,
        0.03,
        "Source: D1 validation | Imagery Trace / KRKE",
        fontsize=9,
        color="#68766D"
    )

    save_figure(
        fig,
        "figure_07_juxtaposition"
    )



# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    print("Generating research figures...")
    print("-" * 60)

    figure_1_outcome_distribution()
    figure_2_outcomes_by_poem()
    figure_3_non_retained_rate()
    figure_4_omitted_images()
    figure_5_modality_shifts()
    figure_6_symbolism_loss()
    figure_7_juxtaposition()

    print("-" * 60)
    print("All figures generated successfully.")
    print(f"Output directory: {FIGURES}")

if __name__ == "__main__":
    main()

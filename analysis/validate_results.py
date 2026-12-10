"""
Independently validate SPARQL query results
against the original CSV annotations.

Usage:
    python analysis/validate_results.py
"""

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "analysis" / "results"
VALIDATION = ROOT / "analysis" / "validation"


def read_csv(path):
    """Read a CSV file as a list of dictionaries."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, headers, rows):
    """Save validation results to a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def validate_a1():
    """Validate omitted image counts independently."""

    poems = read_csv(DATA / "poems.csv")
    renderings = read_csv(DATA / "renderings.csv")
    realizations = read_csv(DATA / "realizations.csv")
    lines = read_csv(DATA / "lines.csv")

    # Create lookup dictionaries
    poem_index = {
        row["poem_id"]: row
        for row in poems
    }

    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    line_index = {
        row["line_id"]: row
        for row in lines
    }

    counts = Counter()
    evidence = []

    print("\nA1 — Omitted images per poem")
    print("-" * 75)

    # Count omitted renderings directly from CSV
    for row in renderings:
        if row["outcome"] != "Omitted":
            continue

        source_id = row["source_realization_id"]
        realization = realization_index[source_id]

        line_id = realization["line_id"]
        line = line_index[line_id]

        poem_id = line["poem_id"]
        poem = poem_index[poem_id]

        counts[poem_id] += 1

        evidence.append([
            poem_id,
            poem["title_zh"],
            poem["title_en_site"],
            line_id,
            row["rendering_id"],
            source_id,
            realization["surface_form"]
        ])

    # Read SPARQL results
    sparql_rows = read_csv(
        RESULTS / "A1_omitted_images_per_poem.csv"
    )

    sparql_counts = Counter()

    for row in sparql_rows:
        sparql_counts[row["poemLabel"]] += int(row["omitted"])

    # Convert poem IDs to English titles
    csv_counts = Counter()

    for poem_id, count in counts.items():
        title = poem_index[poem_id]["title_en_site"]
        csv_counts[title] += count

    # Compare every poem, including poems with zero omissions
    all_titles = (
        {row["title_en_site"] for row in poems}
        | set(sparql_counts)
    )

    comparison = []

    print("\nPer-poem comparison:")
    print("-" * 75)

    for title in sorted(all_titles):

        csv_count = csv_counts.get(title, 0)
        sparql_count = sparql_counts.get(title, 0)

        expected_presence = title in csv_counts
        actual_presence = title in sparql_counts

        status = (
            "PASS"
            if csv_count == sparql_count
            and expected_presence == actual_presence
            else "FAIL"
        )

        comparison.append([
            title,
            csv_count,
            sparql_count,
            csv_count - sparql_count,
            status
        ])

        print(
            f"{title:48s} "
            f"CSV={csv_count:2d} "
            f"SPARQL={sparql_count:2d} "
            f"{status}"
        )

    # Save detailed comparison
    write_csv(
        VALIDATION / "A1_validation.csv",
        [
            "poem_title",
            "csv_count",
            "sparql_count",
            "difference",
            "status"
        ],
        comparison
    )

    # Save source evidence for manual inspection
    write_csv(
        VALIDATION / "A1_evidence.csv",
        [
            "poem_id",
            "title_zh",
            "title_en",
            "line_id",
            "rendering_id",
            "source_realization_id",
            "surface_form"
        ],
        evidence
    )

    # Overall validation
    csv_total = sum(csv_counts.values())
    sparql_total = sum(sparql_counts.values())

    passed = sum(
        row[-1] == "PASS"
        for row in comparison
    )

    failed = sum(
        row[-1] == "FAIL"
        for row in comparison
    )

    overall = (
        "PASS"
        if failed == 0
        and csv_total == sparql_total
        and len(counts) == len(sparql_rows)
        and len(all_titles) == len(poems)
        else "FAIL"
    )

    print("\nValidation summary:")
    print("-" * 75)
    print(f"CSV omitted renderings: {csv_total}")
    print(f"SPARQL omitted renderings: {sparql_total}")
    print(f"CSV affected poems: {len(counts)}")
    print(f"SPARQL affected poems: {len(sparql_rows)}")
    print(f"Poems checked: {len(comparison)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"A1 overall validation: {overall}")
    print(f"Reports saved to: {VALIDATION}")

    return overall == "PASS"

def validate_a2():
    """Validate substituted image records independently."""

    renderings = read_csv(DATA / "renderings.csv")
    realizations = read_csv(DATA / "realizations.csv")
    images = read_csv(DATA / "images.csv")

    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    image_index = {
        row["image_id"]: row
        for row in images
    }

    expected = Counter()
    evidence = []

    print("\nA2 — Substituted images")
    print("-" * 75)

    # Extract substituted renderings directly from CSV
    for row in renderings:
        if row["outcome"] != "Substituted":
            continue

        source = realization_index[
            row["source_realization_id"]
        ]

        target = realization_index[
            row["target_realization_id"]
        ]

        image = image_index[source["image_id"]]

        key = (
            image["label_en"],
            source["surface_form"],
            target["surface_form"]
        )

        expected[key] += 1

        evidence.append([
            row["rendering_id"],
            row["translation_id"],
            source["line_id"],
            source["image_id"],
            image["label_en"],
            source["surface_form"],
            target["surface_form"]
        ])

    # Read actual SPARQL results
    sparql_rows = read_csv(
        RESULTS / "A2_substituted_images.csv"
    )

    actual = Counter(
        (
            row["imageLabel"],
            row["sourceForm"],
            row["targetForm"]
        )
        for row in sparql_rows
    )

    # Compare complete records, including duplicates
    all_keys = set(expected) | set(actual)

    comparison = []

    for key in sorted(all_keys):
        csv_count = expected[key]
        sparql_count = actual[key]

        status = (
            "PASS"
            if csv_count == sparql_count
            else "FAIL"
        )

        comparison.append([
            *key,
            csv_count,
            sparql_count,
            status
        ])

        print(
            f"{key[0]} | {key[1]} | "
            f"{key[2]} | {status}"
        )

    # Save validation report
    write_csv(
        VALIDATION / "A2_validation.csv",
        [
            "image_label",
            "source_form",
            "target_form",
            "csv_count",
            "sparql_count",
            "status"
        ],
        comparison
    )

    # Save evidence for manual inspection
    write_csv(
        VALIDATION / "A2_evidence.csv",
        [
            "rendering_id",
            "translation_id",
            "source_line_id",
            "image_id",
            "image_label",
            "source_form",
            "target_form"
        ],
        evidence
    )

    matched = sum(
        (expected & actual).values()
    )

    missing = sum(
        (expected - actual).values()
    )

    unexpected = sum(
        (actual - expected).values()
    )

    success = expected == actual

    print("\nValidation summary:")
    print("-" * 75)
    print(f"CSV substituted renderings: {sum(expected.values())}")
    print(f"SPARQL result rows: {sum(actual.values())}")
    print(f"Matched records: {matched}")
    print(f"Missing records: {missing}")
    print(f"Unexpected records: {unexpected}")
    print(
        "A2 overall validation: "
        + ("PASS" if success else "FAIL")
    )
    print(f"Reports saved to: {VALIDATION}")

    return success

def validate_b1():
    """Validate sensory modality shifts independently."""

    renderings = read_csv(DATA / "renderings.csv")
    realizations = read_csv(DATA / "realizations.csv")
    images = read_csv(DATA / "images.csv")

    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    image_index = {
        row["image_id"]: row
        for row in images
    }

    namespace = (
        "https://imagery-trace.github.io/KRKE/imagery#"
    )

    expected = Counter()
    evidence = []

    comparable = 0
    excluded_unpaired = 0
    excluded_missing_modality = 0

    print("\nB1 — Sensory modality shifts")
    print("-" * 75)

    # Compare source and target sensory modalities
    for row in renderings:

        source_id = row["source_realization_id"]
        target_id = row["target_realization_id"]

        # Exclude renderings without both realizations
        if not source_id or not target_id:
            excluded_unpaired += 1
            continue

        source = realization_index[source_id]
        target = realization_index[target_id]

        from_modality = source["sensory_modality"]
        to_modality = target["sensory_modality"]

        # Exclude unassessed modalities
        if not from_modality or not to_modality:
            excluded_missing_modality += 1
            continue

        comparable += 1

        # Only count actual modality changes
        if from_modality == to_modality:
            continue

        image = image_index[source["image_id"]]

        key = (
            image["label_en"],
            namespace + from_modality,
            namespace + to_modality
        )

        expected[key] += 1

        evidence.append([
            row["rendering_id"],
            row["translation_id"],
            source["line_id"],
            source["image_id"],
            image["label_en"],
            source["surface_form"],
            target["surface_form"],
            from_modality,
            to_modality,
            row["outcome"]
        ])

        print(
            f"{source['surface_form']} -> "
            f"{target['surface_form']} | "
            f"{from_modality} -> {to_modality}"
        )

    # Read actual SPARQL results
    sparql_rows = read_csv(
        RESULTS / "B1_modality_shifts.csv"
    )

    actual = Counter(
        (
            row["imageLabel"],
            row["fromModality"],
            row["toModality"]
        )
        for row in sparql_rows
    )

    # Compare complete records and their multiplicities
    all_keys = set(expected) | set(actual)

    comparison = []

    print("\nRecord comparison:")
    print("-" * 75)

    for key in sorted(all_keys):

        csv_count = expected[key]
        sparql_count = actual[key]

        status = (
            "PASS"
            if csv_count == sparql_count
            else "FAIL"
        )

        comparison.append([
            *key,
            csv_count,
            sparql_count,
            status
        ])

        print(
            f"{key[0]} | "
            f"{key[1].rsplit('#', 1)[-1]} -> "
            f"{key[2].rsplit('#', 1)[-1]} | "
            f"{status}"
        )

    # Save validation report
    write_csv(
        VALIDATION / "B1_validation.csv",
        [
            "image_label",
            "from_modality",
            "to_modality",
            "csv_count",
            "sparql_count",
            "status"
        ],
        comparison
    )

    # Save evidence for manual inspection
    write_csv(
        VALIDATION / "B1_evidence.csv",
        [
            "rendering_id",
            "translation_id",
            "source_line_id",
            "image_id",
            "image_label",
            "source_form",
            "target_form",
            "source_modality",
            "target_modality",
            "outcome"
        ],
        evidence
    )

    matched = sum(
        (expected & actual).values()
    )

    missing = sum(
        (expected - actual).values()
    )

    unexpected = sum(
        (actual - expected).values()
    )

    changed = sum(expected.values())

    success = expected == actual

    print("\nValidation summary:")
    print("-" * 75)

    print(f"Total renderings: {len(renderings)}")
    print(f"Excluded unpaired: {excluded_unpaired}")
    print(
        f"Excluded missing modality: "
        f"{excluded_missing_modality}"
    )
    print(f"Comparable renderings: {comparable}")
    print(f"Unchanged modalities: {comparable - changed}")
    print(f"CSV modality shifts: {changed}")
    print(f"SPARQL result rows: {sum(actual.values())}")
    print(f"Matched records: {matched}")
    print(f"Missing records: {missing}")
    print(f"Unexpected records: {unexpected}")

    if comparable:
        print(
            f"Modality shift rate: "
            f"{changed / comparable:.2%}"
        )

    print(
        "B1 overall validation: "
        + ("PASS" if success else "FAIL")
    )

    print(f"Reports saved to: {VALIDATION}")

    return success

def validate_c1():
    """Validate symbolism loss records independently."""

    renderings = read_csv(DATA / "renderings.csv")
    realizations = read_csv(DATA / "realizations.csv")
    images = read_csv(DATA / "images.csv")
    poems = read_csv(DATA / "poems.csv")
    translations = read_csv(DATA / "translations.csv")

    # Create lookup dictionaries
    realization_index = {
        row["realization_id"]: row
        for row in realizations
    }

    image_index = {
        row["image_id"]: row
        for row in images
    }

    poem_index = {
        row["poem_id"]: row
        for row in poems
    }

    translation_index = {
        row["translation_id"]: row
        for row in translations
    }

    namespace = (
        "https://imagery-trace.github.io/KRKE/imagery#"
    )

    symbolic_types = {
        "ConventionalSymbol",
        "PersonalSymbol"
    }

    expected = Counter()
    evidence = []
    outcome_counts = Counter()

    assessed = 0
    preserved = 0
    unassessed = 0
    symbolic_total = 0

    print("\nC1 — Symbolism lost")
    print("-" * 75)

    # Examine symbolic source images
    for row in renderings:

        source_id = row["source_realization_id"]

        if not source_id:
            continue

        source = realization_index[source_id]
        image = image_index[source["image_id"]]

        symbolism = image["symbolism"]

        # Only conventional or personal symbols
        if symbolism not in symbolic_types:
            continue

        symbolic_total += 1

        lost = row["symbolism_lost"].strip().lower()

        # Distinguish assessed and unassessed records
        if lost in {"true", "false"}:
            assessed += 1
        else:
            unassessed += 1

        if lost == "false":
            preserved += 1

        # Only include records with symbolism lost
        if lost != "true":
            continue

        translation = translation_index[
            row["translation_id"]
        ]

        poem = poem_index[translation["poem_id"]]

        key = (
            poem["title_en_site"],
            image["label_en"],
            namespace + symbolism,
            source["surface_form"],
            namespace + row["outcome"]
        )

        expected[key] += 1
        outcome_counts[row["outcome"]] += 1

        target_id = row["target_realization_id"]

        target_form = (
            realization_index[target_id]["surface_form"]
            if target_id
            else ""
        )

        evidence.append([
            row["rendering_id"],
            row["translation_id"],
            poem["poem_id"],
            poem["title_zh"],
            poem["title_en_site"],
            source["line_id"],
            source["image_id"],
            image["label_en"],
            symbolism,
            source["surface_form"],
            target_form,
            row["outcome"],
            row["symbolism_lost"],
            row["symbolism_explained"]
        ])

    # Read actual SPARQL results
    sparql_rows = read_csv(
        RESULTS / "C1_symbolism_lost.csv"
    )

    actual = Counter(
        (
            row["poemLabel"],
            row["imageLabel"],
            row["symbolism"],
            row["sourceForm"],
            row["outcome"]
        )
        for row in sparql_rows
    )

    # Compare complete records
    all_keys = set(expected) | set(actual)

    comparison = []

    print("\nRecord comparison:")
    print("-" * 75)

    for key in sorted(all_keys):

        csv_count = expected[key]
        sparql_count = actual[key]

        status = (
            "PASS"
            if csv_count == sparql_count
            else "FAIL"
        )

        comparison.append([
            *key,
            csv_count,
            sparql_count,
            status
        ])

        print(
            f"{key[0]} | "
            f"{key[3]} | "
            f"{key[4].rsplit('#', 1)[-1]} | "
            f"{status}"
        )

    # Save validation report
    write_csv(
        VALIDATION / "C1_validation.csv",
        [
            "poem_label",
            "image_label",
            "symbolism",
            "source_form",
            "outcome",
            "csv_count",
            "sparql_count",
            "status"
        ],
        comparison
    )

    # Save evidence for manual inspection
    write_csv(
        VALIDATION / "C1_evidence.csv",
        [
            "rendering_id",
            "translation_id",
            "poem_id",
            "title_zh",
            "title_en",
            "source_line_id",
            "image_id",
            "image_label",
            "symbolism",
            "source_form",
            "target_form",
            "outcome",
            "symbolism_lost",
            "symbolism_explained"
        ],
        evidence
    )

    # Calculate validation statistics
    matched = sum(
        (expected & actual).values()
    )

    missing = sum(
        (expected - actual).values()
    )

    unexpected = sum(
        (actual - expected).values()
    )

    lost_total = sum(expected.values())

    success = expected == actual

    print("\nSymbolism statistics:")
    print("-" * 75)

    print(f"Symbolic source renderings: {symbolic_total}")
    print(f"Assessed symbolic renderings: {assessed}")
    print(f"Unassessed symbolic renderings: {unassessed}")
    print(f"Symbolism not marked lost: {preserved}")
    print(f"Symbolism lost: {lost_total}")

    if assessed:
        print(
            f"Symbolism loss rate: "
            f"{lost_total / assessed:.2%}"
        )

    print("\nSymbolism loss by outcome:")

    for outcome, count in sorted(
        outcome_counts.items()
    ):
        print(f"{outcome:20s} {count}")

    print("\nValidation summary:")
    print("-" * 75)

    print(f"CSV symbolism loss records: {lost_total}")
    print(f"SPARQL result rows: {sum(actual.values())}")
    print(f"Matched records: {matched}")
    print(f"Missing records: {missing}")
    print(f"Unexpected records: {unexpected}")

    print(
        "C1 overall validation: "
        + ("PASS" if success else "FAIL")
    )

    print(f"Reports saved to: {VALIDATION}")

    return success

def validate_d1():
    """Validate broken juxtaposition records independently."""

    line_renderings = read_csv(
        DATA / "line_renderings.csv"
    )

    lines = read_csv(DATA / "lines.csv")
    poems = read_csv(DATA / "poems.csv")

    line_index = {
        row["line_id"]: row
        for row in lines
    }

    poem_index = {
        row["poem_id"]: row
        for row in poems
    }

    expected = Counter()
    evidence = []
    issues = []

    juxtaposed = 0
    assessed = 0
    broken = 0
    preserved = 0
    unassessed = 0

    print("\nD1 — Broken juxtaposition")
    print("-" * 75)

    for row in line_renderings:

        line = line_index[row["source_line_id"]]
        poem = poem_index[line["poem_id"]]

        connection_mode = line["connection_mode"]

        broken_value = (
            row["juxtaposition_broken"]
            .strip()
            .lower()
        )

        connective = row["added_connective"]

        # Additional annotation consistency statistics
        if connection_mode == "Juxtaposed":

            juxtaposed += 1

            if broken_value == "true":
                assessed += 1
                broken += 1

            elif broken_value == "false":
                assessed += 1
                preserved += 1

            else:
                unassessed += 1

        # Check consistency between lines and line renderings
        if broken_value == "true":

            if connection_mode != "Juxtaposed":
                issues.append([
                    row["line_rendering_id"],
                    row["source_line_id"],
                    line["text_zh"],
                    "Source line is not marked Juxtaposed"
                ])

            if not connective.strip():
                issues.append([
                    row["line_rendering_id"],
                    row["source_line_id"],
                    line["text_zh"],
                    "Missing added connective"
                ])

        # Reproduce the actual SPARQL query conditions
        if broken_value != "true":
            continue

        if not connective.strip():
            continue

        key = (
            line["text_zh"],
            connective
        )

        expected[key] += 1

        evidence.append([
            row["line_rendering_id"],
            row["translation_id"],
            poem["poem_id"],
            poem["title_zh"],
            row["source_line_id"],
            row["target_line_id"],
            line["text_zh"],
            connection_mode,
            connective,
            broken_value
        ])

    # Read actual SPARQL results
    sparql_rows = read_csv(
        RESULTS / "D1_broken_juxtaposition.csv"
    )

    actual = Counter(
        (
            row["sourceText"],
            row["connective"]
        )
        for row in sparql_rows
    )

    # Compare complete records and multiplicities
    all_keys = set(expected) | set(actual)

    comparison = []

    print("\nRecord comparison:")
    print("-" * 75)

    for key in sorted(all_keys):

        csv_count = expected[key]
        sparql_count = actual[key]

        status = (
            "PASS"
            if csv_count == sparql_count
            else "FAIL"
        )

        comparison.append([
            *key,
            csv_count,
            sparql_count,
            status
        ])

        print(
            f"{key[0]} | {key[1]} | {status}"
        )

    # Save validation report
    write_csv(
        VALIDATION / "D1_validation.csv",
        [
            "source_text",
            "connective",
            "csv_count",
            "sparql_count",
            "status"
        ],
        comparison
    )

    # Save evidence for manual inspection
    write_csv(
        VALIDATION / "D1_evidence.csv",
        [
            "line_rendering_id",
            "translation_id",
            "poem_id",
            "title_zh",
            "source_line_id",
            "target_line_id",
            "source_text",
            "connection_mode",
            "added_connective",
            "juxtaposition_broken"
        ],
        evidence
    )

    # Save additional annotation consistency issues
    write_csv(
        VALIDATION / "D1_consistency_issues.csv",
        [
            "line_rendering_id",
            "source_line_id",
            "source_text",
            "issue"
        ],
        issues
    )

    # Calculate validation statistics
    matched = sum(
        (expected & actual).values()
    )

    missing = sum(
        (expected - actual).values()
    )

    unexpected = sum(
        (actual - expected).values()
    )

    success = expected == actual

    print("\nJuxtaposition statistics:")
    print("-" * 75)

    print(
        f"Total line renderings: "
        f"{len(line_renderings)}"
    )

    print(
        f"Renderings of juxtaposed lines: "
        f"{juxtaposed}"
    )

    print(f"Assessed juxtaposition: {assessed}")
    print(f"Unassessed juxtaposition: {unassessed}")
    print(f"Juxtaposition preserved: {preserved}")
    print(f"Juxtaposition broken: {broken}")

    if assessed:
        print(
            f"Juxtaposition break rate: "
            f"{broken / assessed:.2%}"
        )

    print("\nValidation summary:")
    print("-" * 75)

    print(
        f"CSV broken juxtaposition records: "
        f"{sum(expected.values())}"
    )

    print(
        f"SPARQL result rows: "
        f"{sum(actual.values())}"
    )

    print(f"Matched records: {matched}")
    print(f"Missing records: {missing}")
    print(f"Unexpected records: {unexpected}")

    print(
        "D1 overall validation: "
        + ("PASS" if success else "FAIL")
    )

    print(
        f"Additional consistency issues: "
        f"{len(issues)}"
    )

    for issue in issues:
        print(f"WARNING: {issue[2]} | {issue[3]}")

    print(f"Reports saved to: {VALIDATION}")

    return success

def validate_e3():
    """Validate non-Retained rendering counts per poem."""

    renderings = read_csv(DATA / "renderings.csv")
    translations = read_csv(DATA / "translations.csv")
    poems = read_csv(DATA / "poems.csv")

    # Create lookup dictionaries
    translation_index = {
        row["translation_id"]: row
        for row in translations
    }

    poem_index = {
        row["poem_id"]: row
        for row in poems
    }

    total_counts = Counter()
    changed_counts = Counter()
    outcome_counts = Counter()

    evidence = []

    print("\nE3 — Poems by changed images")
    print("-" * 75)

    # Calculate statistics directly from CSV
    for row in renderings:

        outcome = row["outcome"]

        # SPARQL requires an outcome property
        if not outcome:
            continue

        translation = translation_index[
            row["translation_id"]
        ]

        poem_id = translation["poem_id"]
        poem = poem_index[poem_id]

        title = poem["title_en_site"]

        total_counts[title] += 1
        outcome_counts[outcome] += 1

        is_changed = outcome != "Retained"

        if is_changed:
            changed_counts[title] += 1

        evidence.append([
            poem_id,
            poem["title_zh"],
            title,
            row["translation_id"],
            row["rendering_id"],
            outcome,
            str(is_changed).lower()
        ])

    # Calculate expected results
    expected = Counter()

    for title, total in total_counts.items():

        changed = changed_counts[title]

        # Match SPARQL ROUND for non-negative values
        # Avoid Python's round-to-even behaviour
        percent = (
            200 * changed + total
        ) // (2 * total)

        expected[
            (title, total, changed, percent)
        ] += 1

    # Read actual SPARQL results
    sparql_rows = read_csv(
        RESULTS / "E3_poems_by_changed_images.csv"
    )

    actual = Counter(
        (
            row["poemLabel"],
            int(row["renderings"]),
            int(row["changed"]),
            int(row["percentChanged"])
        )
        for row in sparql_rows
    )

    # Compare complete records and multiplicities
    all_keys = set(expected) | set(actual)

    comparison = []

    print("\nPer-poem comparison:")
    print("-" * 75)

    for key in sorted(
        all_keys,
        key=lambda item: (-item[2], -item[3], item[0])
    ):

        title, total, changed, percent = key

        csv_count = expected[key]
        sparql_count = actual[key]

        status = (
            "PASS"
            if csv_count == sparql_count
            else "FAIL"
        )

        comparison.append([
            title,
            total,
            changed,
            percent,
            csv_count,
            sparql_count,
            status
        ])

        print(
            f"{title:48s} "
            f"{changed:2d}/{total:2d} "
            f"{percent:3d}% "
            f"{status}"
        )

    # Save validation report
    write_csv(
        VALIDATION / "E3_validation.csv",
        [
            "poem_label",
            "total_renderings",
            "changed_renderings",
            "percent_changed",
            "csv_count",
            "sparql_count",
            "status"
        ],
        comparison
    )

    # Save rendering-level evidence
    write_csv(
        VALIDATION / "E3_evidence.csv",
        [
            "poem_id",
            "title_zh",
            "title_en",
            "translation_id",
            "rendering_id",
            "outcome",
            "is_changed"
        ],
        evidence
    )

    # Calculate overall translation outcome distribution
    total_renderings = sum(outcome_counts.values())
    retained = outcome_counts["Retained"]
    non_retained = total_renderings - retained

    distribution = []

    print("\nTranslation outcome distribution:")
    print("-" * 75)

    for outcome, count in sorted(
        outcome_counts.items(),
        key=lambda item: (-item[1], item[0])
    ):

        percentage = (
            100 * count / total_renderings
            if total_renderings
            else 0
        )

        distribution.append([
            outcome,
            count,
            round(percentage, 2)
        ])

        print(
            f"{outcome:20s} "
            f"{count:3d} "
            f"{percentage:6.2f}%"
        )

    # Save distribution for later visualization
    write_csv(
        VALIDATION / "outcome_distribution.csv",
        [
            "outcome",
            "count",
            "percentage"
        ],
        distribution
    )

    # Calculate validation statistics
    matched = sum(
        (expected & actual).values()
    )

    missing = sum(
        (expected - actual).values()
    )

    unexpected = sum(
        (actual - expected).values()
    )

    sparql_total = sum(
        int(row["renderings"])
        for row in sparql_rows
    )

    sparql_changed = sum(
        int(row["changed"])
        for row in sparql_rows
    )

    success = (
        expected == actual
        and total_renderings == sparql_total
        and non_retained == sparql_changed
    )

    print("\nOverall translation statistics:")
    print("-" * 75)

    print(f"Total renderings: {total_renderings}")
    print(f"Retained renderings: {retained}")
    print(f"Non-Retained renderings: {non_retained}")

    if total_renderings:

        print(
            f"Retained rate: "
            f"{retained / total_renderings:.2%}"
        )

        print(
            f"Non-Retained rate: "
            f"{non_retained / total_renderings:.2%}"
        )

    print("\nValidation summary:")
    print("-" * 75)

    print(f"CSV poem groups: {len(total_counts)}")
    print(f"SPARQL result rows: {len(sparql_rows)}")
    print(f"CSV total renderings: {total_renderings}")
    print(f"SPARQL total renderings: {sparql_total}")
    print(f"CSV changed renderings: {non_retained}")
    print(f"SPARQL changed renderings: {sparql_changed}")
    print(f"Matched records: {matched}")
    print(f"Missing records: {missing}")
    print(f"Unexpected records: {unexpected}")

    print(
        "E3 overall validation: "
        + ("PASS" if success else "FAIL")
    )

    print(f"Reports saved to: {VALIDATION}")

    return success



def main():
    checks = {
        "A1": validate_a1(),
        "A2": validate_a2(),
        "B1": validate_b1(),
        "C1": validate_c1(),
        "D1": validate_d1(),
        "E3": validate_e3()
    }

    print("\nOVERALL QUERY VALIDATION")
    print("-" * 75)

    summary = []

    for query_id, success in checks.items():
        status = "PASS" if success else "FAIL"

        print(f"{query_id}: {status}")
        summary.append([query_id, status])

    write_csv(
        VALIDATION / "validation_summary.csv",
        ["query_id", "status"],
        summary
    )

    passed = sum(checks.values())

    print("-" * 75)
    print(f"Queries validated: {len(checks)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(checks) - passed}")

    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

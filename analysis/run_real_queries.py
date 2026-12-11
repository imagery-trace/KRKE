"""
Run all SPARQL queries against the full poetry knowledge graph.

Outputs:
    analysis/results/*.csv
    analysis/results/query_summary.csv

Usage:
    python analysis/run_real_queries.py
"""

import csv
import hashlib
from pathlib import Path
from rdflib import Graph

# Project paths
ROOT = Path(__file__).resolve().parent.parent

ONTOLOGY = ROOT / "ontology" / "imagery.ttl"
DATA = ROOT / "data" / "imagery-data.ttl"
QUERIES = ROOT / "queries"
OUT = ROOT / "analysis" / "results"

def file_md5(path):
    """Fingerprint of the data file, to record which version was queried."""
    return hashlib.md5(path.read_bytes()).hexdigest()

def load_graph():
    """Load the ontology and real RDF data."""
    graph = Graph()

    graph.parse(ONTOLOGY, format="turtle")
    graph.parse(DATA, format="turtle")

    return graph


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    # Load the full knowledge graph
    graph = load_graph()

    print("Knowledge graph loaded successfully.")
    print(f"Total RDF triples: {len(graph)}")

    query_files = sorted(QUERIES.glob("*.rq"))

    if not query_files:
        raise FileNotFoundError("No SPARQL queries found.")

    print(f"Total SPARQL queries: {len(query_files)}")
    print("-" * 75)
    
    # Record fingerprints of the inputs used for this analysis
    input_files = [ONTOLOGY, DATA] + query_files

    with (OUT / "input_versions.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.writer(f)
        writer.writerow(["file", "md5"])

        for path in input_files:
            writer.writerow([
                path.relative_to(ROOT).as_posix(),
                file_md5(path)
            ])

    print("Input fingerprints saved to input_versions.csv")

    summary = []
    failures = 0

    # Execute every SPARQL query
    for rq in query_files:
        try:
            query = rq.read_text(encoding="utf-8")
            result = graph.query(query)

            headers = [str(v) for v in result.vars]

            rows = [
                [str(v) if v is not None else "" for v in row]
                for row in result
            ]

            # Save the query results
            output_file = OUT / f"{rq.stem}.csv"

            with output_file.open(
                "w", newline="", encoding="utf-8"
            ) as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)

            # Negative validation queries should return zero rows
            if rq.name.startswith("N"):
                status = "PASS" if len(rows) == 0 else "FAIL"
            else:
                status = "OK"

            print(
                f"{status:5s} {rq.name:45s} "
                f"rows={len(rows)}"
            )

            summary.append([
                rq.stem,
                len(rows),
                status,
                ""
            ])

            if status == "FAIL":
                failures += 1

        except Exception as error:
            print(f"ERROR {rq.name}: {error}")

            summary.append([
                rq.stem,
                "",
                "ERROR",
                str(error)
            ])

            failures += 1

    # Save the execution summary
    with (OUT / "query_summary.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.writer(f)

        writer.writerow([
            "query_id",
            "result_rows",
            "status",
            "error_message"
        ])

        writer.writerows(summary)

    print("-" * 75)
    print(f"Queries executed: {len(query_files)}")
    print(f"Failed queries or validation checks: {failures}")
    print(f"Results saved to: {OUT}")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

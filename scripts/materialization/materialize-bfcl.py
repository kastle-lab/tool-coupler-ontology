"""Materialize the BFCL CSV exports with the Tool Coupler ontology."""

import argparse
import csv
import shutil
import subprocess
import sys
from collections.abc import Iterable, Iterator
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote

from rdflib import Graph, Namespace, RDF, RDFS, URIRef
from rdflib.term import Identifier

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPT_DIR.parents[1]
BASE = "https://kastle-lab.github.io/tool-coupler/"
FOUNDRY_ONTOLOGY = f"{BASE}lod/ontology/"
FOUNDRY_RESOURCE = Namespace(f"{BASE}lod/resource/")
ONTOLOGY = Namespace(f"{BASE}lod/ontology#")
RESOURCE = Namespace(f"{BASE}lod/resource#")
ONTOLOGY_FILE = REPO_DIR / "deliverables/ontology/tool-coupler.ttl"
TOOL_KEY = ("server_name", "tool_name", "definition_id")
# Foundry appends a period even when an optional reference column is empty.
EMPTY_REFERENCES = {
    FOUNDRY_RESOURCE[f"{name}."]
    for name in (
        "dataType",
        "requirementStatus",
        "goal",
        "goalClass",
        "goalDefinition",
    )
}
SOURCE_MAPPINGS = (
    ("server-tools-input.csv", "tool-input-parameter-mapping"),
    ("server-tools-output.csv", "tool-output-parameter-mapping"),
    ("parameters-to-elements-input.csv", "input-parameter-elements-mapping"),
    ("parameters-to-elements-output.csv", "output-parameter-elements-mapping"),
    ("elements-hierarchy.csv", "element-hierarchy-mapping"),
)


def read_rows(path: Path) -> Iterator[dict[str, str]]:
    """
    Reads a CSV in source order and handles an optional UTF-8 byte order mark.

    Args:
        path: Path to a CSV with a header row.

    Yields:
        Each data row keyed by column name.
    """
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def index_by_tool(path: Path) -> dict[tuple[str, ...], dict[str, str]]:
    """
    Indexes tool declarations by server name, tool name, and definition ID.

    Args:
        path: Path to a CSV with all three tool identity columns.

    Returns:
        One row per tool key. Identical occurrences share an entry.

    Raises:
        ValueError: Rows with the same tool key contain different values.
    """
    by_tool = {}
    for row in read_rows(path):
        key = tuple(row[column] for column in TOOL_KEY)
        if by_tool.setdefault(key, row) != row:
            raise ValueError(f"Conflicting rows for {key} in {path}")
    return by_tool


def server_rows(tables: list[Path]) -> Iterator[dict[str, str]]:
    """
    Collects server metadata across the dataset exports.

    Uses the nonblank description when some rows for a server leave it empty.

    Args:
        tables: Paths to the datasets' servers.csv files.

    Yields:
        The name and description of each distinct server.

    Raises:
        ValueError: A server has conflicting nonblank descriptions.
    """
    server_descriptions = {}
    for table in tables:
        for server in read_rows(table):
            name = server["server_name"]
            description = server["server_description"].strip()
            recorded = server_descriptions.get(name, "")
            if recorded and description and recorded != description:
                raise ValueError(f"Conflicting descriptions for server {name}")
            server_descriptions[name] = recorded or description
    for name, description in server_descriptions.items():
        yield {"server_name": name, "server_description": description}


def tool_rows(tables: list[Path]) -> Iterator[dict[str, str]]:
    """
    Reads distinct tools and their descriptions from the standalone exports.

    Args:
        tables: Paths to servers.csv files that locate the dataset exports.

    Yields:
        One standalone CSV row per tool declaration in each dataset.

    Raises:
        ValueError: A standalone export and its tools.csv list different
            declarations, or either contains conflicting duplicate rows.
    """
    for table in tables:
        dataset = table.parent
        tools = index_by_tool(dataset / "tools.csv")
        occurrences = index_by_tool(dataset.with_suffix(".csv"))
        if tools.keys() != occurrences.keys():
            raise ValueError(
                f"Tool definitions differ across CSVs in {dataset}"
            )
        yield from occurrences.values()


def server_tool_rows(
    tables: list[Path], ontology: Graph
) -> Iterator[dict[str, str]]:
    """
    Prepares server-tool mappings with ontology goal classes and definitions.

    Args:
        tables: Paths to the datasets' servers.csv files.
        ontology: Graph containing the goal classes and named definitions.

    Yields:
        Each tool row with its goal class and definition names, or empty goal
        fields when the source label is blank.

    Raises:
        ValueError: Tool identities disagree across tables, duplicate rows
            conflict, or a nonblank label has no matching ontology terms.
    """
    goal_classes = set(
        ontology.transitive_subjects(RDFS.subClassOf, ONTOLOGY.Goal)
    )
    for table in tables:
        servers = index_by_tool(table)
        tools = index_by_tool(table.with_name("tools.csv"))
        if servers.keys() != tools.keys():
            raise ValueError(
                f"Tool definitions differ across CSVs in {table.parent}"
            )
        for key, row in tools.items():
            label = row["goal_taxonomy"].strip()
            goal, definition = "", ""
            if label:
                goal = "Update" if label == "UPDATES" else label.title()
                definition = f"{goal}Definition"
                definition_type = (
                    ONTOLOGY[definition],
                    RDF.type,
                    ONTOLOGY.Definition,
                )
                if (
                    ONTOLOGY[goal] not in goal_classes
                    or definition_type not in ontology
                ):
                    raise ValueError(f"Unknown goal {label!r} for {key}")
            yield {**row, "goal_class": goal, "goal_definition": definition}


def vocabulary_aliases(ontology: Graph) -> dict[URIRef, URIRef]:
    """
    Builds the lookup for references to terms declared in the ontology.

    Args:
        ontology: Graph containing datatypes, requirement statuses, goal
            classes, and goal definitions.

    Returns:
        A mapping from the resource IRIs Foundry generates for those terms
        to their declared ontology IRIs.
    """
    groups = (
        ("dataType", ontology.subjects(RDF.type, ONTOLOGY.DataType)),
        (
            "requirementStatus",
            ontology.subjects(RDF.type, ONTOLOGY.RequirementStatus),
        ),
        (
            "goalClass",
            ontology.transitive_subjects(RDFS.subClassOf, ONTOLOGY.Goal),
        ),
        ("goalDefinition", ontology.subjects(RDF.type, ONTOLOGY.Definition)),
    )
    aliases = {}
    for name, terms in groups:
        for term in terms:
            if isinstance(term, URIRef) and term.startswith(ONTOLOGY):
                label = quote(term.removeprefix(ONTOLOGY), safe="")
                aliases[FOUNDRY_RESOURCE[f"{name}.{label}"]] = term
    return aliases


def run_mapping(
    mapping: str,
    rows: Iterable[dict[str, str]],
    work_dir: Path,
    aliases: dict[URIRef, URIRef],
) -> Path:
    """
    Runs Foundry for one mapping and merges its row fragments into Turtle.

    Filters references created from empty fields and resolves IRIs before
    writing the merged graph.

    Args:
        mapping: Base name of the YAML mapping in the mappings directory.
        rows: CSV rows to pass to Foundry.
        work_dir: Directory for the staged CSV, log, fragments, and output.
        aliases: Lookup from generated vocabulary references to ontology IRIs.

    Returns:
        Path to the merged Turtle file.

    Raises:
        subprocess.CalledProcessError: Foundry exits with a nonzero status.
    """
    csv_path = work_dir / f"{mapping}.csv"
    rows = iter(rows)
    first = next(rows, None)
    fragment_dir = work_dir / mapping
    log_path = work_dir / f"{mapping}.log"
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        if first is not None:
            writer = csv.DictWriter(stream, fieldnames=list(first))
            writer.writeheader()
            writer.writerow(first)
            writer.writerows(rows)
    subprocess.run(
        [
            sys.executable,
            str(SCRIPT_DIR / "kastle-foundry.py"),
            "-m",
            str(SCRIPT_DIR / "mappings" / f"{mapping}.yml"),
            "-d",
            str(csv_path),
            "-o",
            str(fragment_dir),
            "--namespace",
            BASE,
            "--prefix",
            "tool-coupler",
            "--log-file",
            str(log_path),
        ],
        check=True,
    )
    graph = Graph()
    for fragment in fragment_dir.glob("*.ttl"):
        graph.parse(fragment)
    result = Graph()
    result.bind("tc-ont", ONTOLOGY)
    result.bind("tc-r", RESOURCE)
    for triple in graph:
        if EMPTY_REFERENCES.isdisjoint(triple):
            result.add(tuple(canonical_term(term, aliases) for term in triple))
    output_file = csv_path.with_suffix(".ttl")
    result.serialize(output_file, format="turtle")
    return output_file


def canonical_term(
    term: Identifier, aliases: dict[URIRef, URIRef]
) -> Identifier:
    """
    Resolves Foundry's ontology references and generated resource IRIs.

    Args:
        term: RDF subject, predicate, or object from a Foundry fragment.
        aliases: Lookup from generated vocabulary references to ontology IRIs.

    Returns:
        The ontology IRI or the resource IRI in the output namespace when
        one applies. Otherwise, returns the input term.
    """
    if isinstance(term, URIRef):
        if term.startswith(FOUNDRY_ONTOLOGY):
            return ONTOLOGY[term.removeprefix(FOUNDRY_ONTOLOGY)]
        if term.startswith(FOUNDRY_RESOURCE):
            if term in aliases:
                return aliases[term]
            return RESOURCE[term.removeprefix(FOUNDRY_RESOURCE)]
    return term


def main() -> None:
    """
    Materializes the BFCL datasets selected by the command-line arguments.

    Stages mapping outputs in a temporary directory before copying them into
    the requested output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir", type=Path, default=REPO_DIR / "scripts/data"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPO_DIR / "deliverables/materialization/bfcl",
    )
    args = parser.parse_args()
    tables = sorted(args.data_dir.rglob("servers.csv"))
    if not tables:
        parser.error(f"No servers.csv files found in {args.data_dir}")

    ontology = Graph().parse(ONTOLOGY_FILE)
    aliases = vocabulary_aliases(ontology)
    with TemporaryDirectory(prefix="tool-coupler-bfcl-") as temporary:
        work_dir = Path(temporary)
        files = [
            run_mapping(
                "server-metadata-mapping",
                server_rows(tables),
                work_dir,
                aliases,
            ),
            run_mapping(
                "tool-metadata-mapping", tool_rows(tables), work_dir, aliases
            ),
            run_mapping(
                "server-tools-mapping",
                server_tool_rows(tables, ontology),
                work_dir,
                aliases,
            ),
        ]
        for filename, mapping in SOURCE_MAPPINGS:
            rows = (
                row
                for table in tables
                for row in read_rows(table.with_name(filename))
            )
            files.append(run_mapping(mapping, rows, work_dir, aliases))

        args.output_dir.mkdir(parents=True, exist_ok=True)
        for path in files:
            shutil.copyfile(path, args.output_dir / path.name)
    print(f"Wrote {len(files)} RDF files for {len(tables)} datasets")
    print(f"Output directory {args.output_dir}")


if __name__ == "__main__":
    main()

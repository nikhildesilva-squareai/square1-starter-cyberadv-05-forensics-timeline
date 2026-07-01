#!/usr/bin/env python3
"""reconstruct.py — Digital Forensics Timeline Reconstructor entry point.

Usage:
    python reconstruct.py --evidence ../dataset/
    python reconstruct.py --evidence ../dataset/ --output report.md
"""

import argparse
import sys

from forensics import load_artifacts, normalize_timestamps, build_timeline, generate_report


def main():
    parser = argparse.ArgumentParser(
        description="Reconstruct a forensic timeline from multi-source evidence."
    )
    parser.add_argument(
        "--evidence",
        required=True,
        help="Path to the directory containing evidence CSV files.",
    )
    parser.add_argument(
        "--output",
        default="forensic_report.md",
        help="Path for the output forensic report (default: forensic_report.md).",
    )
    args = parser.parse_args()

    print("[1/4] Loading evidence artifacts...")
    artifacts = load_artifacts(args.evidence)
    print(f"      Loaded {len(artifacts)} sources: {', '.join(artifacts.keys())}")

    print("[2/4] Normalising timestamps...")
    normalized = normalize_timestamps(artifacts)

    print("[3/4] Building correlated timeline...")
    timeline = build_timeline(normalized)
    print(f"      Timeline contains {len(timeline)} events")

    print("[4/4] Generating forensic report...")
    report = generate_report(timeline, args.output)
    print(f"      Report written to {args.output}")
    print()
    print(report)


if __name__ == "__main__":
    main()

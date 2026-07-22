from __future__ import annotations

import argparse
import json

from cfafra.analysis import FinancialAnalyzer
from cfafra.datasets import sample_company
from cfafra.quality import assess_reporting_quality
from cfafra.standards import COMPARISONS


def _print_demo() -> None:
    current, prior = sample_company()
    report = FinancialAnalyzer(current=current, prior=prior).full_report()
    print(json.dumps(report, indent=2, ensure_ascii=False, default=str))


def _print_standards() -> None:
    for key, item in COMPARISONS.items():
        print()
        print(f"[{key}] {item.topic}")
        print(f"  IFRS    : {item.ifrs}")
        print(f"  US GAAP : {item.us_gaap}")
        print(f"  Analyste: {item.analyst_impact}")


def _print_quality() -> None:
    current, prior = sample_company()
    result = assess_reporting_quality(
        current,
        prior,
        capitalized_costs_current=52,
        capitalized_costs_prior=25,
        nonrecurring_charges_current=24,
        nonrecurring_charges_prior=15,
    )
    print(f"Score de risque: {result.risk_score:.0f}/100 ({result.rating})")
    for flag in result.flags:
        print(f"- [{flag.severity.name}] {flag.title}: {flag.observation}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cfafra", description="CFA Financial Reporting & Analysis Toolkit")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="Exécuter l'analyse complète du cas Alpha Industrie")
    sub.add_parser("standards", help="Afficher la comparaison IFRS / US GAAP")
    sub.add_parser("quality", help="Afficher l'évaluation de qualité du reporting")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    if args.command == "demo":
        _print_demo()
    elif args.command == "standards":
        _print_standards()
    elif args.command == "quality":
        _print_quality()


if __name__ == "__main__":
    main()

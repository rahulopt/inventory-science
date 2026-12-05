"""Run the deterministic prepack experiment from a JSON instance."""
import argparse
import json
from pathlib import Path

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--time-limit", type=float)
    parser.add_argument("--mip-gap", type=float, default=0.0)
    parser.add_argument("--threads", type=int)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args(argv)

    from data.validation import load_instance
    from models.deterministic import build_model
    from models.solver import SolverConfig, solve_model
    from models.solution import extract_solution
    from models.solution_validator import validate_solution

    data = load_instance(args.input)
    config = SolverConfig(
        output_flag=int(args.verbose), mip_gap=args.mip_gap,
        time_limit=args.time_limit, threads=args.threads, seed=args.seed,
    )
    model, variables, components = build_model(data)
    try:
        solve_model(model, config)
        report = extract_solution(model, variables, components)
        report["validation"] = validate_solution(data, report)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(f"Status: {report['status']}; objective: {report.get('objective')}")
        print(f"Independent validation: {report['validation']['valid']}")
        if not report["solution_count"]:
            return 2
        return 0 if report["validation"]["valid"] else 3
    finally:
        model.dispose()

if __name__ == "__main__":
    raise SystemExit(main())

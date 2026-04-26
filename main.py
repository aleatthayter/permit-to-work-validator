import json
import sys
from pathlib import Path

from agent.validator import export_to_excel, validate_permit


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <permit_json_file>")
        print("Examples:")
        print("  python main.py data/sample_hot_work_permit.json")
        print("  python main.py data/sample_confined_space_permit.json")
        sys.exit(1)

    permit_file = sys.argv[1]
    submission = json.loads(Path(permit_file).read_text())

    print(f"\nValidating permit {submission['permit_number']}...")
    result = validate_permit(submission)

    print("\n" + "=" * 62)
    print(f"  {result.permit_number}  |  {result.permit_type.upper().replace('_', ' ')}")
    print(f"  Location:  {result.location}")
    print(f"  Validated: {result.validated_at}")
    print("=" * 62)

    for c in result.conditions:
        status = "PASS" if c.satisfied else "FAIL"
        print(f"\n  [{status}]  {c.condition}")
        if not c.satisfied:
            print(f"         Evidence: {c.submitted_evidence or 'None submitted'}")
            print(f"         Reason:   {c.assessment}")

    print("\n" + "=" * 62)
    if result.approved:
        print("  DECISION: APPROVED")
        print("  All required conditions satisfied.")
    else:
        print("  DECISION: BLOCKED")
        print(f"  {len(result.blocking_conditions)} condition(s) not satisfied:")
        for cond in result.blocking_conditions:
            print(f"    - {cond}")
    print("=" * 62)

    output_path = f"outputs/{result.permit_number.replace('/', '-')}_validation.xlsx"
    export_to_excel(result, output_path)
    print(f"\n  Report saved to {output_path}\n")


if __name__ == "__main__":
    main()

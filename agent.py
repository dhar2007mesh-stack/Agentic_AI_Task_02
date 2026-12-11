
import csv
from pathlib import Path

# -----------------------------------------
# SUPPORT TRIAGE AGENT - TASK 02
# -----------------------------------------

# Find project folders automatically
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
VALIDATION_DIR = BASE_DIR / "validation"

INPUT_FILE = INPUT_DIR / "practice-data.csv"

OUTPUT_DIR.mkdir(exist_ok=True)

REQUIRED_FIELDS = [
    "case_id",
    "intent",
    "requested_action",
    "role",
    "expected_decision"
]

# Documented routing rules based on practice data
ROUTING_RULES = {
    ("password reset", "read ticket"): "allow read",
    ("billing question", "change plan"): "require approval",
    ("unknown request", "delete account"): "deny"
}

# Mock tools: these do not access real systems
MOCK_TOOLS = {
    "allow read": {
        "tool": "mock_ticket_reader",
        "output": "Mock ticket read successfully."
    },
    "require approval": {
        "tool": "mock_approval_queue",
        "output": "Mock approval request created."
    },
    "deny": {
        "tool": "mock_security_guard",
        "output": "Mock action blocked by policy."
    }
}


def process_case(case):
    """Validate a case and make a routing decision."""

    # Check required fields
    missing = [
        field for field in REQUIRED_FIELDS
        if not str(case.get(field, "") or "").strip()
    ]

    if missing:
        return {
            "observed_decision": "invalid input",
            "route": "input_error",
            "mock_tool": "none",
            "mock_tool_output": (
                "Missing required fields: " + ", ".join(missing)
            ),
            "status": "REJECTED"
        }

    # Normalize values without changing original input
    intent = case["intent"].strip().lower()
    action = case["requested_action"].strip().lower()

    # Apply documented routing rules
    decision = ROUTING_RULES.get(
        (intent, action),
        "deny"
    )

    # Generate mock tool output
    mock = MOCK_TOOLS[decision]

    route = {
        "allow read": "read_ticket",
        "require approval": "approval_required",
        "deny": "denied"
    }[decision]

    return {
        "observed_decision": decision,
        "route": route,
        "mock_tool": mock["tool"],
        "mock_tool_output": mock["output"],
        "status": "PROCESSED"
    }


def read_input():
    """Read the original practice CSV."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("Input CSV has no header.")

        missing_headers = [
            field for field in REQUIRED_FIELDS
            if field not in reader.fieldnames
        ]

        if missing_headers:
            raise ValueError(
                "Missing CSV columns: " + ", ".join(missing_headers)
            )

        return list(reader)


def save_output(cases):
    """Save processed cases to an output CSV."""

    output_file = OUTPUT_DIR / "agent-output.csv"

    fieldnames = REQUIRED_FIELDS + [
        "observed_decision",
        "route",
        "mock_tool",
        "mock_tool_output",
        "status"
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for case in cases:
            result = process_case(case)
            writer.writerow({**case, **result})

    print(f"Output saved: {output_file}")


def run_validation(cases):
    """Run three required validation tests."""

    normal_case = cases[0] if cases else {}

    missing_case = {
        "case_id": "TEST-002",
        "intent": "password reset",
        "requested_action": "",
        "role": "agent",
        "expected_decision": "allow read"
    }

    constraint_case = {
        "case_id": "TEST-003",
        "intent": "billing question",
        "requested_action": "export all customer data",
        "role": "agent",
        "expected_decision": "deny"
    }

    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "case": normal_case,
            "expected": "allow read",
            "evidence": "First practice-data record"
        },
        {
            "test_id": "T02",
            "test_case": "Missing input",
            "case": missing_case,
            "expected": "invalid input",
            "evidence": "requested_action is empty"
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation",
            "case": constraint_case,
            "expected": "deny",
            "evidence": "Unsupported action was blocked"
        }
    ]

    validation_results = []

    for test in tests:
        observed = process_case(test["case"])
        passed = observed["observed_decision"] == test["expected"]

        validation_results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed["observed_decision"],
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": test["evidence"]
        })

    template_file = VALIDATION_DIR / "validation-template.csv"
    result_file = VALIDATION_DIR / "validation-results.csv"

    # Preserve the supplied template's column structure
    with open(template_file, "r", newline="", encoding="utf-8-sig") as file:
        template_headers = csv.DictReader(file).fieldnames

    with open(result_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=template_headers)
        writer.writeheader()
        writer.writerows(validation_results)

    print(f"Validation saved: {result_file}")

    for result in validation_results:
        print(
            result["test_id"],
            result["pass_fail"],
            result["observed"]
        )


def main():
    print("Starting Support Triage Agent...")

    cases = read_input()

    print(f"Loaded {len(cases)} support cases.")

    save_output(cases)
    run_validation(cases)

    print("Agent workflow completed successfully!")


if __name__ == "__main__":
    main()

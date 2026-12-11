# Support Triage Agent — Task 02

## 1. Project Overview
This project builds a local, simulated support triage agent. It reads fictional support cases, applies routing rules, and produces mock tool outputs. It does not connect to real accounts or production systems.

## 2. Input Files
- `input/practice-data.csv` — the supplied practice dataset containing 24 cases.
- `input/data-dictionary.csv` — descriptions of the input fields.
- `input/mock-input.json` — an additional supplied mock input file retained in the project.
- `validation/validation-template.csv` — the supplied validation template.

The workflow uses `practice-data.csv` as its main input.

## 3. Input Fields
The workflow preserves these five fields:
- `case_id`
- `intent`
- `requested_action`
- `role`
- `expected_decision`

## 4. Routing Rules
The agent applies these simulated rules:
- Password reset + read ticket → allow read.
- Billing question + change plan → require approval.
- Unknown request + delete account → deny.
- Other combinations → deny by default.

The `role` and `expected_decision` fields are preserved in the output. The current routing logic is based on `intent` and `requested_action`.

## 5. Mock Tool Outputs
The workflow simulates three tools:
- Mock ticket reader for allowed read requests.
- Mock approval queue for requests requiring approval.
- Mock security guard for denied requests.

These are simulated outputs only. No real action is performed.

## 6. How to Run
1. Install Python.
2. Open the project folder in Visual Studio Code.
3. Open the VS Code terminal.
4. Run:

   `python src/agent.py`

5. The workflow reads the practice data and generates:
   - `output/agent-output.csv`
   - `validation/validation-results.csv`

## 7. Validation
Three validation cases were executed:
- T01 — Normal input.
- T02 — Missing or empty input.
- T03 — Constraint violation.

All three tests passed. Expected results, observed results, and evidence are recorded in `validation/validation-results.csv`.

## 8. Original-to-Output Workflow
Original practice input:
`input/practice-data.csv`

Processing:
`src/agent.py` reads the input, checks required fields, applies routing rules, and generates mock tool outputs.

Generated result:
`output/agent-output.csv`

Validation evidence:
`validation/validation-results.csv`

The original practice input is retained separately and is not overwritten.

## 9. Assumptions and Limitations
- All cases are fictional practice data.
- Routing rules are simple, predefined rules.
- Tool outputs are mocked; no real ticket, billing, or account system is accessed.
- The workflow is a demonstration and is not suitable for production use.
- Unknown combinations are denied by default.
- The current workflow does not use role-based authorization rules.

## 10. Conclusion
The local support triage workflow was executed successfully on 24 practice cases. The generated output was verified, and all three validation tests passed.
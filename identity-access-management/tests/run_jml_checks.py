#!/usr/bin/env python3
"""
Run repeatable JML control checks against the fictional Nexa case-study CSVs.

Uses only the Python standard library. All input data is synthetic.
Run from any directory:
    python identity-access-management/tests/run_jml_checks.py
"""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

IAM_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = IAM_DIR / "synthetic-data"
DEFAULT_OUTPUT = IAM_DIR / "jml-automated-findings.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Required input file not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def parse_datetime(value: str, *, field_name: str) -> datetime:
    if not value:
        raise ValueError(f"Missing datetime in field: {field_name}")
    try:
        return datetime.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"Invalid ISO datetime in {field_name}: {value}") from exc


def write_findings(path: Path, findings: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = [
        "finding_id", "check_type", "event_id", "worker_id", "system",
        "request_id", "result", "description", "expected", "observed",
        "evidence_reference",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(findings)


def run_checks(data_dir: Path) -> list[dict[str, str]]:
    workforce = read_csv(data_dir / "workforce-events.csv")
    requests = read_csv(data_dir / "access-requests.csv")
    approvals = read_csv(data_dir / "approval-records.csv")
    logs = read_csv(data_dir / "implementation-logs.csv")
    snapshot = read_csv(data_dir / "system-account-snapshot.csv")
    role_matrix = read_csv(IAM_DIR / "role-entitlement-matrix.csv")

    events_by_id = {row["event_id"]: row for row in workforce}
    events_by_id = {row["event_id"]: row for row in workforce}
    event_workers = {row["worker_id"] for row in workforce}
    leaver_workers = {
        row["worker_id"] for row in workforce
        if row["event_type"].upper() == "LEAVER"
    }

    approvals_by_request: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in approvals:
        approvals_by_request[row["request_id"]].append(row)

    logs_by_request: dict[str, list[dict[str, str]]] = defaultdict(list)
    logs_by_event: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in logs:
        logs_by_request[row["request_id"]].append(row)
        logs_by_event[row["event_id"]].append(row)

    findings: list[dict[str, str]] = []

    def add(
        check_type: str,
        event_id: str,
        worker_id: str,
        system: str,
        request_id: str,
        result: str,
        description: str,
        expected: str,
        observed: str,
        evidence_reference: str,
    ) -> None:
        findings.append({
            "finding_id": f"AUTO-{len(findings) + 1:03d}",
            "check_type": check_type,
            "event_id": event_id,
            "worker_id": worker_id,
            "system": system,
            "request_id": request_id,
            "result": result,
            "description": description,
            "expected": expected,
            "observed": observed,
            "evidence_reference": evidence_reference,
        })

    # Check provisioning approvals, implementation evidence, verification,
    # and whether access was enabled before the requested effective time.
    for request in requests:
        request_id = request["request_id"]
        event_id = request["event_id"]
        worker_id = request["worker_id"].strip()
        system = request["system"]
        action = request["action"].upper()
        request_logs = logs_by_request.get(request_id, [])

        if not request_logs:
            add(
                "MISSING_IMPLEMENTATION_LOG", event_id, worker_id, system,
                request_id, "EXCEPTION",
                "No implementation log is linked to this access request.",
                "A traceable implementation or revocation record.",
                "No implementation log found.",
                request_id,
            )

        for log in request_logs:
            if log["verification_status"].upper() != "VERIFIED":
                add(
                    "IMPLEMENTATION_NOT_VERIFIED", event_id, worker_id, system,
                    request_id, "EXCEPTION",
                    "The implementation log does not show completed verification.",
                    "Implementation independently verified and evidenced.",
                    log["verification_status"] or "Blank verification status",
                    log["audit_reference"],
                )

        event_record = events_by_id.get(event_id)
        event_type = event_record["event_type"].upper() if event_record else "UNKNOWN"

        # Joiners and movers require both manager and system-owner approval.
        # Leaver revocations are triggered by the authorised HR event instead.
        approval_required = action in ("PROVISION", "CHANGE") or (
            action == "REVOKE" and event_type == "MOVER"
        )
        if approval_required:
            request_approvals = approvals_by_request.get(request_id, [])
            decisions = {
                row["approver_role"].upper()
                for row in request_approvals
                if row["decision"].upper() == "APPROVED"
            }
            for required_role in ("LINE_MANAGER", "SYSTEM_OWNER"):
                if required_role not in decisions:
                    add(
                        "MISSING_REQUIRED_APPROVAL", event_id, worker_id, system,
                        request_id, "EXCEPTION",
                        f"Required {required_role.replace('_', ' ').lower()} approval is not evidenced.",
                        f"{required_role} approval before the access change.",
                        f"Recorded approvals: {', '.join(sorted(decisions)) or 'None'}",
                        request_id,
                    )

            for log in request_logs:
                implemented = parse_datetime(
                    log["implemented_datetime"],
                    field_name="implemented_datetime",
                )
                approved_times = [
                    parse_datetime(row["approval_datetime"], field_name="approval_datetime")
                    for row in request_approvals
                    if row["decision"].upper() == "APPROVED"
                    and row["approver_role"].upper() in ("LINE_MANAGER", "SYSTEM_OWNER")
                ]
                if len(approved_times) < 2 or any(ts > implemented for ts in approved_times):
                    add(
                        "APPROVAL_NOT_COMPLETE_BEFORE_IMPLEMENTATION",
                        event_id, worker_id, system, request_id, "EXCEPTION",
                        "The required approvals were not all evidenced before implementation.",
                        "Both required approvals dated at or before implementation.",
                        f"Approved roles: {', '.join(sorted(decisions)) or 'None'}",
                        log["audit_reference"],
                    )

        if request_logs:
            effective = parse_datetime(
                request["requested_effective_datetime"],
                field_name="requested_effective_datetime",
            )
            for log in request_logs:
                implemented = parse_datetime(
                    log["implemented_datetime"],
                    field_name="implemented_datetime",
                )
                if action in ("PROVISION", "CHANGE") and implemented < effective:
                    add(
                        "PROVISIONED_BEFORE_EFFECTIVE_DATE",
                        event_id, worker_id, system, request_id, "EXCEPTION",
                        "Access was implemented before the requested effective date/time.",
                        effective.isoformat(),
                        implemented.isoformat(),
                        log["audit_reference"],
                    )

                requested_entitlement = request["requested_entitlement"].strip()
                resulting_entitlement = log["resulting_entitlement"].strip()
                if action in ("PROVISION", "CHANGE") and resulting_entitlement != requested_entitlement:
                    add(
                        "IMPLEMENTED_ENTITLEMENT_MISMATCH", event_id, worker_id, system,
                        request_id, "EXCEPTION",
                        "The resulting entitlement does not match the approved request.",
                        requested_entitlement or "No entitlement requested",
                        resulting_entitlement or "No resulting entitlement recorded",
                        log["audit_reference"],
                    )
                if action in ("REVOKE", "DISABLE") and resulting_entitlement:
                    add(
                        "REVOCATION_NOT_COMPLETE", event_id, worker_id, system,
                        request_id, "EXCEPTION",
                        "The implementation record shows an entitlement remains after a revocation or disablement action.",
                        "No resulting entitlement.",
                        resulting_entitlement,
                        log["audit_reference"],
                    )

    # Check timing of standard and urgent leaver actions against the
    # explicitly documented case-study assumptions.
    for event in workforce:
        if event["event_type"].upper() != "LEAVER":
            continue

        event_id = event["event_id"]
        worker_id = event["worker_id"]
        event_logs = logs_by_event.get(event_id, [])
        priority = event["priority"].upper()

        if priority == "URGENT":
            notified = parse_datetime(
                event["notification_datetime"],
                field_name="notification_datetime",
            )
            effective = parse_datetime(
                event["effective_datetime"],
                field_name="effective_datetime",
            )
            if notified > effective:
                delay_minutes = (notified - effective).total_seconds() / 60
                add(
                    "URGENT_NOTIFICATION_AFTER_EFFECTIVE_TIME",
                    event_id, worker_id, "HR_NOTIFICATION", "",
                    "REVIEW",
                    "The urgent leaver notification was received after the effective termination time. No notification SLA is defined in this case study, so this is a process review item rather than an automatic failure.",
                    "Notification should follow the approved urgent-leaver communication rule.",
                    f"{delay_minutes:.0f} minutes after effective termination.",
                    event["source_reference"],
                )
            target_minutes = 60
            for log in event_logs:
                completed = parse_datetime(
                    log["implemented_datetime"],
                    field_name="implemented_datetime",
                )
                elapsed_minutes = (completed - notified).total_seconds() / 60
                if elapsed_minutes > target_minutes:
                    add(
                        "URGENT_REVOCATION_OVER_TARGET",
                        event_id, worker_id, log["system"], log["request_id"],
                        "EXCEPTION",
                        "Urgent leaver revocation exceeded the proposed one-hour target.",
                        f"At or before {target_minutes} minutes after notification.",
                        f"{elapsed_minutes:.0f} minutes after notification.",
                        log["audit_reference"],
                    )
        else:
            effective = parse_datetime(
                event["effective_datetime"],
                field_name="effective_datetime",
            )
            for log in event_logs:
                completed = parse_datetime(
                    log["implemented_datetime"],
                    field_name="implemented_datetime",
                )
                if completed > effective:
                    minutes = (completed - effective).total_seconds() / 60
                    add(
                        "STANDARD_LEAVER_ACTION_LATE",
                        event_id, worker_id, log["system"], log["request_id"],
                        "EXCEPTION",
                        "Standard leaver action was completed after the effective termination time.",
                        "At or before the effective termination time.",
                        f"{minutes:.0f} minutes after effective termination.",
                        log["audit_reference"],
                    )
                elif completed < effective:
                    minutes = (effective - completed).total_seconds() / 60
                    add(
                        "EARLY_LEAVER_DISABLEMENT_REVIEW",
                        event_id, worker_id, log["system"], log["request_id"],
                        "REVIEW",
                        "Access was disabled before the effective termination time; the case-study policy needs clarification.",
                        "Timing should follow an approved early-disablement rule or documented exception.",
                        f"{minutes:.0f} minutes before effective termination.",
                        log["audit_reference"],
                    )

    # Compare the latest account snapshot with the workforce population.
    for account in snapshot:
        if account["account_status"].upper() != "ACTIVE":
            continue
        worker_id = account["worker_id"]
        if worker_id in leaver_workers:
            add(
                "ACTIVE_ACCOUNT_AFTER_LEAVER_EVENT",
                "LEAVER-RECON", worker_id, account["system"], "",
                "EXCEPTION",
                "An account remains active for a worker with a leaver event in the supplied workforce population.",
                "No active in-scope account after the leaver event.",
                f'{account["entitlement"]} remains {account["account_status"]}.',
                account["source_reference"],
            )
        elif worker_id not in event_workers:
            add(
                "UNMATCHED_ACTIVE_ACCOUNT",
                "UNMATCHED", worker_id, account["system"], "",
                "REVIEW",
                "Active account does not match a worker in the supplied workforce event population.",
                "Account owner and identity type reconciled to an authoritative population.",
                f'{account["entitlement"]} active; identity type unknown.',
                account["source_reference"],
            )

    # Compare active workforce accounts with the proposed role baseline.
    # This is a portfolio baseline, not an approved real-world entitlement standard.
    latest_event: dict[str, dict[str, str]] = {}
    for event in workforce:
        worker_id = event["worker_id"]
        if worker_id not in latest_event or parse_datetime(
            event["effective_datetime"], field_name="effective_datetime"
        ) > parse_datetime(
            latest_event[worker_id]["effective_datetime"],
            field_name="effective_datetime",
        ):
            latest_event[worker_id] = event

    matrix = {
        (row["role"], row["system"]): row["baseline_entitlement"]
        for row in role_matrix
    }
    active_accounts = {
        (row["worker_id"], row["system"]): row
        for row in snapshot if row["account_status"].upper() == "ACTIVE"
    }

    for worker_id, event in latest_event.items():
        if event["event_type"].upper() == "LEAVER":
            continue
        role = event["new_role_or_role_at_event"]
        for (matrix_role, system), expected in matrix.items():
            if matrix_role != role:
                continue
            account = active_accounts.get((worker_id, system))
            if expected.upper() == "NONE":
                if account:
                    add(
                        "ACCESS_EXCEEDS_ROLE_BASELINE", event["event_id"],
                        worker_id, system, "", "REVIEW",
                        "An active entitlement exists where the proposed role baseline specifies no access.",
                        "No active entitlement unless an approved exception exists.",
                        account["entitlement"],
                        account["source_reference"],
                    )
            elif not account:
                add(
                    "EXPECTED_ACCOUNT_NOT_FOUND", event["event_id"],
                    worker_id, system, "", "REVIEW",
                    "No active account was found for an entitlement in the proposed role baseline.",
                    expected,
                    "No active account in snapshot.",
                    "EXPORT-" + system.replace(" ", "-").upper() + "-20261130",
                )
            elif account["entitlement"] != expected:
                add(
                    "ENTITLEMENT_DIFFERS_FROM_ROLE_BASELINE", event["event_id"],
                    worker_id, system, "", "REVIEW",
                    "Observed entitlement differs from the proposed role baseline.",
                    expected,
                    account["entitlement"],
                    account["source_reference"],
                )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run synthetic JML control checks for the Nexa case study."
    )
    parser.add_argument(
        "--data-dir", type=Path, default=DEFAULT_DATA_DIR,
        help="Directory containing the synthetic CSV inputs.",
    )
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT,
        help="Path for the generated findings CSV.",
    )
    args = parser.parse_args()

    findings = run_checks(args.data_dir)
    write_findings(args.output, findings)

    print(f"JML control checks completed. Findings/reviews: {len(findings)}")
    print(f"Output: {args.output}")
    for row in findings:
        print(
            f'{row["finding_id"]} | {row["result"]} | '
            f'{row["check_type"]} | {row["event_id"]} | '
            f'{row["system"]} | {row["description"]}'
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

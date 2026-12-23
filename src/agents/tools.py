import json
from typing import Optional

from src.db import LOGS, METRICS


def query_logs(
    service: Optional[str] = None,
    severity: Optional[str] = None,
    search_term: Optional[str] = None,
    limit: int = 20,
) -> str:
    '''Queries the in-memory logs. Filter by service, severity, and/or a substring in the log message.'''
    results = LOGS
    if service:
        results = [r for r in results if r["service"] == service]
    if severity:
        results = [r for r in results if r["severity"] == severity]
    if search_term:
        term = search_term.lower()
        results = [r for r in results if term in r["message"].lower()]

    results = sorted(results, key=lambda r: r["timestamp"], reverse=True)[:limit]
    return json.dumps(results)


def get_service_metrics(service: str) -> str:
    '''Retrieves the latest telemetry metrics (CPU, Memory, Latency) for a target service.'''
    results = [
        {"timestamp": m["timestamp"], "metric": m["metric"], "value": m["value"]}
        for m in METRICS
        if m["service"] == service
    ]
    results.sort(key=lambda m: m["timestamp"], reverse=True)
    return json.dumps(results)


def execute_remediation(action_type: str, target_resource: str, parameters_json: str = "{}") -> str:
    '''Executes mock remediation actions (restart_deployment, scale_replicas, increase_pool_size, flush_cache).
    parameters_json must be a JSON object string, e.g. '{"max_pool_size": 50}'.
    '''
    valid_actions = ["restart_deployment", "scale_replicas", "increase_pool_size", "flush_cache"]
    if action_type not in valid_actions:
        return json.dumps({"status": "FAILED", "reason": f"Unsupported action: {action_type}"})

    try:
        parameters = json.loads(parameters_json)
    except json.JSONDecodeError as exc:
        return json.dumps({"status": "FAILED", "reason": f"Invalid parameters_json: {exc}"})

    if not isinstance(parameters, dict):
        return json.dumps({"status": "FAILED", "reason": "parameters_json must decode to a JSON object"})

    return json.dumps({
        "status": "SUCCESS",
        "action": action_type,
        "target": target_resource,
        "applied_parameters": parameters,
        "message": f"Successfully executed {action_type} on {target_resource}.",
    })

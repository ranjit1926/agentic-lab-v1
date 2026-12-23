from datetime import datetime, timedelta, timezone

LOGS: list[dict] = []
METRICS: list[dict] = []


def init_db() -> None:
    base_time = datetime.now(timezone.utc) - timedelta(minutes=15)

    LOGS[:] = [
        {
            "timestamp": base_time.isoformat(),
            "service": "payment-service",
            "severity": "INFO",
            "message": "Handling checkout transaction tx-9821",
            "trace_id": "tr-101",
        },
        {
            "timestamp": (base_time + timedelta(minutes=2)).isoformat(),
            "service": "payment-service",
            "severity": "WARN",
            "message": "DB connection acquisition latency > 1200ms",
            "trace_id": "tr-102",
        },
        {
            "timestamp": (base_time + timedelta(minutes=4)).isoformat(),
            "service": "payment-service",
            "severity": "ERROR",
            "message": "TimeoutError: Connection pool exhausted (max_pool_size=20 reached)",
            "trace_id": "tr-103",
        },
        {
            "timestamp": (base_time + timedelta(minutes=5)).isoformat(),
            "service": "payment-service",
            "severity": "CRITICAL",
            "message": "java.sql.SQLException: Cannot get connection from pool\n\tat com.enterprise.payment.Repository.checkout(Repository.java:88)",
            "trace_id": "tr-104",
        },
        {
            "timestamp": (base_time + timedelta(minutes=6)).isoformat(),
            "service": "k8s-event-watcher",
            "severity": "ERROR",
            "message": "Pod payment-service-7f4b-2x CrashLoopBackOff: exit code 137 (OOMKilled)",
            "trace_id": "tr-sys",
        },
    ]

    METRICS[:] = [
        {
            "timestamp": base_time.isoformat(),
            "service": "payment-service",
            "metric": "memory_usage_percent",
            "value": 72.4,
        },
        {
            "timestamp": (base_time + timedelta(minutes=3)).isoformat(),
            "service": "payment-service",
            "metric": "memory_usage_percent",
            "value": 91.8,
        },
        {
            "timestamp": (base_time + timedelta(minutes=5)).isoformat(),
            "service": "payment-service",
            "metric": "memory_usage_percent",
            "value": 99.6,
        },
        {
            "timestamp": (base_time + timedelta(minutes=5)).isoformat(),
            "service": "payment-service",
            "metric": "p99_latency_ms",
            "value": 4500.0,
        },
    ]

    print("In-memory mock logs and metrics initialized.")


if __name__ == "__main__":
    init_db()

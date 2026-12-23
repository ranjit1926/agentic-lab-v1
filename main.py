from datetime import datetime, timezone

from src.agents.coordinator import TriageCoordinator
from src.config import GOOGLE_CLOUD_LOCATION, GOOGLE_CLOUD_PROJECT
from src.db import init_db


def main() -> None:
    if not GOOGLE_CLOUD_PROJECT:
        raise ValueError(
            "GOOGLE_CLOUD_PROJECT environment variable is not set. "
            "Export it before running (e.g. export GOOGLE_CLOUD_PROJECT=your-project-id)."
        )

    # 1. Seed in-memory mock logs & metrics
    init_db()

    # 2. Simulate an incoming incident alert aligned with seeded telemetry
    synthetic_alert = {
        "alert_id": "ALT-2026-9041",
        "alert_name": "HighLatencyAndPodCrashLoop",
        "service": "payment-service",
        "severity": "CRITICAL",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "description": "payment-service p99 latency exceeded 4000ms with repeated CrashLoopBackOff restarts.",
    }

    # 3. Trigger Coordinator Agent Pipeline (uses ADC via Vertex AI)
    coordinator = TriageCoordinator(
        project=GOOGLE_CLOUD_PROJECT,
        location=GOOGLE_CLOUD_LOCATION,
    )
    result = coordinator.process_incident(synthetic_alert)

    # 4. Print Postmortem to stdout
    print("\n" + "=" * 60 + "\n" + result["postmortem"])


if __name__ == "__main__":
    main()

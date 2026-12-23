# Synthetic Cloud Incident Remediation & Postmortem Agent

An enterprise multi-agent incident response system built with Google Gemini on Vertex AI (ADC).

## Architecture
- **Triage Coordinator** (Python orchestrator): Manages pipeline execution and delegates tasks across specialist agents.
- **Log Diagnostics**: Performs tool-calling queries over in-memory mock logs and metrics to pinpoint root exceptions.
- **Remediation Agent**: Executes mitigation runbooks (restarts, scaling, pool resizing).
- **Postmortem Agent**: Synthesizes findings into a blameless postmortem report.

## Quickstart
1. Authenticate with Application Default Credentials (ADC):
   ```bash
   gcloud auth application-default login
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Export environment variables and run:
   ```bash
   export GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
   export GOOGLE_CLOUD_LOCATION="global"
   export GEMINI_MODEL="gemini-2.5-flash"
   python main.py
   ```

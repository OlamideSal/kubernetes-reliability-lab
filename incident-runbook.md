# Incident runbook: 503 increase
1. Confirm user-visible failures, traffic volume and the affected time windows.
2. Inspect recent changes: `kubectl rollout history deployment/reliability-demo`.
3. Inspect pods, readiness and resource events: `kubectl get pods`, `kubectl describe pod <pod>`.
4. If the change caused the issue, roll back: `kubectl rollout undo deployment/reliability-demo`.
5. Verify recovery by sending requests and checking the error rate; record incident timeline, follow-up owners and deadlines.
6. Avoid blindly scaling if the cause is a dependency or application error.

## Design decisions
Liveness and readiness are separate endpoints. The intentionally simple demo does not connect to dependencies; real readiness must reflect whether the app can accept traffic. The HPA needs metrics-server, and CPU alone is not an availability signal. The PDB protects voluntary disruptions but cannot prevent node loss or application failures.

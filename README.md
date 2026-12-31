# Kubernetes reliability lab

A personal, synthetic portfolio lab showing service health, safe rollouts, HPA resource configuration, a disruption budget, non-root containers, Prometheus counters and an error-budget alert. No employer systems or data are used.

## Run locally
```bash
python -m unittest discover
python server.py
# In another terminal:
curl http://localhost:8080/
curl http://localhost:8080/metrics
```

## Run in a disposable local Kubernetes cluster
With Docker, kind and kubectl installed:
```bash
docker build -t reliability-demo:local .
kind create cluster --name reliability-lab
kind load docker-image reliability-demo:local --name reliability-lab
kubectl apply -f deployment.yaml
kubectl rollout status deployment/reliability-demo
kubectl port-forward service/reliability-demo 8080:8080
```
Send requests from a second terminal. To exercise an application failure, set `DEMO_FAIL=1` on the deployment, then roll back or remove the variable. This deliberate misconfiguration is only for the local lab.
```bash
kubectl set env deployment/reliability-demo DEMO_FAIL=1
kubectl rollout status deployment/reliability-demo
kubectl rollout undo deployment/reliability-demo
kind delete cluster --name reliability-lab
```
The HPA requires metrics-server. Install/configure Prometheus to scrape each pod's /metrics endpoint and load rules.yml; the repo includes the rule, not a monitoring installation. The 14.4x threshold assumes a 99.9% target. The demo uses process-local counters; Prometheus scrapes individual pods. See incident-runbook.md.

Validation: Python HTTP smoke test. Container build, Kubernetes deployment and Prometheus integration must be verified in a local cluster before claiming runtime results.

## Source layout
This repository uses a compact root-level layout. The included full-layout.zip contains the original directory-based variant and example GitHub Actions workflow. The workflow in the archive is not active in this repository. These are AI-assisted personal portfolio demonstrations, not employer code or claims of production results.

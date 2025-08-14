# Kubernetes Microservices CI/CD (GitOps) — by **Akwad**

[![Build](https://github.com/Akwad/k8s-microservices-ci-cd/actions/workflows/build-deploy.yml/badge.svg)](https://github.com/Akwad/k8s-microservices-ci-cd/actions)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Ready-blue)](#)
[![Live Demo](https://img.shields.io/badge/demo-online-brightgreen)](https://demo.akwad.dev/microservices)

**What you’ll see in the live demo**
- `/` → service metadata JSON
- `/orders` → realistic mock orders with latency headers
- Prometheus metrics scraped; Grafana dashboard included

Production features:
- GitOps (Argo CD AppSet)
- Canary (Argo Rollouts-ready pattern)
- Trivy image scans
- OPA Gatekeeper sample policy
- External Secrets Operator integration

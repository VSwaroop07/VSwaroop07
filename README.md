<p align="center">
  <img src="./assets/hero.svg" width="100%" alt="SWAROOP.OPS, Cloud and DevOps Engineer. Building Infrastructure That Thinks, Scales and Heals.">
</p>

<p align="center">
  <a href="#workloads">Workloads</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#changelog">Changelog</a> ·
  <a href="#pulse">Pulse</a> ·
  <a href="#connect">Connect</a>
</p>

> **I don't just deploy applications. I engineer reliability.**

```console
swaroop@ops:~$ whoami
Swaroop Vyawahare · Junior Cloud & DevOps Engineer · Nashik, India

swaroop@ops:~$ systemctl status career
● career.service - Cloud & DevOps
     Active: active (open to opportunities)
      Tasks: build, automate, teach, learn

swaroop@ops:~$ journalctl -u career --grep=highlight
Trained 30+ students across three batches in AWS, Linux and DevOps
Built SHC, a self-healing platform on Kubernetes
BE Computer Engineering, CGPA 8.55

swaroop@ops:~$ echo $MISSION
Automate. Deploy. Monitor. Improve.
```

## `kubectl describe engineer swaroop`

```yaml
apiVersion: swaroopops.dev/v1
kind: DevOpsEngineer
metadata:
  name: Swaroop Vyawahare
  location: Nashik, India
spec:
  role: Junior Cloud & DevOps Engineer
  education: BE Computer Engineering
  cgpa: 8.55
  focus: [Cloud Infrastructure, Infrastructure Automation, Container Orchestration,
          System Reliability, Observability]
  mindset:
    automate: true
    continuousLearning: true
    reliabilityFirst: true
```

<a id="workloads"></a>

## Featured Workloads

### 01 · SHC: Self-Healing Cluster

A Kubernetes-based platform that detects failures and runs remediation workflows. Prometheus supplies the signals, an Isolation Forest model flags anomalies, and FastAPI services drive the Python automation. Grafana shows the system state.

| Anomaly detection accuracy | F1-score | Detection latency |
| :---: | :---: | :---: |
| **~99%** | **0.9505** | **37.5 ms** |

<sub>Results from project evaluation, not production measurements.</sub>

<img src="./assets/self-healing.svg" width="100%" alt="Conceptual demonstration, not live telemetry: failure detection, anomaly analysis, automated remediation, health verification, recovery.">

- **Detect:** ML-based anomaly detection with Isolation Forest
- **Remediate:** automated recovery workflows on Kubernetes
- **Verify:** health is checked before a workload counts as recovered
- **Observe:** Prometheus metrics and Grafana dashboards

`Kubernetes` `Docker` `Python` `FastAPI` `Prometheus` `Grafana` `Isolation Forest`

**Repository:** [`YOUR_SHC_REPO_URL`](YOUR_SHC_REPO_URL)

---

### 02 · FinOps Cloud Utilization Cost Predictor

A machine learning application that predicts cloud infrastructure cost and identifies unusual resource utilization. Random Forest handles cost prediction and Isolation Forest handles anomaly detection, served through FastAPI with a React and Chart.js interface.

<img src="./assets/finops.svg" width="100%" alt="Resource utilization feeds cost prediction and anomaly detection. Graphs are illustrative. MAPE 7.36 percent, MAE 76.50 dollars, RMSE 101.86 dollars.">

| MAPE | MAE | RMSE |
| :---: | :---: | :---: |
| **7.36%** | **$76.50** | **$101.86** |

- Cost forecasting from resource utilization
- Detection of unusual usage patterns
- Web dashboard for reviewing predictions and anomalies

`Python` `FastAPI` `React` `Scikit-learn` `Random Forest` `Isolation Forest` `Chart.js`

**Repository:** [`YOUR_FINOPS_REPO_URL`](YOUR_FINOPS_REPO_URL)

<a id="architecture"></a>

## Infrastructure Architecture

<img src="./assets/infrastructure.svg" width="100%" alt="Layers: source control, CI/CD, containers, cloud, observability, reliability, with a feedback loop to CI/CD.">

<details>
<summary><b>Full inventory</b></summary>
<br>

| Layer | Tools and concepts |
| --- | --- |
| Cloud | AWS, EC2, VPC, IAM, S3, EBS, EFS, AMI, Auto Scaling, Elastic Load Balancing, Subnets, NAT Gateway, Security Groups |
| Containers | Docker, Docker Compose, Kubernetes, Minikube |
| CI/CD and IaC | Git, GitHub, GitHub Actions, Terraform |
| Observability | Prometheus, Grafana, Health Checks |
| OS and Network | Ubuntu, Linux Administration, Bash, SSH, SCP, DNS, TCP/IP, HTTP/HTTPS, Firewalls, Routing, Subnetting |
| Development | Python, JavaScript, FastAPI, REST APIs |

</details>

<a id="changelog"></a>

## Deployment Changelog

#### `Jul 2025 → Present` · Cloud Trainer, Fortune Cloud Technologies
- Led practical AWS infrastructure labs and cloud troubleshooting
- Taught Linux administration, SSH, networking and DevOps fundamentals
- Trained 30+ students across three batches

#### `Jan 2026 → Mar 2026` · Cloud Intern, TechRedy IT Solutions
- Engineered CI/CD workflows with GitHub Actions and containerized applications with Docker
- Deployed to AWS EC2 behind Nginx reverse proxies
- Provisioned Linux servers and resolved deployment issues

#### `Nov 2024 → Dec 2024` · Machine Learning Intern, Edunet Foundation
- Built an image classification project in Python: preprocessing, training and evaluation

<a id="pulse"></a>

## Infrastructure Pulse

A small pipeline in this repository: GitHub Actions runs a Python script daily, reads my public GitHub data and commits a new SVG when something changes.

<img src="./assets/infrastructure-pulse.svg" width="100%" alt="Infrastructure Pulse: repository, contribution and language statistics generated from public GitHub data.">

<sub><a href="./scripts/generate_dashboard.py">Script</a> · <a href="./.github/workflows/update-dashboard.yml">Workflow</a></sub>

## Education

| Qualification | Institution | Years | Result |
| --- | --- | --- | --- |
| BE, Computer Engineering | Matoshri College of Engineering and Research Centre, Nashik | 2023–2026 | CGPA 8.55 |
| Diploma, Computer Engineering | MIT Polytechnic | 2020–2023 | 82.9% |

<a id="connect"></a>

## Let's Establish a Connection.

**Email:** [dev.swaroop.2004@gmail.com](mailto:dev.swaroop.2004@gmail.com)<br>
**LinkedIn:** [`YOUR_LINKEDIN_URL`](YOUR_LINKEDIN_URL)<br>
**GitHub:** [`YOUR_GITHUB_URL`](YOUR_GITHUB_URL)<br>
**Portfolio:** [`YOUR_PORTFOLIO_URL`](YOUR_PORTFOLIO_URL)<br>
**Resume:** [`YOUR_RESUME_URL`](YOUR_RESUME_URL)

<img src="./assets/footer.svg" width="100%" alt="Servers are disposable. Reliability is deliberate.">

```console
swaroop@ops:~$ exit
Process completed successfully.
```

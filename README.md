# Enterprise-vitess-sharding
Scalable, sharded MySQL with Vitess and ETL integration for clinical/enterprise use cases—runs locally or in the cloud.

This repository provides a fully open-source, end-to-end demo for running scalable, sharded MySQL databases using Vitess, with ingest workflows modeled after AWS Step Functions. The solution supports both local testing and easy extension to AWS, GCP, or Azure.

---

## 1. Local Setup & Testing

### Requirements

- Docker & Docker Compose
- Python 3.10+
- `pip install mysql-connector-python requests`
- Git

### Getting Started
#### Clone and Set Up
 - git clone https://github.com/anilatambharii/Enterprise-vitess-sharding.git
 - cd Enterprise-vitess-sharding

#### Start Vitess & MySQL Locally
 - python aws_stepfunctions/stepfunction_variant_ingest.py
#### Data Migration (Legacy Demo)
 - Update default configs or use env variables in `migration/migrate_existing_data.py`, then run:
 - python migration/migrate_existing_data.py

#### Health Check
 - python vitess/health_monitor.py

#### Sample Data
 - A sample variant record in code:
 - {"patient_id": "patient_001", "info": "BRCA1 pathogenic"}

#### MySQL CLI (Optional)
- mysql -h localhost -P 3307 -u vtuser -p genomics

---

## 2. Running on AWS, GCP, or Azure

### AWS

- Provision Amazon RDS/Aurora with MySQL.
- Deploy Vitess in ECS, EKS, or EC2.
- Set endpoints and credentials in scripts via environment variables.
- Deploy `aws_stepfunctions/stepfunction_variant_ingest.py` as AWS Lambda.
- Use Step Functions workflow template.

### GCP

- Use Cloud SQL (MySQL).
- Deploy Vitess via GKE.
- Update endpoints and configs for GCP managed services.
- Use Cloud Functions/App Engine for ingestion.

### Azure

- Use Azure Database for MySQL.
- Host Vitess on AKS or Azure VMs.
- Update configs for Azure endpoints.
- Integrate with Azure Functions or Logic Apps for ETL.

### Cloud Generalization

- All scripts use environment variables for config.
- Port exposure, user/passwords, workflow resource ARNs are easily swapped.
- Containerize and push usable images for production/integration.

---

## Support

- Open Issues and Pull Requests in this repo for bug fixes and enhancements.
- Contribute platform-specific improvements to benefit all users.

---

*Join the open-source adoption journey—scale your workloads anywhere, and share your enterprise innovation using Vitess!*


# AmbryGenetics Vitess Sharding Demo

## Local & Cloud Setup

Deploy Vitess and MySQL services locally (Docker Compose). For cloud, set environment variables for DB endpoints, Vitess ports, etc.

### Quick Start (Local)
1. `docker-compose -f vitess/docker-compose-vitess.yaml up`
2. Run migration: `python migration/migrate_existing_data.py`
3. Ingest new records: `python aws_stepfunctions/stepfunction_variant_ingest.py`
4. Health check: `python vitess/health_monitor.py`

### Cloud Prep
- Set environment variables for RDS/Cloud SQL/Managed Vitess endpoints.
- Use container orchestration (ECS, GKE, AKS), adjust docker-compose as needed.

## Structure
- `aws_stepfunctions`: Step Functions simulation via Python.
- `vitess`: Cluster setup, admin, health, migration logic.
- `migration`: Data move scripts (legacy → Vitess shards).
- `docs`: Architecture, usage, community guidelines.

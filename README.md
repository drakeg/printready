# PrintReady

[![CI](https://github.com/drakeg/printready/actions/workflows/ci.yml/badge.svg)](https://github.com/drakeg/printready/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://python.org) [![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)](https://docker.com) [![Issues](https://img.shields.io/github/issues/drakeg/printready)](https://github.com/drakeg/printready/issues) [![PRs](https://img.shields.io/github/issues-pr/drakeg/printready)](https://github.com/drakeg/printready/pulls)

Independent STL geometry inspection for print businesses. Early CLI prototype, not a commercial web deployment.

Run locally with Python 3.13: create a virtual environment, install requirements.txt, run `python -m pytest -q` and `python -m printready.demo`. Docker: `docker compose build`, `docker compose run --rm inspection python -m pytest -q`, `docker compose run --rm inspection`. Open output/report.html locally. Output contains synthetic files only; keep customer files and credentials outside Git.

The default inspection limits are 50,000,000 input bytes and 500,000 faces. Set `PRINTREADY_MAX_BYTES` and `PRINTREADY_MAX_FACES` to positive integers to tune them per worker; invalid values fail fast. Compose mounts `./output` for persistence and exposes a dependency-free import healthcheck. The limits and healthcheck are covered by non-Docker tests.

Explicit units and XYZ Euler angles (degrees); rectangular build envelope only. Vertices are welded using Trimesh defaults; topology screening does not detect all self-intersections, thin walls or manufacturing constraints. No guarantee of printability. Production uploads require isolated workers, resource limits and authentication before web exposure.

Django/PostgreSQL planned; Neon, Supabase, ECS, EKS, Kubernetes and Vercel unverified. No public deployment authorized.

# Deployment portability
CLI container is the first target. Django web, PostgreSQL and portable worker planned; managed databases, ECS, EKS, Kubernetes and Vercel require independent validation. No paid resources or public deployment.

## Reproducibility baseline

`requirements-lock.txt` pins the tested runtime dependency set. `requirements.txt` remains the compatibility input for local environments; container and CI builds should install the lock file when exact reproducibility is required. Compose constrains the inspection worker to 2 GiB and 2 CPUs, uses `network_mode: none`, persists generated artifacts under `./output`, and includes an import healthcheck. Docker health and persistence execution checks remain environment-dependent and must be run in a Docker-capable CI or host.

Runtime limits are configurable with `PRINTREADY_MAX_BYTES` and `PRINTREADY_MAX_FACES`; defaults are conservative and invalid values fail fast. The project bundles MIT license notices for the direct Trimesh and PyVista dependencies; regenerate and review the lock file when upgrading dependencies.

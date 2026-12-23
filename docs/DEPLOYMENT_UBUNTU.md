# CIP — Proposed Ubuntu 24.04 Deployment

## Status

This is the recommended future baseline for a Contabo Cloud VPS Plus 12 running Ubuntu Server 24.04 LTS. It is not evidence that CIP is production-ready. A production Compose definition, TLS configuration, backups, CI/CD and readiness checks remain pending.

Confirm the VPS resources, storage type and network policy at provisioning time because plan specifications can change. Do not enable Ollama until CPU, RAM, storage, latency and model licensing have been evaluated; no GPU is assumed.

## Host baseline

1. Install Ubuntu Server 24.04 LTS with current security updates.
2. Create a non-root deployment user with sudo only where required.
3. Use SSH keys; disable root login and password authentication after verifying key access.
4. Configure the provider firewall and UFW:
   - SSH from trusted administration IPs.
   - TCP 80 and 443 publicly.
   - No public 5432, 6379, 8000 or 11434.
5. Enable unattended security updates and time synchronization.
6. Install Docker Engine from Docker's official Ubuntu repository and the current Compose plugin.
7. Configure Docker log rotation and monitor disk usage.

The application should live under a dedicated path such as `/opt/cip`, owned by the deployment user. Deploy from a reviewed tag or immutable commit, not an arbitrary working tree.

## Proposed network layout

- Public reverse proxy: Caddy or Nginx on ports 80/443 with automatic/managed TLS.
- CIP frontend container: loopback or private Docker network only.
- FastAPI backend: private Docker network; publish to host only when operational tooling requires loopback access.
- PostgreSQL and Redis: Docker network only, with named volumes.
- Ollama: disabled; if approved later, private/loopback only.

The browser should continue to use same-origin `/api/` routing. The reverse proxy terminates TLS and forwards to the frontend, whose Nginx proxy forwards API requests to FastAPI.

## Secrets

For an initial single-host deployment:

- Store production environment values outside Git in a root/deployment-user readable file with mode `0600`.
- Generate a long URL-safe PostgreSQL password.
- Never place Binance credentials in V1.
- Never pass secrets to Ollama or any model.

Before V2 or multi-user production, replace environment interpolation with Docker secrets or an external secret manager and add application support for secret files. Environment variables remain visible through container inspection to privileged host users.

## Deployment workflow proposal

```bash
sudo install -d -o cip -g cip /opt/cip
sudo -u cip git clone https://github.com/AlejandroHR14/cip.git /opt/cip/app
cd /opt/cip/app
git checkout <reviewed-tag-or-commit>
cp .env.example .env.production
chmod 600 .env.production
```

After creating a production-specific Compose file and reverse-proxy configuration:

```bash
docker compose --env-file .env.production -f docker-compose.yml -f compose.production.yml config --quiet
docker compose --env-file .env.production -f docker-compose.yml -f compose.production.yml pull
docker compose --env-file .env.production -f docker-compose.yml -f compose.production.yml up --build -d
docker compose --env-file .env.production -f docker-compose.yml -f compose.production.yml ps
```

`compose.production.yml` is intentionally not created yet: its secret, TLS, resource and observability choices must be approved under CIP-010/CIP-057 rather than inferred from the development stack.

## Data protection

- Schedule PostgreSQL backups with explicit retention.
- Encrypt backups and copy them off the VPS/provider account.
- Test restoration; an untested backup is not considered valid.
- Include configuration and migration version in backup metadata.
- Redis AOF is not a substitute for PostgreSQL backup and Redis must not become the durable source of truth.
- Monitor free disk space, inode usage and volume growth.

## Operations and hardening before production

- Add a real readiness endpoint that checks required dependencies with timeouts.
- Add structured logs, request IDs, metrics and actionable alerts.
- Run containers as non-root where practical.
- Pin production image versions/digests and define an upgrade cadence.
- Add CPU/memory limits based on measured load.
- Add CI for tests, build, type checking, lint, dependency and secret scanning.
- Document rollback to the previous image/tag and database compatibility.
- Validate backup restoration and incident access before launch.

## Not exposed or enabled

- No PostgreSQL or Redis host ports.
- No direct public FastAPI port.
- No Ollama startup or model download.
- No Binance API keys.
- No trading, leverage or withdrawal permissions.

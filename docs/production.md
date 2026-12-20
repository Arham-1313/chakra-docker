# Running the production stack

This page is for maintainers who run Chakra on a server. To run Chakra on your own computer, follow the [local setup in the README](../README.md#run-chakra-locally) instead.

The server stack is `docker-compose.yml`. Every service uses `network_mode: host`, so it needs a Linux host. The server also keeps a locked `docker-compose.override.yml` and its own env files, which are not in this repo.

## 1. Clone the codebase into `./codebase/`

```bash
./scripts/clone.sh
```

This clones `chakra-core`, `chakra-backend`, `chakra-frontend` and `chakra-library` into `./codebase/`.

## 2. Create the env files

The `*_stencil.env` files are templates.

| File | Made from | How |
| --- | --- | --- |
| `postgres/database.env` | `postgres/database_stencil.env` | `bash ./scripts/build/postgres.sh`, answer `y` |
| `rabbitmq/message_broker.env` | `rabbitmq/message_broker_stencil.env` | `bash ./scripts/build/rabbitmq.sh`, answer `y` |
| `codebase/chakra-backend/chakra_backend/.env` | `codebase/chakra-backend/chakra_backend/stencil.env` | copy and fill in |
| `codebase/chakra-core/.env` | `codebase/chakra-core/stencil.env` | copy and fill in `SECRET_FLASK` and `CODEBASE_PATH` |

The build scripts use GNU `sed`. Run them on Linux.

## 3. Build the images

```bash
bash ./scripts/build/postgres.sh
bash ./scripts/build/rabbitmq.sh
bash ./scripts/build/memcached.sh
bash ./scripts/build/django.sh
bash ./scripts/build/next.sh
bash ./scripts/build/core.sh
```

## 4. Start the stack

`scripts/prod.sh` starts every service, `chakra-core` included (the `core` profile), and exits. Each container has `restart: always`. `chakra-core` serves the transpiler with gunicorn on `127.0.0.1:5000`.

```bash
./scripts/prod.sh
```

Do not run `chakra-core` with `flask run` in a `tmux` session in production. Nothing restarts it when it dies, and Flask's built-in server is for development only.

Useful commands:

```bash
docker compose --profile core ps                     # status and health of every service
docker compose --profile core logs -f chakra-core    # transpiler logs
docker compose --profile core restart chakra-core    # after ./pack.sh or a chakra-core update
docker compose --profile core down                   # stop everything
```

Without `--profile core`, Compose leaves `chakra-core` alone, which is what `scripts/development.sh` expects.

The backend waits for Postgres to be healthy, and reports healthy once gunicorn answers `/health/`. The frontend reports healthy once Next.js serves `/login/`. If the frontend checkout changed, `next/start.sh` runs `yarn build` first, so the frontend check allows up to 10 minutes.

`scripts/smoke.sh` checks every service after a deploy.

## Ports (host networking)

| Service | Port |
| --- | --- |
| Postgres | 5432 |
| Backend (gunicorn) | 8000 |
| Backend (Daphne, ASGI) | 8001 |
| Frontend (Next.js) | 3000 |
| RabbitMQ (AMQP) | 5672 |
| Memcached | 11211 |
| chakra-core (gunicorn) | 5000 |

## Management commands

```bash
docker compose exec chakra-backend bash
source chakra_backend/.env
python3 manage.py migrate
python3 manage.py seed_website    # root folders and the full site tree; safe to run again
```

## Transpiler changes

After a change to the Scala code in `codebase/chakra-core`, re-pack and restart:

```bash
cd codebase/chakra-core
./pack.sh
cd ../..
docker compose --profile core restart chakra-core
```

# ADR 0001: Core stack and architecture style

**Status:** Proposed
**Date:** 2026-12-29
**Deciders:** Gamidu Welikanna

## Context

Nooks connects several business channels (Gmail, Outlook, Google Calendar, Outlook Calendar, Teams, Google Chat, Slack, Jira, WhatsApp business, Telegram bot) and ranks items by priority. It needs background sync, a rule-based scoring engine, optional AI enrichment, and timed reminders. It is built by one developer, with a goal of learning system design and production practices.

## Decision

1. **Architecture style:** modular monolith. One deployable backend with clear internal modules: connectors, sync, scoring, ai, reminders, and api.
2. **Backend:** Python 3.12 with FastAPI.
3. **Database:** PostgreSQL, hosted on Neon for development.
4. **Background jobs:** a Postgres-backed job table, polled by a worker process. No separate queue service.
5. **Frontend:** Next.js (React) with TypeScript.
6. **Connectors:** each channel is an adapter behind a shared interface (`fetch`, `normalize`, `sync_state`).

## Alternatives considered

| Option | Why not chosen now |
|---|---|
| Microservices | One builder, many moving parts. High operational cost. |
| Serverless functions | Long-running sync jobs and polling are awkward. Harder to debug. |
| Redis or RabbitMQ queue | Extra service to run. Postgres job table is enough at this scale. |
| Django | Viable, but FastAPI is lighter for an API-first design. |
| Local-only SQLite | Does not match production Postgres. Limits later migration. |
| Local Postgres via Docker | Works, but adds setup and needs Docker running. Neon is simpler to start. |

## Consequences

**Positive**
- One codebase and one deploy to manage.
- Strong boundaries between modules, so connectors can be added without changing core code.
- Postgres handles data, jobs, and later search, with fewer moving parts.
- Matches common production patterns for products of this size.

**Negative**
- Background jobs share resources with the API. Watch load as connectors grow.
- Postgres as a queue needs care (locking, retries). Fine at this scale.
- Development requires internet while using Neon.

**Revisit when**
- One module needs independent scaling.
- Job volume exceeds what Postgres polling handles comfortably.
- Many users need multi-region latency.

## Notes
- Local Postgres can replace Neon later with no code change, only a different `DATABASE_URL`.

# Sentinel

**A self-hosted LLM gateway with routing, caching, guardrails, evals, and observability.**

Sentinel sits between applications and large language model (LLM) providers.
Every AI request passes through it, so it can route requests to the right model, recover from provider failures, control costs, keep requests safe, check answer quality, and record everything that happens.

> Status: 🚧 In active development. See the [roadmap](#roadmap) below for progress.

---

## What is Sentinel? (in simple words)

Imagine a big office building where many companies want to talk to experts on the upper floors.
The experts are AI models.
Sentinel is the **front desk** that every visitor passes through.

| Front desk job | What Sentinel does | Technical name |
|---|---|---|
| Directs visitors to the right expert | Sends simple questions to a cheaper model and hard ones to a stronger model | Routing |
| Has a backup plan | If one provider is down, sends the request to another | Fallback, circuit breaking |
| Limits crowds | Stops any single tenant from flooding the system | Rate limiting |
| Remembers answers | Replies instantly to repeated or similar questions | Exact and semantic caching |
| Does security checks | Removes private data, blocks suspicious prompts, validates answer format | Guardrails |
| Spot-checks quality | Scores a sample of answers to catch quality drops | Offline and online evals |
| Keeps a logbook and a control room | Records every call's cost and speed, with dashboards and alarms | Observability |

AI calls are expensive, sometimes wrong, and sometimes unsafe.
Tools like Sentinel are how companies run AI reliably in production.

---

## Features (planned)

- **OpenAI-compatible API** at `POST /v1/chat/completions`, so existing clients work without changes.
- **Multiple providers** behind one common interface (local models via Ollama, hosted APIs, and a fake provider for testing).
- **Reliability**: timeouts, retries with exponential backoff and jitter, provider fallback, and circuit breakers.
- **Multi-tenancy**: API keys per tenant with Redis token-bucket rate limiting.
- **Caching**: exact-match cache in Redis and a semantic cache using embeddings in pgvector.
- **Cost-aware routing**: cheap model first, escalating to a stronger model when validation fails.
- **Guardrails pipeline**: PII redaction, prompt-injection detection, and output schema validation, configurable per tenant.
- **Evals**: an offline golden-set runner that gates CI, plus online LLM-as-judge scoring of sampled live traffic through a queue with a dead-letter queue.
- **Observability**: per-call telemetry in Postgres, OpenTelemetry traces, Prometheus metrics, Grafana dashboards, and alerts.

## Architecture (high level)

```
Client
  │
  ▼
┌──────────────────────── Sentinel ────────────────────────┐
│ Auth + rate limit → Input guardrails → Cache lookup      │
│        → Router → Provider adapter (retry, fallback,     │
│          circuit breaker) → Output guardrails            │
│        → Telemetry + eval sampling                       │
└──────────────────────────────────────────────────────────┘
  │                 │                  │
  ▼                 ▼                  ▼
LLM providers   Redis (cache,     Postgres + pgvector
(Ollama, APIs)  limits, queue)    (telemetry, embeddings)
                                       │
                               Eval worker, Prometheus, Grafana
```

## Tech stack

- **Language and API**: Python, FastAPI, httpx, Pydantic
- **Storage**: PostgreSQL, pgvector, Redis
- **Queue**: Redis Streams
- **Guardrails**: Presidio, custom rules, Pydantic validation
- **Observability**: OpenTelemetry, Prometheus, Grafana
- **Testing and quality**: pytest, Ruff, GitHub Actions, Locust
- **Local setup**: Docker Compose, Ollama

## How Sentinel compares with existing tools

Several tools solve parts of this problem, and Sentinel is built to understand the trade-offs inside them, not to replace them.

- **OpenRouter** is a hosted service offering one API for many models, with routing, fallback, and unified billing.
- **LiteLLM** is an open-source proxy with a unified API, fallbacks, budgets, rate limits, and caching.
- **Portkey** and **Kong AI Gateway** are gateways with routing, caching, guardrails, and observability.
- **Cloudflare AI Gateway** offers caching, rate limiting, and analytics for AI traffic.
- **Helicone** and **Langfuse** focus on LLM observability and evaluation.

In production, starting with one of these tools is often the right choice.
Sentinel combines routing, guardrails, evals, and observability in one small codebase so each design decision is visible and measured.
Design decisions and their trade-offs are recorded in [`DECISIONS.md`](DECISIONS.md).

## Getting started

> Setup instructions will be added as the project develops.

```bash
git clone https://github.com/<your-username>/sentinel.git
cd sentinel
docker compose up
```

---

## Roadmap

The project is built in small layers, about one hour a day for nine weeks.
Every seventh day is a buffer day for catching up or updating `DECISIONS.md`.

### Ground rules

- **Keep it working end to end.** A simple gateway that runs beats a half-built advanced one.
- **Record every decision.** Each choice gets two lines in `DECISIONS.md` explaining why.
- **Measure at every step.** Latency, cost, cache hit rate, and block rate are written down as they are measured.
- **Tests and linting from day one.** CI must stay green, and any failing or flaky test gets fixed right away.
- **Keep costs near zero.** Use Ollama locally, one cheap hosted model, and a fake provider for load tests.

### Week 1: A basic working front desk

- [ ] Day 1: Create the repo, set up Python and FastAPI, add a hello endpoint, and push.
- [ ] Day 2: Install Ollama, download a small model, and call it from a Python script.
- [ ] Day 3: Build the `/v1/chat/completions` endpoint that forwards requests to Ollama.
- [ ] Day 4: Add request and response models with Pydantic, plus basic error handling.
- [ ] Day 5: Set up pytest and write two tests using a fake model.
- [ ] Day 6: Add Ruff and GitHub Actions so lint and tests run on every push.
- [ ] Day 7: Buffer. Write the README and start `DECISIONS.md`.

### Week 2: Multiple providers and a logbook

- [ ] Day 8: Learn the adapter pattern and move Ollama behind a common `Provider` interface.
- [ ] Day 9: Add a second provider (one cheap hosted API).
- [ ] Day 10: Add a fake provider that returns canned answers for tests.
- [ ] Day 11: Add Postgres with Docker Compose and connect to it.
- [ ] Day 12: Create a telemetry table and save one row per call.
- [ ] Day 13: Calculate tokens and cost for each call, and add tests.
- [ ] Day 14: Buffer.

### Week 3: Backup plans and visitor passes

- [ ] Day 15: Add timeouts and retries with exponential backoff and jitter.
- [ ] Day 16: Add fallback to the second provider when the first one fails.
- [ ] Day 17: Learn and build a circuit breaker.
- [ ] Day 18: Write tests using a fake provider that fails on purpose.
- [ ] Day 19: Add API keys per tenant, checked on every request.
- [ ] Day 20: Add Redis to Docker Compose and learn its basics.
- [ ] Day 21: Buffer.

### Week 4: Crowd control and memory

- [ ] Day 22: Learn the token bucket algorithm and build a rate limiter in Redis.
- [ ] Day 23: Return `429 Too Many Requests` when the limit is hit, and add tests.
- [ ] Day 24: Build an exact-match cache in Redis with an expiry time.
- [ ] Day 25: Track and log the cache hit rate.
- [ ] Day 26: Learn what embeddings are and generate them for prompts.
- [ ] Day 27: Add pgvector and store the embeddings.
- [ ] Day 28: Buffer.

### Week 5: Smart memory and smart directing

- [ ] Day 29: Build the semantic cache that reuses answers for similar questions.
- [ ] Day 30: Test with similar questions, tune the similarity threshold, and note the trade-offs.
- [ ] Day 31: Add routing rules that send requests to the cheap model first.
- [ ] Day 32: Escalate to the stronger model when the cheap model's answer fails validation.
- [ ] Day 33: Measure how much money routing saves and record the numbers.
- [ ] Day 34: Write tests for routing.
- [ ] Day 35: Buffer.

### Week 6: Security checks (guardrails)

- [ ] Day 36: Learn the chain of responsibility pattern and design a `Guardrail` interface.
- [ ] Day 37: Add PII redaction on inputs using Presidio.
- [ ] Day 38: Add a rule-based prompt-injection check.
- [ ] Day 39: Add an output guardrail that validates answer format.
- [ ] Day 40: Make guardrails configurable per tenant and log every block.
- [ ] Day 41: Measure block rate and added latency, and add tests.
- [ ] Day 42: Buffer.

### Week 7: Quality inspector (evals)

- [ ] Day 43: Create a golden set of 30-50 prompts with expected answers.
- [ ] Day 44: Write a script that runs the golden set and produces a score.
- [ ] Day 45: Make the CI build fail when the eval score drops.
- [ ] Day 46: Learn Redis Streams and send a sample of live calls to a queue.
- [ ] Day 47: Build a worker that scores sampled calls with an LLM as judge, and save the scores.
- [ ] Day 48: Add a dead-letter queue for failed eval jobs, and add tests.
- [ ] Day 49: Buffer.

### Week 8: Control room (observability)

- [ ] Day 50: Learn OpenTelemetry basics and add tracing to requests.
- [ ] Day 51: Add a Prometheus metrics endpoint.
- [ ] Day 52: Add Grafana to Docker Compose and build a first dashboard.
- [ ] Day 53: Add panels for cost, latency, cache hits, guardrail blocks, and eval scores.
- [ ] Day 54: Add alerts for cost spikes and eval score drops.
- [ ] Day 55: Buffer.

### Week 9: Prove it and ship it

- [ ] Day 56: Run a load test with Locust against the fake provider.
- [ ] Day 57: Record the results and fix one bottleneck.
- [ ] Day 58: Draw the architecture diagram.
- [ ] Day 59: Write a short design doc, mostly from `DECISIONS.md`.
- [ ] Day 60: Record a three-minute demo video.
- [ ] Day 61: Update this README with measured results.
- [ ] Day 62: Draft a blog post about building Sentinel.
- [ ] Day 63: Publish the blog post and polish the README.

### Stretch goals

- [ ] Deploy on Kubernetes locally with kind (Deployment, Service, probes, autoscaling).
- [ ] Add streaming responses with server-sent events.
- [ ] Replace rule-based injection detection with a classifier.
- [ ] Switch the eval queue from Redis Streams to Kafka and compare.

### If behind schedule, cut in this order

1. Kubernetes
2. Online evals
3. Semantic caching

The provider layer, reliability, guardrails, offline evals, and telemetry form the core and stay in.

---

## Results

> Measured numbers will be added here as each milestone is completed.

| Metric | Value |
|---|---|
| Gateway latency overhead (p95) | TBD |
| Throughput under load | TBD |
| Cache hit rate | TBD |
| Cost saved by routing and caching | TBD |
| Guardrail block rate and false positives | TBD |
| Regressions caught by CI eval gate | TBD |

## License

MIT
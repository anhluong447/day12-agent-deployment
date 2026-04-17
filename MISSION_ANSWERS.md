# Day 12 Lab - Mission Answers

## Part 1: Localhost vs Production

### Exercise 1.1: Anti-patterns found
1. The API key and secrets were hardcoded directly into the strings.
2. Port was fixed strictly inside the code rather than using environment variables.
3. Used development or debug mode flags in the production initialization logic.
4. Missing Health and Readiness probes which left orchestrators blind to the application's actual state.
5. Missing Graceful Shutdown signals causing abrupt drops of active client requests when the server closes.

### Exercise 1.3: Comparison table
| Feature | Develop | Production | Why Important? |
|---------|---------|------------|----------------|
| Config  | Hardcoded variables | Environment variables (`os.getenv`) | Avoids secret leaks and allows portable configuration. |
| Health Check | None | `/health` and `/ready` probes | Helps platform orchestrators reboot broken containers. |
| Logging | `print()` standard output | Structured JSON logging | Enables automated log parsing in services like Datadog. |
| Shutdown | Immediate drop | Signal handling (`signal.SIGTERM`) | Allows the server to safely finish open tasks before exiting. |

## Part 2: Docker

### Exercise 2.1: Dockerfile questions
1. Base image: `python:3.11-slim` ensures a minimal linux footprint compared to full `ubuntu`.
2. Working directory: `/build` for stage 1 (Builder), then `/app` for stage 2 (Runtime).
3. Why `COPY requirements.txt` first?: To leverage Docker layer caching so we only rebuild dependencies when `requirements.txt` changes.
4. CMD vs ENTRYPOINT: `CMD` specifies default arguments passed to the entrypoint which we can easily override via terminal, whereas `ENTRYPOINT` strictly defines the parent executable.

### Exercise 2.3: Image size comparison
- Develop: ~1.1 GB (Includes build-tools, headers, testing kits)
- Production: ~165 MB (Only the pure python runtime and raw application payload)
- Difference: ~85% reduction.

## Part 3: Cloud Deployment

### Exercise 3.1: Railway deployment
- URL: `https://agent-production-4e72.up.railway.app`
- Screenshot: (Images saved to repository `screenshots/` directory)

## Part 4: API Security

### Exercise 4.1-4.3: Test results
- API key verification works: Calling the `/ask` endpoint without valid Headers strictly returns `401 Unauthorized`.
- Rate Limiting works: Flooding the endpoint yielded `429 Too Many Requests` due to the Sliding Window logic handling per-user burst scenarios smoothly.

### Exercise 4.4: Cost guard implementation
Extracted the token footprint logic into a dedicated module `cost_guard.py`. We initialize the connection to `Redis` using centralized config. Every time a request resolves, it evaluates the `estimated_cost` based on standard token pricing, sums it with the month-to-date tracking key `budget:{user_id}:2026-04`, and interrupts with a `503 Service Unavailable` if the `$10/month` limit is breached. Redis allows automatic `expire` on keys to clear outdated month quotas effortlessly.

## Part 5: Scaling & Reliability

### Exercise 5.1-5.5: Implementation notes
Moved `_rate_windows` and `_daily_cost` dictionaries completely out of the local Python RAM. Scalability demands Stateless design: Every agent instance reads and writes to the centralized `Redis` instance via Pipelines. This allows NGNIX or Railway Load Balancers to route API requests arbitrarily across 1 or 50 active Agent replicas while maintaining universal state consistency without memory leaks.

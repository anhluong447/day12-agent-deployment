# Deployment Information

## Public URL
https://agent-production-4e72.up.railway.app

## Platform
Railway

## Test Commands

### Health Check (Liveness Probe)
```bash
curl https://agent-production-4e72.up.railway.app/health
```

### Readiness Check
```bash
curl https://agent-production-4e72.up.railway.app/ready
```

### API Test (with authentication)
```bash
curl -X POST https://agent-production-4e72.up.railway.app/ask \
  -H "X-API-Key: my-secret-key-123" \
  -H "Content-Type: application/json" \
  -d '{"question": "How to deploy an Agent using Docker?"}'
```

## Environment Variables Set
- `PORT` (Provided by Railway)
- `REDIS_URL` (Provided by Railway linked Redis Service)
- `AGENT_API_KEY` (my-secret-key-123)
- `OPENAI_API_KEY` (mock)
- `ENVIRONMENT` (production)
- `JWT_SECRET` (my-super-secret-jwt)

## Screenshots
Please check the `screenshots/` directory for visual confirmations of the live deployment, pipeline logs, and Redis linkage verification!

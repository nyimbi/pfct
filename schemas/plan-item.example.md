<!-- docs-qa: ignore-file DOC004 -->
# Example only. Shape of docs/plans/pfct/items/<id>.md.
# The depth bar: a junior engineer implements this without making a technical,
# architectural, structural, or algorithmic decision. Anything left open here is
# a decision nobody reviews.

# P-005: Rate limit the refund endpoint per tenant

## Context and evidence

- Findings: F20-1 (no CSRF), F20-4 (no per-tenant limit on refunds).
- Evidence: ev-2026-12-10T19-23-10Z-001 (48211 refund rows), ev-...-007 (burst of 611 refunds in 60s from one tenant).
- The endpoint currently calls `refundHandler` directly with no limiter.

## Target state

- More than 20 refund attempts per tenant per minute return HTTP 429 with `Retry-After`.
- A rejected attempt writes no row to `billing.refunds` and no audit record.
- The limit survives a process restart, so it is shared state, not memory.

## Decisions closed

| Decision | Chosen | Rejected | Why |
|---|---|---|---|
| Algorithm | Token bucket, capacity 20, refill 20/min | Sliding window log | Log stores one timestamp per request per tenant, O(n) memory and O(n) pruning; the bucket is O(1) memory and O(1) time |
| Storage | Redis 7, hash per tenant | In-process map | In-process resets on deploy and is per-instance, so N instances multiply the limit |
| Atomicity | Lua script, one round trip | WATCH/MULTI retry loop | The retry loop livelocks under exactly the burst this limit exists to stop |
| Key | `rl:refund:{tenant_id}` | `rl:{tenant_id}` | Namespacing per action lets later limits coexist without collision |
| Rejection surface | 429 plus `Retry-After: <seconds>` | 403 | 403 says forbidden, which is false; the caller may retry |
| Failure mode | Fail open when Redis is unreachable, log at error | Fail closed | A refund outage during a payment incident is worse than a rate-limit bypass; the bypass is recorded |

## Files touched

| Path | Change |
|---|---|
| `apps/web/lib/ratelimit/token-bucket.ts` | new |
| `apps/web/lib/ratelimit/token-bucket.test.ts` | new |
| `apps/web/app/api/billing/refund/route.ts` | modified, calls the limiter before the handler |
| `migrations/0021_refund_ratelimit_note.sql` | new, adds a comment only, no table |

## Interfaces

```ts
export type LimitResult =
  | { allowed: true; remaining: number }
  | { allowed: false; retryAfter: number };

export function refundLimit(tenantId: string): Promise<LimitResult>;
```

Redis key `rl:refund:{tenant_id}`, hash fields `tokens` and `ts`. The Lua script takes `capacity`, `refill_per_ms`, and `now_ms`, returns `{allowed, remaining, retry_after}`.

## Algorithm and complexity

Token bucket: `tokens = min(capacity, tokens + (now - ts) * rate)`, then `tokens >= 1 ? tokens - 1 : reject`. Time complexity O(1), space O(1) per key. Verified against src-google-sre (archived), which states the bucket tolerates bursts up to capacity while bounding the long-run rate, which is the required shape here: refunds arrive in bursts but must not exceed 20/min.

## Implementation steps

1. Create `token-bucket.ts` with the type and the Lua script as a module constant.
2. Export `refundLimit` that calls `EVALSHA` with the script, falling back to `EVAL` on `NOSCRIPT`.
3. On Redis error, catch, log `ratelimit_unavailable`, return `{ allowed: true, remaining: -1 }`.
4. In `route.ts`, call `refundLimit(session.tenantId)` after auth and before CSRF validation.
5. On `allowed: false`, return 429 with `Retry-After` and no body.
6. Add the migration comment.

## Tests

| Case | Input | Expected |
|---|---|---|
| Under limit | 19 calls in 1s | all allowed, remaining 1 on the last |
| At limit | 21st call in 1s | rejected, `retryAfter` between 1 and 3 |
| Refill | 21st call 61s later | allowed |
| Restart | new process, same key | count preserved |
| Redis down | client throws | allowed, error logged once |

## Migration and rollback

Forward: deploy the lib, then the route change, then the migration comment. Rollback: revert the route commit first, so limiter code stays dormant; the lib is inert without a caller.

## Acceptance

```bash
node --test apps/web/lib/ratelimit/token-bucket.test.ts && echo pass
```

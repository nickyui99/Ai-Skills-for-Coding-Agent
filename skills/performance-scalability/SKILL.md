---
name: performance-scalability
description: Diagnose, design, and verify software performance and scalability using measurement, budgets, profiling, capacity models, efficient data access, bounded concurrency, caching, and realistic load tests. Use for latency, throughput, memory, CPU, database, queue, cost, hot-path, or high-growth concerns.
---

# Performance and Scalability

Optimize from evidence. Preserve correctness, security, and operability while meeting explicit user-facing and resource goals.

## Define the target

Establish:

- workload shape and representative request mix;
- latency percentiles, throughput, and concurrency targets;
- data size and growth rate;
- CPU, memory, I/O, network, and cost budgets;
- availability and consistency constraints;
- current baseline and measurement environment.

Do not optimize an unspecified metric or rely on averages alone. Use percentiles and distributions for user-facing latency.

## Measure before changing

- Reproduce the issue with a stable workload.
- Instrument end-to-end latency and major sub-operations.
- Profile CPU, allocation, lock contention, queries, I/O, and network calls as relevant.
- Identify the constrained resource and saturation point.
- Separate client, application, dependency, database, and infrastructure time.
- Confirm measurements are not dominated by warmup, debug settings, or test-environment artifacts.

State whether a conclusion is measured, modeled, or inferred.

## Fix the dominant cost

Inspect in this order where applicable:

1. unnecessary work and repeated computation;
2. algorithmic complexity and unbounded collections;
3. query count, indexes, scans, joins, and result size;
4. remote call count, payload size, batching, and connection reuse;
5. serialization, allocation, copying, and compression;
6. contention, synchronization, and blocking in async paths;
7. cache behavior and duplicated reads;
8. infrastructure sizing and topology.

Prefer removing work over making unnecessary work faster.

## Design efficient data access

- Bound and paginate large reads.
- Select only required fields.
- Eliminate query-per-item behavior.
- Use indexes supported by measured query patterns.
- Batch safely without creating oversized transactions.
- Keep transactions short and predictable.
- Model hot keys, skew, and partition growth.
- Protect serving traffic from migrations and analytics workloads.

Review query plans and production-like cardinality before trusting a database optimization.

## Use caching deliberately

Define:

- key and value;
- ownership and source of truth;
- expiration and invalidation;
- maximum size and eviction;
- consistency and staleness tolerance;
- stampede and hot-key protection;
- privacy and tenant isolation;
- behavior when the cache is unavailable.

Do not add caching without an invalidation and failure model.

## Bound concurrency and queues

- Set concurrency from downstream capacity, not caller demand.
- Apply backpressure before resources saturate.
- Bound queues, payloads, batches, retries, and fan-out.
- Preserve cancellation and timeouts.
- Avoid shared locks on hot paths.
- Define overload behavior and load shedding.
- Track queue age as well as queue depth.

Concurrency can move a bottleneck rather than remove it. Measure the entire system after changes.

## Model capacity

Estimate:

```text
required concurrency ≈ arrival rate × average service time
```

Then account for burstiness, tail latency, retries, redundancy, headroom, and dependency quotas. Validate the model with load tests and real telemetry.

## Verify the improvement

- Compare before and after with the same representative workload.
- Report latency percentiles, throughput, errors, saturation, and cost.
- Test steady state, bursts, warmup, and recovery.
- Check correctness and resource leaks under load.
- Confirm no important regression moved to another dependency or percentile.
- Add a benchmark or performance guardrail when stable and useful.

Document the measured result, test limitations, capacity assumptions, and the point at which the design must be revisited.

Надай конкретну конфігурацію системи для точного тюнінгу connection pooling.



Потрібно:



```yaml id="p3v8qx"

database: PostgreSQL 16



app\_framework: FastAPI (async SQLAlchemy 2.0)



peak\_rps: 50000



avg\_latency:

&#x20; db\_query\_ms: 12

&#x20; api\_response\_ms: 80



deployment\_type: Kubernetes (autoscaling enabled)



target\_configuration:

&#x20; app\_instances: 40

&#x20; db\_cpu\_cores: 32

&#x20; db\_memory\_gb: 128

&#x20; read\_replicas: 3

&#x20; write\_ratio: 30%

&#x20; read\_ratio: 70%

&#x20; use\_pg\_bouncer: true

&#x20; pooling\_mode: transaction

```



Після цього я згенерую:



\* optimal pool sizing (app-side + PgBouncer-side)

\* per-instance connection limits

\* global DB connection budget

\* saturation prevention strategy

\* burst handling model

\* transaction vs session pooling tradeoffs

\* async driver tuning (asyncpg / SQLAlchemy)

\* PgBouncer config (`pgbouncer.ini`)

\* PostgreSQL `max\_connections` sizing

\* backpressure strategy

\* connection storm protection

\* retry/jitter policy

\* Python FastAPI + SQLAlchemy pool config

\* monitoring metrics (Prometheus)

\* alert thresholds

\* failure scenarios (DB overload, replica lag, pool exhaustion)

\* scaling formula for future RPS growth




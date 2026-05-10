Надай SQL-схему та параметри міграції.



Потрібно:



```sql id="k4t8px"

\-- SQL schema example



CREATE TABLE organizations (

&#x20;   id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&#x20;   name TEXT NOT NULL,

&#x20;   created\_at TIMESTAMPTZ NOT NULL DEFAULT now()

);



CREATE TABLE users (

&#x20;   id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&#x20;   organization\_id UUID NOT NULL REFERENCES organizations(id),

&#x20;   email CITEXT NOT NULL UNIQUE,

&#x20;   status SMALLINT NOT NULL DEFAULT 1,

&#x20;   profile JSONB,

&#x20;   created\_at TIMESTAMPTZ NOT NULL DEFAULT now()

);



CREATE INDEX idx\_users\_org\_status

ON users(organization\_id, status);



CREATE TABLE posts (

&#x20;   id BIGSERIAL PRIMARY KEY,

&#x20;   author\_id UUID NOT NULL REFERENCES users(id),

&#x20;   title TEXT NOT NULL,

&#x20;   body TEXT,

&#x20;   published BOOLEAN NOT NULL DEFAULT false,

&#x20;   created\_at TIMESTAMPTZ NOT NULL DEFAULT now()

);

```



Додатково:



```yaml id="q7m2dn"

database\_type: PostgreSQL 16



existing\_migrations:

&#x20; - 202501010101\_init

&#x20; - 202502150930\_add\_posts

```



Після цього я згенерую:



\* production-ready `schema.prisma`

\* relations та `@relation`

\* Prisma indexes (`@@index`, `@@unique`)

\* enum mappings

\* JSON/JSONB mappings

\* migration workflow

\* `prisma migrate` commands

\* rollback notes

\* Python validation script

\* compatibility warnings для unsupported PostgreSQL features:



&#x20; \* partial indexes

&#x20; \* exclusion constraints

&#x20; \* triggers

&#x20; \* RLS

&#x20; \* generated columns

&#x20; \* materialized views

&#x20; \* custom extensions




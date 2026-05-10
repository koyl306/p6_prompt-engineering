Надай конкретні параметри для генерації production-grade RLS policies.



Потрібно:



```yaml id="c0u9bw"

tables:

&#x20; employees:

&#x20;   tenant\_column: tenant\_id

&#x20;   owner\_column: user\_id



&#x20; departments:

&#x20;   tenant\_column: tenant\_id



roles:

&#x20; - employee

&#x20; - manager

&#x20; - hr\_admin

&#x20; - platform\_admin



tenant\_model:

&#x20; type: shared\_schema



access\_rules:

&#x20; - role: employee

&#x20;   table: employees

&#x20;   permissions: \[SELECT]

&#x20;   condition: "user can read only own profile"



&#x20; - role: manager

&#x20;   table: employees

&#x20;   permissions: \[SELECT, UPDATE]

&#x20;   condition: "manager can access employees in own department"



&#x20; - role: hr\_admin

&#x20;   table: employees

&#x20;   permissions: \[SELECT, INSERT, UPDATE]

&#x20;   condition: "hr\_admin can manage all employees inside tenant"



&#x20; - role: platform\_admin

&#x20;   table: "\*"

&#x20;   permissions: \[ALL]

&#x20;   condition: "cross-tenant administrative access"



role\_definitions:

&#x20; app\_user:

&#x20;   inherits: \[]

&#x20; employee:

&#x20;   inherits: \[app\_user]

&#x20; manager:

&#x20;   inherits: \[employee]

&#x20; hr\_admin:

&#x20;   inherits: \[manager]

&#x20; platform\_admin:

&#x20;   inherits: \[]

```



Після цього я згенерую:



\* ALTER TABLE ENABLE ROW LEVEL SECURITY

\* FORCE ROW LEVEL SECURITY

\* SELECT / INSERT / UPDATE / DELETE policies

\* secure session context pattern

\* anti-privilege-escalation protections

\* helper functions

\* SET LOCAL / current\_setting() best practices

\* BYPASSRLS recommendations

\* SECURITY DEFINER risks

\* production-ready PostgreSQL SQL scripts




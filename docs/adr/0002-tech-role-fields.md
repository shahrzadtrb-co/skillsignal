# ADR-002: Tech role fields

Date: 2026-11-14
Status: Accepted

## Context

ADR-001 decides which postings are tech jobs. A single skill share over all tech
jobs mixes very different roles, so SkillSignal also reports shares per field.
The wanted fields are Security, DevOps, Data Science, AI Engineering, Software
Engineering and Backend.

A first keyword test on the 130 usable jobs from the sample (pages 1 and 2,
27 Oct 2026) gave:

| Field | Jobs |
| --- | --- |
| Software Engineering | 43 |
| AI Engineering | 28 |
| DevOps | 24 |
| Backend | 12 |
| Data Science | 9 |
| Security | 6 |

- 19 jobs matched two or more fields, for example "Senior AI Security Engineer"
  (Security and AI Engineering) and "Senior Java Developer" (Backend and
  Software Engineering).
- 28 jobs matched no field, for example "FPGA Engineer", "Senior Compiler
  Engineer", "Senior Engineering Manager" and "Technical Support Engineer".
  A Hardware field was added after this test to take embedded, FPGA, firmware
  and compiler roles out of Other.
- Security (6) and Data Science (9) are small; a skill share on fewer than about
  10 jobs changes a lot when one job is added or removed.

## Decision

1. Fields: Security, AI Engineering, Data Science, DevOps, Backend, Hardware,
   Software Engineering, and Other. Backend is its own field. Hardware covers
   embedded, FPGA, firmware, compiler and OT roles.
2. Keywords per field (a starting list, to be revised). Matching follows ADR-001:
   ignore upper and lower case; keywords of 3 letters or fewer match as a whole
   word, longer ones anywhere in the title.
   - Security: `security`, `cyber`, `threat`
   - AI Engineering: `ai`, `ki`, `ml`, `machine learning`, `mlops`, `llm`,
     `generative`, `reinforcement learning`
   - Data Science: `data`, `daten`, `analyst`, `analytics`, `scientist`
   - DevOps: `devops`, `sre`, `site reliability`, `cloud`, `platform`,
     `infrastructure`, `infra`, `admin`, `linux`, `network`
   - Backend: `backend`, `java`, `.net`, `node.js`, `django`
   - Hardware: `hardware`, `embedded`, `fpga`, `firmware`, `compiler`, `iot`,
     `verification`, `ot`, `leittechnik`
   - Software Engineering: `software`, `developer`, `entwickler`, `fullstack`,
     `full stack`, `frontend`, `mobile`, `android`, `ios`
3. A job that matches several fields counts in one field only: the first
   matching field in this order: Security, AI Engineering, Data Science, DevOps,
   Backend, Hardware, Software Engineering.
4. A tech job that matches no field goes to Other.

## Consequences

Result on the 131 usable jobs: Software Engineering 27, AI Engineering 27,
DevOps 23, Other 18, Hardware 11, Backend 11, Data Science 8, Security 6. Every
job is in exactly one field, so the fields add up to 131.

Easier:

- Each job has one field, so field totals add up to the all-tech total and are
  easy to check in tests.
- Narrow fields win, so "Senior AI Security Engineer" goes to Security and
  "Senior Java Developer" to Backend.

Harder, or wrong:

- The order decides the field for 21 jobs: "Agentic AI Software Engineer" counts
  only in AI Engineering, not in Software Engineering, and "Senior Hardware
  DevOps Engineer" only in DevOps, not in Hardware.
- Other still holds 18 jobs: support roles, engineering managers, solutions
  engineers, and single roles such as "Blockchain Engineer" and "UI/UX Engineer".
- Security (6) and Data Science (8) are too small for stable skill shares; they
  should show their job count next to every share.
- Some keywords are too broad: `platform` puts "Senior Software Engineer -
  Search Platform" in DevOps, and `admin` puts "Senior NetSuite Administrator &
  Developer" there too.

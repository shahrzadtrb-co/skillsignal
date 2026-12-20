# ADR-001: What counts as a job

Date: 2026-11-01
Status: Accepted

## Context

SkillSignal reports skill shares: jobs mentioning a skill divided by jobs with a usable
description. The Arbeitnow API returns individual postings identified by slug.
In a sample of 490 unique postings (pages 1 and 2, 27 Oct 2026):

- 12 ads (same company and title) appear as 57 postings in different cities.
  9 of these ads (50 postings) have identical cleaned text in every city.
- One company (econex) posted 37 postings for 3 title spellings of 2 side jobs.
- Most postings are not tech roles. 157 of 490 titles match an include keyword;
  the exclude list removes 24, leaving 133 postings in scope.
- Description lengths after cleaning range from 171 to 9,909 characters
  (median 3,352). Only 2 are under 500; the next shortest is 794.
- Only 183 of 490 postings are in Germany (judged by the promo link domain).

## Decision

1. Job identity: Postings count as the same job when they have the same company and same job description or the same company and same job title.

2. Scope: postings from all countries on Arbeitnow are included.
   A job is in scope when its title contains at least one include keyword
   and no exclude keyword. Matching ignores upper and lower case.
   Keywords of 3 letters or fewer (`ml`, `ai`, `ki`, `it`) must match as a
   whole word; longer keywords may appear anywhere in the title.
   - Include: `developer`, `entwickler`, `engineer`, `software`, `fullstack`,
     `full stack`, `backend`, `frontend`, `programmer`, `data`, `daten`,
     `machine learning`, `ml`, `ai`, `ki`, `devops`, `cloud`, `platform`,
     `security`, `it`, `system`, `admin`, `informatik`
   - Exclude: `embedded finance`, `facility`, `manufacturing`, `industrialization`,
     `anlagenbau`, `business engineer`, `value engineer`, `project engineer`,
     `sales`, `marketing`, `account executive`, `partner manager`,
     `operations manager`, `contracts`, `product manager`, `project manager`,
     `projektmanager`
   Werkstudent and internship roles: included, with the same keyword rules.
3. Usable description: at least 500 characters after removing HTML and the
   Arbeitnow promo link. Shorter descriptions are stored but excluded from skill
   shares, and the number excluded is reported.

## Consequences

Result on the sample: 490 postings become 437 jobs; 132 are in scope and
131 have a usable description.

Easier:

- All three rules are exact text checks, so they are simple to code and test.
- A company that posts one job in many cities counts once
  (econex: 37 postings become 2 jobs).

Harder, or wrong:

- Exact matching misses near copies: one changed character in the title and the
  description makes two jobs. Accepted: econex "- 4064" and "- 4304" have
  different titles and slightly different texts, so they stay 2 jobs.
- Different jobs from one company that share most of their text stay separate
  (wanted: "Java Fullstack" and "TypeScript Fullstack" are 77% similar).
- False positives the title filter lets in: "Technical Support Engineer",
  "Desktop Support Engineer", "Hyperscaler & Systems Integrator Partner Manager".
- Misses: SAP roles (12 German titles) are out; German compound titles are only
  caught when they contain a keyword ("Entwicklungsingenieur" only via
  "Produktentwickler").
- All countries are in scope, but the README promises jobs in Germany.
  One of the two must change.
- These rules are tested in code and revisited after the Milestone 4 evaluation.

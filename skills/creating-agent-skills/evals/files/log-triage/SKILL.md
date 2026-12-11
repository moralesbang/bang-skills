---
name: log-triage
description: Groups application log errors by root cause and ranks them by impact. Use when the user shares a log file or asks what is failing in production.
---

# Log triage

Group errors by the deepest frame that belongs to the app, not by message. Rank by affected users (`uid=`), not by line count: a retry loop can print thousands of lines for one user.

Write the report as a table: rank, cause, users, first seen.

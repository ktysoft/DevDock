---
paths:
  - "src-tauri/**/*"
---
# Backend rules
Separate domain, use cases, ports and adapters. Validate IDs and trust boundaries. Explicit argv, cwd, scoped authentication, per-common-dir lock, cancellation, redaction. No blocking UI, generic IPC or global auth mutations. Use typed error codes and transaction migrations. Follow docs/03-architecture.md and docs/10-security.md.

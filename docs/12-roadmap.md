# Aşamalar ve tamamlanma kapıları
Bir aşamada bir feature slice; gereksinim CSV durumlarını `planned/in_progress/implemented/verified/blocked/deferred` ile güncelle. Her phase sonunda kullanıcı özeti ve onay, otomatik commit/push yok. P0–P4 MVP; P5–P7 v1.0. P8 yalnız ayrı onay.

| Phase | Hedef ve teslimat | Kabul kapısı |
|---|---|---|
| P0 | Scaffold, toolchain, CI, IPC boundary, migrations, locale/theme, test harness | Temel pencere açılır; lint/type/build/Rust test ve Windows smoke; bağımlılık ADR ve lockfiles; güvenlik varsayılanları |
| P1 | Envanter, tarama, kategori/alan/etiket, proje CRUD, filtre, pin, archive, notes basic, remote-only placeholder gerçek kayıt | T01/T14; restart persistence, source untouched; 500 list target ölçümü |
| P2 | Git motoru, accounts, API/SSH/HTTPS, fetch/pull/commit/push/clone/branch/stash/diff, batch | T02–T08/T19; real two-account opt-in test gerekli; failure paths and bytes preservation |
| P3 | IDE/AI launcher, default editor, custom tools, profiles, runtime/service base | T09–T11; gerçek VS Code/Claude/VS varsa smoke; unavailable tools explicit; account context warning |
| P4 | Tray, quick access, global shortcut, command palette, single instance, autostart, Explorer opt-in | T13; keyboard + high DPI; MVP usable offline, no unsafe default |
| P5 | Doctor, memory/docs, AI session tracking, templates, service/port advanced, activity/time, GitHub read-only issues/PR/actions/releases, collections | T11/T16/T20; no hidden execution; report unknown states |
| P6 | Customer/projects, money, deadlines, renewals, revisions, reports and notifications | T15; privacy, local data, accurate currency/time |
| P7 | Backup/import, security review, performance, accessibility, full QA, signed release path, install/uninstall | T12/T17/T18 + all regression; evidence and release checklist; signed update infrastructure if available, otherwise disabled |
| P8 | Optional Docker/deploy/AI summaries/cloud/extension/worktree advanced | separate PRD/threat model and explicit approval |

## Aşama yürütme
Inspect → read targeted docs → plan/change list → test → implementation → lint/build/real verification → update requirement matrix & STATUS → review blockers. P0 initial code in temp scaffold if needed, integrate without overwriting planning. No fake backend. UI placeholders for unavailable modules clearly marked and disabled. Feature flags for incomplete advanced modules. P2 may be split P2a local Git, P2b auth, P2c remote operations; do not enable remote writes before verified P2b. Release scope includes all P0–P7 mandatory requirements; optional advanced entries deferred. No fixed time estimate without environment.

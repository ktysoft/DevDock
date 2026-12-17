# Mimari ve teknoloji
## Seçimler
Tauri 2 + Rust stable MSVC, React/TypeScript strict + Vite, Tailwind CSS + shadcn/ui, Lucide, SQLite (Rust rusqlite önerisi; tek DB sahibi), TanStack Query (IPC veri cache), Zustand (yalnız yerel UI state), i18next, Zod (UI runtime doğrulama), TanStack Table/dnd-kit ihtiyaca göre; Monaco yalnız büyük diff/doküman gerekirse lazy load. Git for Windows CLI, GitHub REST API ve güvenli auth adaptörü. Node LTS/npm, Cargo; exact sürümler P0 ADR ve lockfile. Vitest/Testing Library, Rust tests, Windows entegrasyon smoke. Gereksiz bağımlılık ekleme.

## Katmanlar
UI (main/quick) → tipli Tauri IPC → application services → domain (saf iş kuralları) → ports (RepoStore, GitRunner, CredentialStore, GitHubClient, ToolDetector, ProcessSupervisor, Clock, FileScanner) → platform adapters (Windows, SQLite, Git, REST). Sırlar ve dosya sistemi yalnız Rust. UI event'leri credential/ham komut çıktılarını taşımaz. Domain ID'ler UUID; tarih UTC ISO, yerel gösterim. Tek instance + per repo lock; global sınırlı işlem havuzu. SQLite işlemleri UI thread dışında; migrations transaction; write serialization. Git/HTTP/file taramaları bloklamayan worker ve cancellation token. Git common dir lock, worktree farkı. Olaylar: ProjectChanged, GitSnapshotChanged, OperationProgress, OperationFinished, ServiceChanged, AccountChanged. Event'ten sonra query invalidate; monoton generation ile eski sonuç reddi.

## Hedef repo yapısı (P0 üretir)
```
src/{app,components,features/{projects,git,accounts,launcher,quick,doctor,memory,business,settings},lib/ipc,i18n,styles}
src-tauri/{src/{domain,application,ports,adapters,ipc,platform},capabilities,migrations,tests}
tests/{fixtures,e2e,windows}
.github/workflows/ci.yml
```
İşlevsel domain saf; adapter trait test doubles; serde typed DTO + TS tipleri tek sözleşmeden üretilmeli veya contract test ile eşit tutulmalı. Tauri plugin tray, global-shortcut, single-instance, dialog, notification, autostart, updater yalnız gerekirse. Custom command erişimini window label + işlem yetkisi kontrolü ile sınırla; capabilities alone yeterli varsayma. Shell genel erişimi verme.

## IPC sözleşmesi
Her istek typed DTO, projectId/accountId, gerekirse expectedRevision/operationId; backend ID'yi çözümleyip yolu kontrol eder. `list_projects(filter,cursor)`, `import_candidates(rootIds,depth)`, `register_project(candidateId,metadata)`, `edit_project(id,patch,revision)`, `remove_project(id)`, `get_git_snapshot(id)`, `start_git_operation(id,kind,expectedHead,remoteId,accountId,confirmation)`, `cancel_operation(id)`, `list_accounts()`, `verify_account(id,transport,repoId)`, `list_tools()`, `launch_profile(id,profileId,confirmation)`, `stop_service(id)`, `run_doctor(id)`, `save_note(id,content,revision)`, `export_backup(options)`. Ayrı salt okunur ve değiştirici komutlar. Error: code, localizedMessageKey, retryable, safeDetails, operationId. Codes: PATH_MISSING, PATH_UNTRUSTED, GIT_NOT_FOUND, AUTH_REQUIRED, ACCOUNT_MISMATCH, UPSTREAM_MISSING, DIRTY_TREE, DIVERGED, REPO_BUSY, STALE_STATE, OFFLINE, PORT_IN_USE, TOOL_MISSING, CANCELLED, RATE_LIMITED, INTERNAL. Retry sadece idempotent işlemlerde.

## Performans
Varsayılan remote fetch kullanıcı opt-in: 15 dk, jitter, 3 paralel; arka plan fetch asla pull/push değil. Yerel statü seçili/sabit projelerde watcher debounce ~500 ms + manuel refresh. Büyük tarama depth 4, izinli kök, exclude .git,node_modules,target,dist,build,.venv; symlink/junction takip etme; cancel ve sayfalama. UI list virtualization >100. 500 projede p95 filtre <150 ms hedef; ölçüm cihazı raporla. Log rotation, bounded subprocess output, API pagination/ETag/rate backoff. Offline cache taze diye gösterilmez.

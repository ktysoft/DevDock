# Veri modeli ve migration sözleşmesi
SQLite local app data; gerçek proje kaynakları DB dışında. foreign_keys ON, WAL uygun yerel diskte, busy_timeout; transaction ve indeksler. Kullanıcı verisinde destructive migration yok. Secret yok. Aşağıdaki model kavramsaldır; P0/P1 gerçek migration ve constraint testleri üretir.

| Tablo | Alanlar / ilişkiler |
|---|---|
| projects | id UUID PK, name, description, workspace_id FK, lifecycle, priority, pinned_rank nullable, canonical_path nullable, path_key nullable unique, trust_state, remote_only boolean, default_profile_id nullable, last_opened_at, created_at, updated_at, archived_at, revision |
| workspaces | id, name, icon, color, sort_order, builtin |
| categories | id, name, icon, color, sort_order, builtin |
| project_categories | project_id,category_id composite PK |
| tags / project_tags | id,name_normalized unique; join composite PK |
| accounts | id, provider, host, provider_user_id, login, label, auth_kind, credential_ref opaque, verified_at, state; unique(host,provider_user_id) when known |
| remotes | id,project_id,name,fetch_url_redacted,push_url_redacted,host,owner,repo,provider_repo_id,account_id,transport,verification_state; unique(project_id,name) |
| git_snapshots | project_id PK, branch,head,upstream,ahead nullable,behind nullable,dirty,unmerged,detached,operation_state,last_commit_json,last_local_check,last_fetch_success,last_fetch_attempt,remote_freshness,revision |
| tools | id,kind,display_name,executable_path,version,launch_adapter,discovery_state |
| profiles / profile_steps | id,project_id nullable,name,version; step id,profile_id,position,kind,config_json,requires_confirmation,timeout_ms, failure_policy |
| notes / tasks | id,project_id,body/title,state,priority,due_at,created_at,updated_at,revision |
| sessions | id,project_id,tool_id,external_session_id nullable,started_at,last_seen_at,ended_at,summary,source,tracking_mode |
| project_links / attachments | id,project_id,label,url or local_path,kind; no automatic remote upload |
| operations | id,project_id nullable,kind,state,started_at,ended_at,error_code,redacted_summary |
| services | id,project_id,profile_step_id,pid,process_identity,port,status,started_at; no stale PID trust |
| clients | id,name,contact,notes |
| engagements | id,project_id unique,client_id,amount_minor,currency,started_on,due_on,delivered_on,maintenance_until,revision |
| payments | id,engagement_id,amount_minor,currency,paid_on,note |
| renewals / revisions | id,project_id,kind,label,due_on,status; revisions description,status,requested_at |
| time_entries | id,project_id,start_at,end_at,active_seconds,source,note |
| saved_filters / settings | id,name,validated_filter_json; key,value_json |

Rules: project removal cascade yalnız DevDock kayıtlarına (önce bağlı iş/ödemeler için onay); müşteri kaydı referanslıysa restrict. Credentials OS vault'tan ayrı onayla silinir. path_key Windows canonical identity; case-sensitive volume ve junction ayrımı test; taşınan yol yeniden bağlanır. Remote URL'de secret query/userinfo temizlenir, owner/repo kimliği URL'den doğrulanır. Aynı repo farklı worktree ayrı kayıt, repo ID tek başına unique değil. Remote-only kayıt için host/provider_repo_id ve yerel bağlantı eşleştirmesi. Currency ISO 4217, integer minor units, para toplamı aynı para biriminde; negatif ödeme/iadeye özel açık işlem. Domain tarihleri date-only; UTC event timestamps. Index workspace/lifecycle/pinned/last_opened, tags, remote account, tasks due, operations time, payments engagement.

Backup: versioned JSON manifest + SQLite tutarlı online backup veya checkpoint sonrası güvenli kopya; credential ve .env yok. Import validate schema/size, dry-run, dedup, conflict choice; path trust reset; profil komutları tekrar onay; transaction rollback. Export müşteri verisi içeriyorsa uyar. Migration öncesi snapshot; başarısız migration rollback ve read-only recovery.

# ADR ve risk günlüğü
| ID | Karar | Neden | Durum |
|---|---|---|---|
| ADR-001 | Windows-first Tauri 2/Rust/React, local-first | Hafif masaüstü ve native entegrasyon | Önerilen |
| ADR-002 | CLI ürünü yok, CLI araçlarını launcher ile aç | Kullanıcı tercihi | Kabul |
| ADR-003 | Proje türü ve çalışma alanı ayrı | Çok eksenli filtre | Kabul |
| ADR-004 | Fetch + verified OID ff-only merge | Veri kaybı ve re-fetch riskini azalt | Önerilen |
| ADR-005 | Per-account auth, no global switch | Çoklu hesap izolasyonu | Önerilen; P2 test |
| ADR-006 | MVP P0–P4, v1 P5–P7, P8 ayrı | Hızlı erişim çekirdeğini koru | Önerilen |
| ADR-007 | PinQuick birebir kopya değil | Kaynak yok | Varsayım |
| ADR-008 | SQLite Rust-owned, vault refs only | Tek yazıcı ve güvenlik | Önerilen |
| ADR-009 | Ürün lisansı MIT | Kullanıcı kararı (2026-12-17) | Kabul |

| Risk | Etki | Azaltım |
|---|---|---|
| Yanlış GitHub hesabı | kritik | identity verify + account-scoped transport + test |
| Untrusted repo config veya launcher | kritik | trust gate, allowlist, no raw shell |
| Harici Git yarışları | yüksek | lock + recheck + Git native locks; residual |
| Windows CLI wrapper/quoting | yüksek | adapter and real Windows tests |
| AI resume sürüm farkı | orta | capability probe, fallback |
| Çok fazla özellik | yüksek | phase gate, P8 deferred |
| Signed update altyapısı eksik | yüksek | disable until real keys/endpoints |
| Local DB müşteri verisi | yüksek | ACL, export warning, no telemetry |

Yeni ADR: tarih, context, alternatifler, karar, sonuçlar, test ve onay durumu.

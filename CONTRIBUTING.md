# Katkı rehberi

## Temel kurallar
- Kalıcı proje kuralları [`CLAUDE.md`](CLAUDE.md) dosyasındadır; insan geliştiriciler ve tüm kodlama ajanları için geçerlidir ([`AGENTS.md`](AGENTS.md)).
- İletişim ve dokümanlar Türkçe; kod, tip ve dosya adları İngilizce.
- Çalışmaya başlamadan [`planning/STATUS.md`](planning/STATUS.md) ve ilgili gereksinimleri ([`planning/REQUIREMENTS.csv`](planning/REQUIREMENTS.csv)) oku. Yalnız onaylı aktif aşama üzerinde çalış.

## İş akışı
1. `main` dalından bir dal aç: `feat/…`, `fix/…`, `docs/…`, `chore/…`.
2. Küçük, uygulanabilir dilimlerle ilerle: önce test veya kabul senaryosu, sonra kod, sonra gerçek doğrulama.
3. Gereksinim durumlarını (`planned`, `in_progress`, `implemented`, `verified`, `blocked`, `deferred`) kanıtla güncelle. Çalıştırılmamış testi geçmiş gösterme.
4. Mimari veya güvenlik kararlarını [`planning/DECISIONS.md`](planning/DECISIONS.md) içine ADR olarak yaz.
5. Pull request aç ve şablonu doldur.

## Commit mesajları
[Conventional Commits](https://www.conventionalcommits.org/tr/v1.0.0/) önerilir:
```
feat(git): fast-forward-only güncelleme
fix(launcher): boşluklu yollarda argv kaçışı
docs: P0 kurulum komutları
```

## Kalite kapıları (P0 sonrası)
Lint, tip kontrolü, birim/entegrasyon testleri, `cargo fmt`, `cargo clippy`, `cargo test` ve Windows build geçmeden PR birleştirilmez. Plan dosyalarını değiştirdiysen:
```powershell
python scripts/validate_plan.py
```

## Yapılmaması gerekenler
- Token, parola, `.env` veya özel anahtar commit etme.
- Global Git yapılandırmasını veya `gh auth switch` kullanan kod ekleme.
- Force push, `reset --hard`, `git clean` gibi geri alınamaz işlemleri otomatikleştirme.

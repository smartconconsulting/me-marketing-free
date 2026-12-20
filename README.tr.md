![ME Marketing · Smartcon Free sürümü](assets/banner.svg)

# ME Marketing Free

**Sözü kısaltın. Daha iyi pazarlama kararları alın.**\
v1.1.0-dev · [MIT lisansı](LICENSE) · [English](README.md)

Yapay zekâ ajanları için ücretsiz pazarlama ve satış becerisi. **15 ilke, 6 iş akışı ve 6 örnek** ile teklifinizi netleştirin, B2B ve uluslararası satış mesajları yazın, dönüşüm oranlarını hesaplayın.

**Kurulum** · Node.js ve npm ile hedef proje klasöründe çalıştırın. Proje düzeyinde kurulumu seçin.

```sh
npx skills add smartconconsulting/me-marketing-free --skill me-marketing-free -a codex
```

**Hızlı başlangıç** · Yeni bir Codex oturumunda beceriyi adıyla çağırın.

> $me-marketing-free Bir müşteri atölye ücretini yüksek buldu. 450 sterline canlı oturum ve çalışma kitabı dahil. İndirim önermeden iki cümlelik yanıt yaz.

**Önce**\
Kaliteli hizmeti en iyi fiyatla sunuyoruz.

**Sonra**\
450 sterline canlı atölye ve ekibinizin sonrasında kullanabileceği çalışma kitabı dahil. Sizin için öncelikli konu bütçe mi, yoksa atölyenin ihtiyacınızı karşılayıp karşılamayacağı mı?

Örnekler kurgusaldır. Kısa mesaj veya ayrıntılı karar önerisi isteyebilirsiniz. Türkçe, Britanya İngilizcesi ve istek üzerine İngilizce karakterlerle Türkçe desteklenir.

## Ana sayfada ne değişir?

| Önce | Sonra |
| --- | --- |
| Her ihtiyaca uygun ekipman çözümleri | Hafta sonu toplu yemek siparişleri için ek fırın kiralayın. |

## Altı iş akışı

| İhtiyaç | Örnek |
| --- | --- |
| Konumlandırma ve değer önerisi | [Ana sayfa başlığı](examples/positioning.md) |
| Satış yazışmaları | [İlk temas ve takip](examples/sales-outreach.md) |
| Teklif ve fiyat | [Fiyat itirazı](examples/pricing-objections.md) |
| Uluslararası satış | [Distribütör seçimi](examples/international-sales.md) |
| Müşteri yolculuğu | [Rezervasyon sayfası](examples/landing-page-review.md) |
| Ölçüm | [Satış hunisi](examples/funnel-analysis.md) |

[15 temel ilke](skills/me-marketing-free/references/principles.md), alıcının neye karar vereceğine ve hangi bilginin eksik olduğuna odaklanır. Bağlantılı rehberler İngilizcedir.

## Alıcı ilk neyi görmeli?

[Pre-Suasion rehberi](skills/me-marketing-free/references/attention.md), bir özelliği nasıl sunacağınızı ve ziyaretçinin onu kendi başına bulup bulamadığını nasıl sınayacağınızı anlatır. Bir öğretmene tanıtım yaparken buluşma yerini programda gösterebilirsiniz. Bulunabilirliği sınarken önce ana sayfayı açın ve sınıfın nerede buluşacağını sorun. Tanıtımı testten sonra yapın.

> $me-marketing-free Müzenin atölye sayfasında bilgilerin sırasını hâlâ değiştirebiliyoruz. Bir öğretmenden bu konuda tek bir öneri isteyen kısa bir e-posta yaz.

## Son tarihi ne zaman söylemeli?

Robert Cialdini’nin *Influence* kitabından uyarlanan [altı ikna ilkesi](skills/me-marketing-free/references/persuasion.md), satış görüşmesinde hangi bilgiyi paylaşacağınıza karar vermenize yardımcı olur. Alıcı örneği beğenip fiyat sorduysa ve cuma günü yalnızca önizleme bağlantısı kapanıyorsa şu yanıt yeterli olabilir.

> 80 adet basılı davetiyenin kargo dahil toplam fiyatı 120 sterlin.

Şimdi üretim takviminin teslimatı etkilediği bir örnek deneyin.

> $me-marketing-free Müşteri 80 davetiye için fiyat soruyor. Kargo dahil toplam 120 sterlin. Cuma gününe kadar onaylarsa pazartesi kargoya verebiliyoruz. İki cümlelik yanıt yaz.

## Dönüşüm hesabı

Kaynak kodu indirdiğiniz klasörde Python 3 ile çalıştırın. Proje kurulumu yaptıysanız komuttaki `skills/` yerine `.agents/skills/` kullanın.

```sh
python3 skills/me-marketing-free/scripts/funnel.py aday=100 yanıt=12 görüşme=5 satış=2
```

Aşama oranları %12, %41,67 ve %40. Başlangıçtaki 100 adaydan ikisi satın aldı. JSON çıktısında aşama kayıpları ve %95 Wilson aralıkları bulunur. Beş görüşme, satış yönteminin etkisini kesinleştirmeye yetmez.

## Uyumluluk ve gizlilik

Codex ve Skills CLI için yerel proje kurulumu kullanın. Claude Code, Cursor ve diğer ortamlarda çalışma henüz doğrulanmadı. Codex CLI 0.179.0 ile yapılan bir yerel denemede 10 pazarlama isteğinin 4’ünde beceri otomatik seçilmedi. Yeni oturuma `$me-marketing-free` ile başlayın.

İsimleri ve özel yazışmaları paylaşmayın. Beceri kendi başına veri göndermez. Kullandığınız araçların veri politikalarını inceleyin. Öneriler ticari sonuç garantisi vermez. Teklif şartlarını ve izinleri göndermeden önce doğrulayın.

[Kurulum ve kaldırma](docs/installation.md) · [Kullanım](docs/usage.md) · [SSS](docs/faq.md) · [Geri bildirim](CONTRIBUTING.md) · [Güvenlik](SECURITY.md) · [Sürüm notları](CHANGELOG.md)

**Mert Ergörün, MCIM** tarafından hazırlandı · Smartcon. [MIT lisansı](LICENSE) ile yayımlanmıştır. Copyright (c) 2026 Mert Ergörün.

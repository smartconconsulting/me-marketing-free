![ME Marketing · Smartcon Free sürümü](assets/banner.svg)

# ME Marketing

**Sözü kısaltın. Daha iyi pazarlama kararları alın.**\
Free · 1.0.0-rc.1 · [English](README.md)

Girişimciler, bağımsız çalışanlar ve satış ekipleri için pazarlama ve satış becerisi. Bir müşteriye ne yazacağınızı, teklifin hangi kısmını açıklayacağınızı veya satış sürecinde neyi deneyeceğinizi belirlemenize yardımcı olur.

## Yerel kurulum

Node.js ve Skills CLI ile açtığınız paket klasöründe çalıştırın. Kurulum yalnızca bu projeyi kapsar.

```sh
npx skills add . --skill me-marketing-free -a codex
```

Yeni bir Codex oturumunda deneyin.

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

## Dönüşüm hesabı

Python 3 ile ek paket kurmadan çalışır.

```sh
python3 skills/me-marketing-free/scripts/funnel.py aday=100 yanıt=12 görüşme=5 satış=2
```

Aşama oranları %12, %41,67 ve %40. Başlangıçtaki 100 adaydan ikisi satın aldı. JSON çıktısında aşama kayıpları ve %95 Wilson aralıkları bulunur. Beş görüşme, satış yönteminin etkisini kesinleştirmeye yetmez.

## Uyumluluk ve gizlilik

Codex ve Skills CLI için yerel proje kurulumu kullanın. GitHub’dan kurulum yayını bekliyor. Claude Code, Cursor ve diğer ortamlarda çalışma henüz doğrulanmadı. Otomatik seçim bağlama göre değişebilir.

İsimleri ve özel yazışmaları paylaşmayın. Beceri kendi başına veri göndermez. Kullandığınız araçların veri politikalarını inceleyin. Öneriler ticari sonuç garantisi vermez. Teklif şartlarını ve izinleri göndermeden önce doğrulayın.

[Kurulum ve kaldırma](docs/installation.md) · [Kullanım](docs/usage.md) · [SSS](docs/faq.md) · [Geri bildirim](CONTRIBUTING.md) · [Güvenlik](SECURITY.md) · [Sürüm notları](CHANGELOG.md)

**Mert Ergörün, MCIM** tarafından hazırlandı · Smartcon. Bu yerel sürüm inceleme aşamasındadır. Yayın ve lisans kararı bekleniyor.

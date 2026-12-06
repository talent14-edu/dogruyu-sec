# Doğruyu Seç · AI-LA oyun motoru

Oyuncu ızgaradaki kartlardan konuya uyanları seçip çantaya atar, uymayanlardan kaçar.
Her derse uyarlanır: içerik (başlık, çanta etiketi, kartlar) AI-LA kurum aracının ürettiği
küçük bir JSON'dan gelir; kod ve görseller bu repoda kalır.

Canlı: https://talent14-edu.github.io/dogruyu-sec/ (veri yoksa varsayılan deprem çantası seti)

## Kurum aracının ürettiği sayfa

```html
<!doctype html><html lang="tr"><meta charset="utf-8">
<script type="application/json" id="oyun">
{"baslik":"Memelileri Seç!","etiket":"MEMELİ",
 "dogru":[{"e":"🐄","t":"İnek"},{"e":"🐬","t":"Yunus"}],
 "yanlis":[{"e":"🦅","t":"Kartal"},{"e":"🐍","t":"Yılan"}]}
</script>
<script src="https://talent14-edu.github.io/dogruyu-sec/boot.js"></script></html>
```

| alan | kural |
|---|---|
| `baslik` | yönerge, ≤ 24 karakter |
| `etiket` | çantanın üstünde, ≤ 8 karakter |
| `dogru` / `yanlis` | 12 / 8 öğe, her biri `{"e": emoji, "t": ≤ 14 karakter}` |
| opsiyonel | `kural`, `yanlis_mesaj`, `hedef` (20), `sure` (60) |

`boot.js` bu klasördeki `index.html`'i çeker, `<base>` ve `window.OYUN_VERISI` ekleyip sayfanın yerine yazar.
`zemin.jpg`, AFAD çantası oyununun arka planından yazılar silinerek üretildi (`temizle_afad.py`).

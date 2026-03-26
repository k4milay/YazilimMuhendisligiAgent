# MCP Student Sandbox

Bu depo, hata analizi, kod iyileştirme ve güvenlik farkındalığı gibi yazılım geliştirme pratiklerini öğretmek için hazırlanmış küçük Python örneklerinden oluşur.

## Proje Amacı

Proje; kısa ama öğretici modüller üzerinden aşağıdaki becerileri geliştirmeyi hedefler:

- Hatalı kodu analiz etme ve düzeltme
- Temiz kod ve modüler tasarım yaklaşımı
- Güvenlik zafiyetlerini tanıma (ör. hardcoded secret)
- Basit matematiksel fonksiyonları doğru modelleme

## İncelenen Modül: `mystery_module.py`

### Modülün Amacı

`mystery_module.py`, ikinci dereceden bir denklemin reel köklerini hesaplamak için yazılmıştır.

Matematiksel form:

\[
ax^2 + bx + c = 0
\]

Modüldeki fonksiyon diskriminantı hesaplar:

\[
\Delta = b^2 - 4ac
\]

- Eğer \(\Delta < 0\) ise reel kök yoktur ve `None` döner.
- Eğer \(\Delta \ge 0\) ise iki kökü tuple olarak döner.

## Fonksiyon Referansı

### `fn_x(a, b, c)`

İkinci dereceden denklemin köklerini hesaplar.

**Parametreler**

- `a` (`float` | `int`): İkinci derece katsayısı. `0` olmamalıdır.
- `b` (`float` | `int`): Birinci derece katsayısı.
- `c` (`float` | `int`): Sabit terim.

**Dönüş Değeri**

- `tuple[float, float]`: Reel kökler `(x1, x2)`
- `None`: Reel kök yoksa

**Önemli Notlar**

- Fonksiyon yalnızca reel kökleri ele alır.
- `a = 0` durumunda sıfıra bölme hatası oluşabilir. Üretim kodunda bu durum ayrıca doğrulanmalıdır.

## Kullanım

### 1. Doğrudan import ile

```python
from mystery_module import fn_x

roots = fn_x(1, -3, 2)  # x^2 - 3x + 2 = 0
print(roots)            # (2.0, 1.0)
```

### 2. Reel kök olmayan örnek

```python
from mystery_module import fn_x

roots = fn_x(1, 0, 1)   # x^2 + 1 = 0
print(roots)            # None
```

## Geliştirme Önerileri

Daha güvenli ve üretim dostu bir sürüm için:

- `a == 0` kontrolü ekleyin ve anlamlı bir hata mesajı üretin.
- Parametre tip doğrulaması yapın.
- Fonksiyon adını daha açıklayıcı bir isimle değiştirin (ör. `solve_quadratic`).
- `None` yerine sonuç tipini standardize edin (ör. özel sonuç nesnesi veya hata yönetimi).

## Çalıştırma Ortamı

- Python 3.9+
- Harici bağımlılık yok (yalnızca Python standart kütüphanesi: `math`)

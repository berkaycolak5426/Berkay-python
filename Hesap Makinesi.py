print("=== Ondalıklı Sayı Destekli Hesap Makinesi ===")
print("İşlemler: + (Toplama), - (Çıkarma), * (Çarpma), / (Bölme)")

while True:
    secim = input("\nİşlem seçin (+, -, *, /) veya çıkmak için 'g' yazın: ")

    if secim == 'g':
        print("Hesap makinesi kapatılıyor...")
        break

    if secim in ('+', '-', '*', '/'):
        try:
            # Virgül girilirse otomatik olarak noktaya çevirir (örn: 5,5 -> 5.5)
            girdi1 = input("Birinci sayıyı girin (Örn: 12.5 veya 12,5): ").replace(',', '.')
            girdi2 = input("İkinci sayıyı girin (Örn: 4.2 veya 4,2): ").replace(',', '.')
            
            sayi1 = float(girdi1)
            sayi2 = float(girdi2)
        except ValueError:
            print("Hata: Lütfen geçerli bir sayı girin!")
            continue

        if secim == '+':
            sonuc = sayi1 + sayi2
        elif secim == '-':
            sonuc = sayi1 - sayi2
        elif secim == '*':
            sonuc = sayi1 * sayi2
        elif secim == '/':
            if sayi2 == 0:
                print("Hata: Bir sayı sıfıra bölünemez!")
                continue
            sonuc = sayi1 / sayi2

        # Gereksiz .0 uzantılarını gizler, ondalıklıysa gösterir (Örn: 4.0 -> 4, 4.5 -> 4.5)
        print(f"Sonuç: {sayi1:g} {secim} {sayi2:g} = {sonuc:g}")
    else:
        print("Geçersiz işlem seçimi! Lütfen tekrar deneyin.")

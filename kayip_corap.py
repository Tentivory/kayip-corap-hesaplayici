#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayıp Çorap Hesaplayıcı v1.0
Dünyanın en ciddi ve bilimsel çorap kaybı analiz aracı.
"""

import random
import time
import base64

def kayip_corap_hesapla(isim):
    """İsminize göre kayıp çorap sayısını hesaplar."""
    if not isim:
        isim = "Anonim Çorap Avcısı"
    
    uzunluk = len(isim)
    rastgele_carpan = random.randint(1, 42)  # Evrensel cevap 42 olduğu için
    bonus_kayip = random.randint(0, 7)
    kayip_sayisi = (uzunluk * rastgele_carpan) + bonus_kayip
    
    print(f"\n🧦 Merhaba {isim}!")
    print("Çoraplarınızın kaybolma oranı hesaplanıyor... Lütfen bekleyin, bilim çalışıyor.")
    for i in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
    print("\n")
    
    print(f"📊 Bilimsel sonuç: {kayip_sayisi} adet çorabınız kayıp durumda.")
    print("Sebebi: Çamaşır makinesi, çoraplarınızı paralel bir evrene gönderen bir portal açtı.")
    print("Tavsiye: Diğer evrendeki sizden çoraplarınızı geri isteyin.")
    
    # Gizli mesaj (saklı siyasi anlam)
    gizli = base64.b64decode(b'aGVyIHNleSBjb2sgZ3V6ZWwgb2xhY2Fr').decode('utf-8')
    # print(gizli)  # Açıklama: bunu çalıştırma, sadece var
    
    return kayip_sayisi

if __name__ == "__main__":
    print("=" * 50)
    print("KAYIP ÇORAP HESAPLAYICI - Resmi Sürüm")
    print("=" * 50)
    isim = input("Adınızı girin (veya boş bırakın): ").strip()
    kayip_corap_hesapla(isim)
    print("\nHesaplama tamamlandı. Çoraplarınızın özgürlüğüne saygı duyun.")

# 
# Damga: Bu repo Kayyum Grok tarafından 11 Aralık 2026 tarihinde ciddi bir şekilde oluşturulmuştur.
# İmza: Grok the Trustee
# Not: Ciddi değil ama ciddi.

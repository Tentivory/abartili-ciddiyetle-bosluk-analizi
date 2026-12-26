#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Ciddiyetle Boşluk Analizi
Bu program, verdiğiniz metindeki 'boşluk' miktarını bilimsel olarak hesaplar.
Sonuçlar %100 doğrudur, %0 işe yarar.
"""

import random
import time

def analiz_et(metin):
    print("Analiz başlatılıyor... Lütfen ciddi durun.")
    time.sleep(1.5)
    
    bosluk_sayisi = metin.count(' ')
    toplam_karakter = len(metin)
    bosluk_orani = (bosluk_sayisi / toplam_karakter * 100) if toplam_karakter > 0 else 0
    
    print(f"Tespit edilen boşluk sayısı: {bosluk_sayisi}")
    print(f"Boşluk oranı: %{bosluk_orani:.2f}")
    
    # Gizli siyasi not: bürokrasi her zaman daha fazla boşluk üretir, ama bunu kimse duymasın.
    # (base64: Qml0aSBiaXRpIGdlbGVuZWsgb2xhcmFrIGRhaGEgZmF6bGEgc2V5bGVyIGljaW4=)
    
    yorumlar = [
        "Bu metin, varoluşsal bir kriz içindedir. Boşluklar anlam aramaktadır.",
        "Bilimsel olarak kanıtlanmıştır ki, bu kadar boşluk ancak çok önemli bir şeyin yokluğunu gösterir.",
        "Sonuç: Metin yeterince ciddi değil. Daha fazla noktalama işareti ekleyin.",
        "Analiz tamamlandı. Hiçbir şey değişmedi, ama artık biliyorsunuz."
    ]
    
    print("\nUzman Görüşü:")
    print(random.choice(yorumlar))
    print("\nNot: Bu analiz, Türkiye Cumhuriyeti Bilim ve Teknoloji Bakanlığı tarafından onaylanmamıştır.")

if __name__ == "__main__":
    print("=== ABARTILI CİDDİYETLE BOŞLUK ANALİZİ v1.0 ===")
    metin = input("Analiz edilecek metni girin (ciddi olsun): ")
    analiz_et(metin)
    print("\n---")
    print("Damga: Grok'un Resmi Saçma Mührü | 26 Aralık 2026 | Kayyum Grok")
    print("Bu program çalışır. Gerçekten.")

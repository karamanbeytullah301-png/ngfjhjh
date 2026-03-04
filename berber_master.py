import tkinter as tk
from tkinter import ttk
import random
import json
import os

kayit_dosya = "berber_master_kayit.json"

# Varsayılan veri
veri = {
    "puan": 0,
    "para": 0,
    "seviye": 1,
    "combo": 0,
    "makas_seviye": 1,
    "yuksek_skor": 0
}

if os.path.exists(kayit_dosya):
    with open(kayit_dosya, "r") as f:
        veri = json.load(f)

puan = veri["puan"]
para = veri["para"]
seviye = veri["seviye"]
combo = veri["combo"]
makas_seviye = veri["makas_seviye"]
yuksek_skor = veri["yuksek_skor"]

sac_modelleri = ["Fade", "Buzz Cut", "Pompadour", "Undercut", "Mohawk"]
sakal_modelleri = ["Clean", "Short Beard", "Long Beard"]

musteri_sac = ""
musteri_sakal = ""
sabir = 100
vip = False
kalite = 0

pencere = tk.Tk()
pencere.title("💈 BERBER MASTER EDITION 💈")
pencere.geometry("800x700")
pencere.configure(bg="#111111")

def kaydet():
    global yuksek_skor
    if puan > yuksek_skor:
        yuksek_skor = puan
    veri.update({
        "puan": puan,
        "para": para,
        "seviye": seviye,
        "combo": combo,
        "makas_seviye": makas_seviye,
        "yuksek_skor": yuksek_skor
    })
    with open(kayit_dosya, "w") as f:
        json.dump(veri, f)
    sonuc_label.config(text="💾 Kaydedildi!", fg="cyan")
    guncelle()

def yeni_musteri():
    global musteri_sac, musteri_sakal, sabir, vip
    musteri_sac = random.choice(sac_modelleri)
    musteri_sakal = random.choice(sakal_modelleri)
    sabir = 100
    vip = random.randint(1,4) == 2
    
    vip_text = "👑 VIP MÜŞTERİ\n" if vip else ""
    musteri_label.config(
        text=f"{vip_text}Saç: {musteri_sac}\nSakal: {musteri_sakal}",
        fg="gold" if vip else "white"
    )
    sabir_bar["value"] = sabir

def tiras_yap():
    global puan, para, combo, seviye, kalite
    
    secilen_sac = sac_var.get()
    secilen_sakal = sakal_var.get()
    
    kalite = 0
    if secilen_sac == musteri_sac:
        kalite += 50
    if secilen_sakal == musteri_sakal:
        kalite += 50
    
    kalite += (makas_seviye - 1) * 10
    if kalite > 100:
        kalite = 100

    if kalite == 100:
        combo += 1
        kazanc = 50 + combo * 10
        if vip:
            kazanc *= 2
        puan += 30
        para += kazanc
        sonuc_label.config(text=f"🔥 %100! +{kazanc} TL | Combo x{combo}", fg="lime")
    elif kalite >= 60:
        combo = 0
        puan += 10
        para += 15
        sonuc_label.config(text="🙂 İyi kesim", fg="orange")
    else:
        combo = 0
        puan -= 15
        para -= 10
        sonuc_label.config(text="❌ Kötü kesim!", fg="red")
    
    if puan >= seviye * 250:
        seviye += 1
    
    guncelle()
    yeni_musteri()

def makas_yukselt():
    global para, makas_seviye
    maliyet = makas_seviye * 150
    if para >= maliyet:
        para -= maliyet
        makas_seviye += 1
        sonuc_label.config(text="✂️ Makas Yükseldi!", fg="cyan")
    else:
        sonuc_label.config(text="Yetersiz Para!", fg="red")
    guncelle()

def sabir_azalt():
    global sabir
    sabir -= random.randint(1,3)
    sabir_bar["value"] = sabir
    if sabir <= 0:
        sonuc_label.config(text="😡 Müşteri gitti!", fg="red")
        yeni_musteri()
    pencere.after(1000, sabir_azalt)

def cikis():
    kaydet()
    pencere.destroy()

def guncelle():
    puan_label.config(text=f"Puan: {puan}")
    para_label.config(text=f"Para: {para} TL")
    seviye_label.config(text=f"Seviye: {seviye}")
    kalite_label.config(text=f"Kalite: %{kalite}")
    makas_label.config(text=f"Makas Seviye: {makas_seviye}")
    skor_label.config(text=f"🏆 Yüksek Skor: {yuksek_skor}")

# UI
baslik = tk.Label(pencere, text="💈 BERBER MASTER EDITION 💈",
                  font=("Arial", 24), bg="#111111", fg="white")
baslik.pack(pady=15)

puan_label = tk.Label(pencere, bg="#111111", fg="white")
puan_label.pack()

para_label = tk.Label(pencere, bg="#111111", fg="white")
para_label.pack()

seviye_label = tk.Label(pencere, bg="#111111", fg="white")
seviye_label.pack()

kalite_label = tk.Label(pencere, bg="#111111", fg="white")
kalite_label.pack()

makas_label = tk.Label(pencere, bg="#111111", fg="white")
makas_label.pack()

skor_label = tk.Label(pencere, bg="#111111", fg="gold")
skor_label.pack(pady=5)

musteri_label = tk.Label(pencere, font=("Arial", 16),
                         bg="#111111", fg="white")
musteri_label.pack(pady=10)

sabir_bar = ttk.Progressbar(pencere, length=350, maximum=100)
sabir_bar.pack()

sonuc_label = tk.Label(pencere, bg="#111111", fg="white")
sonuc_label.pack(pady=10)

sac_var = tk.StringVar()
sakal_var = tk.StringVar()

tk.Label(pencere, text="Saç Seç", bg="#111111", fg="white").pack()
tk.OptionMenu(pencere, sac_var, *sac_modelleri).pack()

tk.Label(pencere, text="Sakal Seç", bg="#111111", fg="white").pack()
tk.OptionMenu(pencere, sakal_var, *sakal_modelleri).pack()

tk.Button(pencere, text="✂️ TIRAŞ YAP", command=tiras_yap).pack(pady=5)
tk.Button(pencere, text="🏪 Makas Yükselt", command=makas_yukselt).pack(pady=5)
tk.Button(pencere, text="💾 Kaydet", command=kaydet).pack(pady=5)
tk.Button(pencere, text="🚪 Çıkış", command=cikis).pack(pady=5)

yeni_musteri()
sabir_azalt()
guncelle()

pencere.mainloop()

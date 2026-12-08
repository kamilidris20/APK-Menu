"""
app_satu_file.py
================
Sistem Rekomendasi Makanan Sehat Personal (Diet, Jaga BB, & Naikkan BB).
Siap pakai untuk pengguna umum (mobile-friendly) + mode penelitian tersembunyi.

Menjalankan:   streamlit run app_satu_file.py
Pustaka:       pip install streamlit pandas
"""

import calendar
import csv
import html
import json
import math
import os
from datetime import date, datetime, timedelta, timezone

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Menu Sehat Personal",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ===========================================================================
# BAGIAN 1. DATA MENU
# ===========================================================================

FOLDER = os.path.dirname(os.path.abspath(__file__))
MENU_BAWAAN = [
    {'nama': 'Bubur ayam tanpa kerupuk', 'waktu': ['sarapan'], 'kkal': 280, 'protein': 14, 'lemak': 8, 'karbo': 38, 'serat': 1.5, 'natrium': 650, 'gula': 2, 'harga': 12, 'rasa': ['gurih'], 'bahan': ['ayam'], 'alergen': []},
    {'nama': 'Telur rebus, roti gandum, pisang', 'waktu': ['sarapan'], 'kkal': 330, 'protein': 16, 'lemak': 11, 'karbo': 42, 'serat': 5.0, 'natrium': 320, 'gula': 9, 'harga': 15, 'rasa': ['gurih', 'manis'], 'bahan': ['telur', 'buah'], 'alergen': ['telur']},
    {'nama': 'Oatmeal susu dan pisang', 'waktu': ['sarapan'], 'kkal': 300, 'protein': 11, 'lemak': 6, 'karbo': 52, 'serat': 6.0, 'natrium': 120, 'gula': 14, 'harga': 14, 'rasa': ['manis'], 'bahan': ['buah'], 'alergen': ['susu']},
    {'nama': 'Nasi merah, telur dadar sayur', 'waktu': ['sarapan', 'siang', 'malam'], 'kkal': 380, 'protein': 15, 'lemak': 14, 'karbo': 47, 'serat': 4.0, 'natrium': 380, 'gula': 3, 'harga': 15, 'rasa': ['gurih'], 'bahan': ['telur', 'sayur'], 'alergen': ['telur']},
    {'nama': 'Orek tahu tempe, nasi merah', 'waktu': ['sarapan', 'siang', 'malam'], 'kkal': 360, 'protein': 16, 'lemak': 11, 'karbo': 50, 'serat': 6.0, 'natrium': 360, 'gula': 4, 'harga': 13, 'rasa': ['gurih'], 'bahan': ['tempe', 'tahu'], 'alergen': []},
    {'nama': 'Pepaya dan yogurt plain', 'waktu': ['sarapan'], 'kkal': 190, 'protein': 7, 'lemak': 4, 'karbo': 32, 'serat': 4.0, 'natrium': 80, 'gula': 20, 'harga': 18, 'rasa': ['manis', 'segar'], 'bahan': ['buah'], 'alergen': ['susu']},
    {'nama': 'Ikan bakar, tumis kangkung, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 450, 'protein': 30, 'lemak': 12, 'karbo': 52, 'serat': 6.0, 'natrium': 480, 'gula': 3, 'harga': 28, 'rasa': ['gurih', 'pedas'], 'bahan': ['ikan', 'sayur'], 'alergen': ['seafood']},
    {'nama': 'Ayam panggang, lalapan, nasi putih', 'waktu': ['siang', 'malam'], 'kkal': 480, 'protein': 32, 'lemak': 13, 'karbo': 56, 'serat': 4.0, 'natrium': 520, 'gula': 3, 'harga': 27, 'rasa': ['gurih', 'pedas'], 'bahan': ['ayam', 'sayur'], 'alergen': []},
    {'nama': 'Gado-gado saus kacang tipis', 'waktu': ['siang', 'malam'], 'kkal': 380, 'protein': 15, 'lemak': 18, 'karbo': 40, 'serat': 9.0, 'natrium': 550, 'gula': 8, 'harga': 20, 'rasa': ['gurih', 'manis'], 'bahan': ['sayur', 'tahu', 'telur'], 'alergen': ['kacang', 'telur']},
    {'nama': 'Pepes ikan, sayur bening, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 420, 'protein': 28, 'lemak': 10, 'karbo': 50, 'serat': 6.0, 'natrium': 430, 'gula': 3, 'harga': 26, 'rasa': ['gurih', 'pedas'], 'bahan': ['ikan', 'sayur'], 'alergen': ['seafood']},
    {'nama': 'Soto ayam bening dan nasi', 'waktu': ['siang', 'malam'], 'kkal': 400, 'protein': 24, 'lemak': 9, 'karbo': 55, 'serat': 3.0, 'natrium': 900, 'gula': 2, 'harga': 22, 'rasa': ['gurih', 'segar'], 'bahan': ['ayam'], 'alergen': []},
    {'nama': 'Tumis tahu tempe sayur, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 410, 'protein': 20, 'lemak': 13, 'karbo': 55, 'serat': 8.0, 'natrium': 420, 'gula': 3, 'harga': 16, 'rasa': ['gurih'], 'bahan': ['tempe', 'tahu', 'sayur'], 'alergen': []},
    {'nama': 'Sup sayur ayam dan nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 380, 'protein': 25, 'lemak': 8, 'karbo': 50, 'serat': 6.0, 'natrium': 500, 'gula': 3, 'harga': 20, 'rasa': ['gurih', 'segar'], 'bahan': ['ayam', 'sayur'], 'alergen': []},
    {'nama': 'Udang tumis brokoli, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 400, 'protein': 27, 'lemak': 9, 'karbo': 49, 'serat': 6.0, 'natrium': 470, 'gula': 3, 'harga': 35, 'rasa': ['gurih'], 'bahan': ['udang', 'sayur'], 'alergen': ['seafood']},
    {'nama': 'Pecel sayur tanpa gorengan', 'waktu': ['siang', 'malam'], 'kkal': 340, 'protein': 13, 'lemak': 15, 'karbo': 38, 'serat': 9.0, 'natrium': 480, 'gula': 7, 'harga': 15, 'rasa': ['gurih', 'pedas', 'manis'], 'bahan': ['sayur'], 'alergen': ['kacang']},
    {'nama': 'Tumis daging sapi sayur, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 460, 'protein': 28, 'lemak': 15, 'karbo': 52, 'serat': 5.0, 'natrium': 520, 'gula': 3, 'harga': 32, 'rasa': ['gurih'], 'bahan': ['daging', 'sayur'], 'alergen': []},
    {'nama': 'Nasi goreng ayam', 'waktu': ['siang', 'malam'], 'kkal': 520, 'protein': 14, 'lemak': 20, 'karbo': 70, 'serat': 3.0, 'natrium': 1000, 'gula': 5, 'harga': 22, 'rasa': ['gurih', 'pedas'], 'bahan': ['ayam', 'telur', 'gorengan'], 'alergen': ['telur']},
    {'nama': 'Mie ayam', 'waktu': ['siang', 'malam'], 'kkal': 480, 'protein': 18, 'lemak': 16, 'karbo': 66, 'serat': 3.0, 'natrium': 1200, 'gula': 5, 'harga': 20, 'rasa': ['gurih'], 'bahan': ['ayam'], 'alergen': []},
    {'nama': 'Rendang dan nasi putih', 'waktu': ['siang', 'malam'], 'kkal': 600, 'protein': 25, 'lemak': 28, 'karbo': 60, 'serat': 2.0, 'natrium': 900, 'gula': 3, 'harga': 38, 'rasa': ['gurih', 'pedas'], 'bahan': ['daging', 'santan'], 'alergen': []},
    {'nama': 'Pisang rebus', 'waktu': ['selingan'], 'kkal': 110, 'protein': 1, 'lemak': 0, 'karbo': 28, 'serat': 3.0, 'natrium': 2, 'gula': 14, 'harga': 5, 'rasa': ['manis'], 'bahan': ['buah'], 'alergen': []},
    {'nama': 'Kacang rebus segenggam', 'waktu': ['selingan'], 'kkal': 150, 'protein': 7, 'lemak': 6, 'karbo': 18, 'serat': 4.0, 'natrium': 10, 'gula': 2, 'harga': 6, 'rasa': ['gurih'], 'bahan': ['kacang'], 'alergen': ['kacang']},
    {'nama': 'Yogurt plain dan buah', 'waktu': ['selingan'], 'kkal': 150, 'protein': 7, 'lemak': 4, 'karbo': 22, 'serat': 2.0, 'natrium': 70, 'gula': 16, 'harga': 14, 'rasa': ['manis', 'segar'], 'bahan': ['buah'], 'alergen': ['susu']},
    {'nama': 'Ubi rebus', 'waktu': ['selingan'], 'kkal': 140, 'protein': 1, 'lemak': 0, 'karbo': 33, 'serat': 3.0, 'natrium': 15, 'gula': 5, 'harga': 6, 'rasa': ['manis'], 'bahan': ['ubi'], 'alergen': []},
    {'nama': 'Tahu kukus', 'waktu': ['selingan'], 'kkal': 120, 'protein': 12, 'lemak': 7, 'karbo': 3, 'serat': 1.0, 'natrium': 10, 'gula': 0, 'harga': 5, 'rasa': ['gurih'], 'bahan': ['tahu'], 'alergen': []},
    # --- Menu tambahan (nilai gizi contoh perkiraan; ganti dengan data TKPI) ---
    {'nama': 'Singkong rebus dan telur rebus', 'waktu': ['sarapan', 'selingan'], 'kkal': 290, 'protein': 9, 'lemak': 6, 'karbo': 52, 'serat': 4.0, 'natrium': 90, 'gula': 3, 'harga': 9, 'rasa': ['gurih'], 'bahan': ['singkong', 'telur'], 'alergen': ['telur']},
    {'nama': 'Ubi jalar kukus dan tempe panggang', 'waktu': ['sarapan', 'selingan'], 'kkal': 320, 'protein': 14, 'lemak': 8, 'karbo': 50, 'serat': 6.5, 'natrium': 60, 'gula': 9, 'harga': 10, 'rasa': ['gurih', 'manis'], 'bahan': ['ubi', 'tempe'], 'alergen': []},
    {'nama': 'Singkong rebus, ayam suwir, lalapan', 'waktu': ['siang', 'malam'], 'kkal': 430, 'protein': 26, 'lemak': 9, 'karbo': 62, 'serat': 6.0, 'natrium': 460, 'gula': 3, 'harga': 20, 'rasa': ['gurih', 'pedas'], 'bahan': ['singkong', 'ayam', 'sayur'], 'alergen': []},
    {'nama': 'Sayur asem, tempe panggang, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 410, 'protein': 17, 'lemak': 9, 'karbo': 66, 'serat': 9.0, 'natrium': 520, 'gula': 8, 'harga': 15, 'rasa': ['asam', 'segar'], 'bahan': ['sayur', 'tempe'], 'alergen': []},
    {'nama': 'Pepes ikan asam pedas, tumis kangkung, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 430, 'protein': 28, 'lemak': 11, 'karbo': 50, 'serat': 6.0, 'natrium': 520, 'gula': 3, 'harga': 27, 'rasa': ['asam', 'pedas'], 'bahan': ['ikan', 'sayur'], 'alergen': ['seafood']},
    {'nama': 'Ikan asin goreng, sayur bening, nasi putih', 'waktu': ['siang', 'malam'], 'kkal': 520, 'protein': 24, 'lemak': 16, 'karbo': 62, 'serat': 3.0, 'natrium': 1300, 'gula': 2, 'harga': 17, 'rasa': ['asin', 'gurih'], 'bahan': ['ikan', 'ikan asin', 'sayur', 'gorengan'], 'alergen': ['seafood']},
    {'nama': 'Telur asin, sayur bayam bening, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 400, 'protein': 16, 'lemak': 13, 'karbo': 55, 'serat': 5.0, 'natrium': 1100, 'gula': 3, 'harga': 14, 'rasa': ['asin', 'gurih'], 'bahan': ['telur', 'sayur'], 'alergen': ['telur']},
    {'nama': 'Opor ayam santan, sayur, nasi putih', 'waktu': ['siang', 'malam'], 'kkal': 560, 'protein': 28, 'lemak': 24, 'karbo': 58, 'serat': 3.0, 'natrium': 800, 'gula': 4, 'harga': 28, 'rasa': ['gurih'], 'bahan': ['ayam', 'sayur', 'santan'], 'alergen': []},
    {'nama': 'Sayur lodeh santan dan tempe, nasi merah', 'waktu': ['siang', 'malam'], 'kkal': 470, 'protein': 16, 'lemak': 18, 'karbo': 62, 'serat': 7.0, 'natrium': 560, 'gula': 5, 'harga': 14, 'rasa': ['gurih'], 'bahan': ['sayur', 'tempe', 'santan'], 'alergen': []},
    {'nama': 'Rujak buah bumbu asam pedas', 'waktu': ['selingan'], 'kkal': 130, 'protein': 2, 'lemak': 1, 'karbo': 30, 'serat': 5.0, 'natrium': 120, 'gula': 20, 'harga': 10, 'rasa': ['asam', 'pedas', 'segar'], 'bahan': ['buah'], 'alergen': []},
    {'nama': 'Tempe mendoan (2 potong)', 'waktu': ['selingan'], 'kkal': 190, 'protein': 8, 'lemak': 11, 'karbo': 14, 'serat': 2.0, 'natrium': 220, 'gula': 1, 'harga': 6, 'rasa': ['gurih'], 'bahan': ['tempe', 'gorengan'], 'alergen': []},
    {'nama': 'Pisang goreng (2 potong)', 'waktu': ['selingan'], 'kkal': 250, 'protein': 2, 'lemak': 12, 'karbo': 36, 'serat': 2.0, 'natrium': 40, 'gula': 14, 'harga': 6, 'rasa': ['manis'], 'bahan': ['buah', 'gorengan'], 'alergen': []},
    {'nama': 'Susu cokelat dan roti gandum', 'waktu': ['sarapan', 'selingan'], 'kkal': 340, 'protein': 11, 'lemak': 9, 'karbo': 55, 'serat': 2.0, 'natrium': 220, 'gula': 28, 'harga': 14, 'rasa': ['manis'], 'bahan': ['minuman manis'], 'alergen': ['susu']},
    {'nama': 'Jus alpukat susu cokelat dan roti', 'waktu': ['sarapan', 'selingan'], 'kkal': 380, 'protein': 8, 'lemak': 17, 'karbo': 50, 'serat': 6.0, 'natrium': 120, 'gula': 30, 'harga': 16, 'rasa': ['manis'], 'bahan': ['buah', 'minuman manis'], 'alergen': ['susu']},
]

JALUR_MENU = os.path.join(FOLDER, "data", "menu.csv")
KOLOM_ANGKA = ["kkal", "protein", "lemak", "karbo", "serat", "natrium", "gula", "harga"]
KOLOM_LIST = ["waktu", "rasa", "bahan", "alergen"]
WAKTU_SAH = {"sarapan", "siang", "malam", "selingan"}


def _ke_list(sel):
    if pd.isna(sel) or str(sel).strip() == "":
        return []
    return [x.strip() for x in str(sel).split(";") if x.strip()]


def muat_menu(jalur=JALUR_MENU):
    df = pd.read_csv(jalur, encoding="utf-8")
    kurang = [k for k in ["nama"] + KOLOM_ANGKA + KOLOM_LIST if k not in df.columns]
    if kurang:
        raise ValueError(f"Kolom berikut tidak ada di {jalur}: {kurang}")
    for k in KOLOM_ANGKA:
        df[k] = pd.to_numeric(df[k], errors="raise")
    for k in KOLOM_LIST:
        df[k] = df[k].apply(_ke_list)
    menu = df.to_dict(orient="records")
    for m in menu:
        salah = set(m["waktu"]) - WAKTU_SAH
        if salah:
            raise ValueError(f"Waktu makan tidak dikenal pada menu '{m['nama']}': {salah}")
        if m["kkal"] <= 0:
            raise ValueError(f"Kalori harus > 0 pada menu '{m['nama']}'")
    return menu


# ===========================================================================
# BAGIAN 2. LOGIKA INTI
# ===========================================================================
BASE = {"sarapan": 0.25, "siang": 0.35, "malam": 0.30, "selingan": 0.10}

NAMA_WAKTU = {
    "sarapan": "Sarapan",
    "siang": "Makan Siang",
    "malam": "Makan Malam",
    "selingan": "Camilan / Selingan",
}

WARNA_WAKTU = {"sarapan": "#f59e0b", "siang": "#1f6f54", "malam": "#4f6bd8", "selingan": "#e0629a"}

KATEGORI = {
    "laut": ["Ikan & seafood", "#0b6f8a", "#d8eef6"],
    "ayam": ["Ayam", "#a85d00", "#fdebd2"],
    "daging": ["Daging sapi", "#a03b26", "#f9ded5"],
    "telur": ["Telur", "#8a6a00", "#fff1b8"],
    "kedelai": ["Tahu & tempe", "#6b5a1f", "#f1e6c4"],
    "kacang": ["Kacang", "#7a5524", "#f3e3c8"],
    "buah": ["Buah", "#b8452b", "#fde0d0"],
    "ubi": ["Umbi", "#a04a12", "#fde0cc"],
    "sayur": ["Sayur", "#1f6f54", "#dff0e3"],
}


def jenis_menu(m):
    """Kategori utama menu (untuk label berwarna). Umbi dan singkong dicek setelah bahan protein."""
    b = m["bahan"]
    if "ikan" in b or "udang" in b:
        return "laut"
    if "daging" in b:
        return "daging"
    if "ayam" in b:
        return "ayam"
    if "telur" in b:
        return "telur"
    if "tempe" in b or "tahu" in b:
        return "kedelai"
    if "kacang" in b:
        return "kacang"
    if "buah" in b:
        return "buah"
    if "ubi" in b or "singkong" in b or m["nama"].startswith("Ubi"):
        return "ubi"
    return "sayur"


BATAS = {"na": 2000, "g": 50, "l": 67}
KELIPATAN = [0.75, 1, 1.25, 1.5]

DEFAULT_USER = {
    "umur": 25, "jk": "L", "tb": 168, "bb": 65,
    "aktif": 1.375, "tujuan": -500,
    "kondisi": [], "alergi": [], "pantangan": [],
    "suka": [], "rasa": [], "anggaran": 0,
    "freq": 4, "sayur_buah": 3, "manis": 1,
    "sudah_kkal": 0, "sudah": [],
}


def bulatkan(x, desimal=0):
    faktor = 10 ** desimal
    hasil = math.floor(x * faktor + 0.5) / faktor
    return int(hasil) if desimal == 0 else hasil


def punya(u, kondisi):
    """
    Apakah pengguna memiliki kondisi tertentu.
    'Darah tinggi' dianggap sama dengan 'hipertensi' (istilah awam untuk kondisi yang sama).
    """
    k = u["kondisi"]
    if kondisi == "hipertensi":
        return "hipertensi" in k or "darah tinggi" in k
    return kondisi in k


def ketat_gula(u):
    return "diabetes" in u["kondisi"] or "pradiabetes" in u["kondisi"]


def status_imt(imt):
    if imt < 18.5:
        return "Berat badan kurang"
    if imt < 25:
        return "Normal / Ideal"
    if imt < 30:
        return "Berat badan berlebih"
    return "Obesitas"


def hitung_profil(u):
    imt = u["bb"] / ((u["tb"] / 100) ** 2)
    bmr = 10 * u["bb"] + 6.25 * u["tb"] - 5 * u["umur"] + (5 if u["jk"] == "L" else -161)
    tdee = bmr * u["aktif"]
    minimal = 1500 if u["jk"] == "L" else 1200
    return {
        "imt": imt,
        "bmr": bulatkan(bmr),
        "tdee": bulatkan(tdee),
        "target": bulatkan(max(minimal, tdee + u["tujuan"])),
    }


def waktu_aktif(u, profil):
    if u["freq"] == 1:
        ids = ["siang"]
    elif u["freq"] == 2:
        ids = ["siang", "malam"]
    elif u["freq"] == 3:
        ids = ["sarapan", "siang", "malam"]
    else:
        ids = ["sarapan", "siang", "malam", "selingan"]
    ids = [i for i in ids if i not in u["sudah"]]

    pool = max(0, profil["target"] - u["sudah_kkal"])
    total_bobot = sum(BASE[i] for i in ids)
    daftar = [
        {"id": i, "nama": NAMA_WAKTU[i], "tKkal": (pool * BASE[i] / total_bobot) if total_bobot else 0}
        for i in ids
    ]
    return pool, daftar


def lolos_aturan(m, u, waktu, t_kkal):
    if any(a in u["alergi"] for a in m["alergen"]):
        return False
    if any(b in u["pantangan"] for b in m["bahan"]):
        return False
    if u["anggaran"] > 0 and m["harga"] > u["anggaran"]:
        return False

    selingan = waktu == "selingan"
    if punya(u, "hipertensi") and m["natrium"] > (150 if selingan else 700):
        return False
    if punya(u, "kolesterol"):
        # Hindari gorengan dan santan; batasi lemak per waktu makan.
        if "gorengan" in m["bahan"] or "santan" in m["bahan"]:
            return False
        if m["lemak"] > BATAS["l"] * BASE[waktu]:
            return False
    if punya(u, "asam urat"):
        # Hindari bahan tinggi purin dan minuman manis (fruktosa).
        if any(b in m["bahan"] for b in ("daging", "udang", "jeroan", "ikan asin", "emping", "minuman manis")):
            return False
    if "diabetes" in u["kondisi"]:
        if m["gula"] > 10:
            return False
        if m["karbo"] > (30 if selingan else 65):
            return False
    if "pradiabetes" in u["kondisi"]:
        if m["gula"] > 12:
            return False
        if m["karbo"] > (35 if selingan else 70):
            return False

    if m["kkal"] > t_kkal * 1.45:
        return False
    return True


def target_gizi(kkal, ketat):
    p_karbo = 0.45 if ketat else 0.55
    p_protein = 0.20
    p_lemak = 1 - p_karbo - p_protein
    return [
        kkal,
        kkal * p_protein / 4,
        kkal * p_lemak / 9,
        kkal * p_karbo / 4,
        kkal / 1000 * 14,
    ]


def cosine(a, b):
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return d / (na * nb)


def skor_menu(m, u, t_kkal, bobot):
    t = target_gizi(t_kkal, ketat_gula(u))
    nilai = [m["kkal"], m["protein"], m["lemak"], m["karbo"], m["serat"]]
    rasio = [v / tt for v, tt in zip(nilai, t)]
    gizi = cosine(rasio, [1, 1, 1, 1, 1]) * max(0, 1 - abs(m["kkal"] - t_kkal) / t_kkal)

    def cocok(daftar_menu, pilihan):
        if not pilihan:
            return 0.5
        irisan = sum(1 for x in daftar_menu if x in pilihan)
        return min(1, irisan / len(pilihan) * 2)

    bahan_match = cocok(m["bahan"], u["suka"])
    rasa_match = cocok(m["rasa"], u["rasa"])

    jumlah = (
        sum(bobot.get("b:" + b, 0) for b in m["bahan"])
        + sum(bobot.get("r:" + r, 0) for r in m["rasa"])
        + bobot.get("m:" + m["nama"], 0)
    )
    belajar = 0.5 + 0.5 * math.tanh(jumlah)
    pref = 0.5 * bahan_match + 0.2 * rasa_match + 0.3 * belajar

    adj = 0.0
    if u["sayur_buah"] < 5 and m["serat"] >= 5:
        adj += 0.03
    if u["manis"] >= 2 and m["gula"] > 10:
        adj -= 0.05

    total = max(0, min(1, 0.6 * gizi + 0.4 * pref + adj))
    return {"total": total, "gizi": gizi, "pref": pref, "belajar": belajar}


def alasan(m, u, s):
    a = []
    if u["tujuan"] < 0 and m["protein"] >= 20:
        a.append(f"Tinggi protein ({m['protein']:g} g), bantu kenyang lebih lama saat diet")
    elif u["tujuan"] > 0 and m["kkal"] >= 450:
        a.append(f"Padat kalori ({m['kkal']:g} kkal) dan protein ({m['protein']:g} g) untuk bantu naikkan BB")
    if punya(u, "hipertensi"):
        a.append(f"Natrium {m['natrium']:g} mg (aman untuk tekanan darah)")
    if punya(u, "kolesterol"):
        a.append(f"Lemak {m['lemak']:g} g, tanpa gorengan dan santan (cocok untuk kolesterol)")
    if punya(u, "asam urat"):
        a.append("Menghindari bahan tinggi purin (daging merah, udang, jeroan)")
    if ketat_gula(u):
        a.append(f"Gula {m['gula']:g} g & karbo {m['karbo']:g} g (aman untuk gula darah)")
    fav = [b for b in m["bahan"] if b in u["suka"]]
    if fav:
        a.append("Sesuai bahan favoritmu: " + ", ".join(fav))
    rs = [r for r in m["rasa"] if r in u["rasa"]]
    if rs:
        a.append("Rasa " + " & ".join(rs) + " sesuai seleramu")
    if s["belajar"] > 0.58:
        a.append("Cocok dengan menu yang kamu sukai sebelumnya")
    if m["serat"] >= 5:
        a.append(f"Kaya serat ({m['serat']:g} g) untuk pencernaan")
    if u["anggaran"] > 0:
        a.append(f"Hemat, sekitar Rp{m['harga']:g}.000")
    if not a:
        a.append("Komposisi gizi seimbang untuk target harianmu")
    return a[:3]


def skala_porsi(m, t_kkal):
    mult, terbaik = 1, float("inf")
    for x in KELIPATAN:
        selisih = abs(m["kkal"] * x - t_kkal)
        if selisih < terbaik:
            terbaik, mult = selisih, x

    def r(v):
        return bulatkan(v * mult, 1)

    baru = dict(m)
    baru.update(
        mult=mult,
        kkal=bulatkan(m["kkal"] * mult),
        protein=r(m["protein"]), lemak=r(m["lemak"]), karbo=r(m["karbo"]), serat=r(m["serat"]),
        natrium=bulatkan(m["natrium"] * mult), gula=r(m["gula"]), harga=bulatkan(m["harga"] * mult),
    )
    return baru


def hasil_rekom(menu, u, profil, bobot):
    pool, daftar_waktu = waktu_aktif(u, profil)
    kand = {}
    for w in daftar_waktu:
        semua = [
            {"i": i, "m": skala_porsi(m, w["tKkal"])}
            for i, m in enumerate(menu)
            if w["id"] in m["waktu"]
        ]
        lolos = [x for x in semua if w["tKkal"] > 0 and lolos_aturan(x["m"], u, w["id"], w["tKkal"])]
        daftar = [{"i": x["i"], "m": x["m"], "s": skor_menu(x["m"], u, w["tKkal"], bobot)} for x in lolos]
        daftar.sort(key=lambda d: -d["s"]["total"])
        kand[w["id"]] = {"daftar": daftar[:5], "disaring": len(semua) - len(lolos), "tKkal": w["tKkal"],
                         "semua_lolos": daftar}
    return pool, daftar_waktu, kand


def beri_umpan(bobot, menu_item, arah):
    d = 0.3 if arah > 0 else -0.4
    for b in menu_item["bahan"]:
        bobot["b:" + b] = bobot.get("b:" + b, 0) + d / 2
    for r in menu_item["rasa"]:
        bobot["r:" + r] = bobot.get("r:" + r, 0) + d / 2
    bobot["m:" + menu_item["nama"]] = bobot.get("m:" + menu_item["nama"], 0) + d
    return bobot


def jumlahkan(pilihan, daftar_waktu):
    t = {k: 0 for k in ["kkal", "protein", "lemak", "karbo", "serat", "natrium", "gula", "tTarget", "skor", "n"]}
    for w in daftar_waktu:
        pk = pilihan.get(w["id"])
        if not pk:
            continue
        m = pk["m"]
        for k in ["kkal", "protein", "lemak", "karbo", "serat", "natrium", "gula"]:
            t[k] += m[k]
        t["tTarget"] += w["tKkal"]
        t["skor"] += pk["skor"]
        t["n"] += 1
    return t


def evaluasi(t, u, profil):
    tg = target_gizi(t["tTarget"], ketat_gula(u))
    f = t["tTarget"] / profil["target"]
    rows = []

    def rentang(nama, nilai, target, unit, lo, hi, p_lo, p_hi):
        r = nilai / target
        if lo <= r <= hi:
            st = "ok"
        elif lo * 0.85 <= r <= hi * 1.15:
            st = "warn"
        else:
            st = "bad"
        rows.append({"nama": nama, "label": f"{bulatkan(nilai)} / {bulatkan(target)} {unit}",
                     "rasio": r, "st": st, "pesan": "" if st == "ok" else (p_lo if r < lo else p_hi)})

    def batas(nama, nilai, maks, unit, pesan):
        r = nilai / maks
        st = "ok" if r <= 1 else ("warn" if r <= 1.15 else "bad")
        rows.append({"nama": nama, "label": f"{bulatkan(nilai)} / maks {bulatkan(maks)} {unit}",
                     "rasio": r, "st": st, "pesan": "" if st == "ok" else pesan})

    rentang("Kalori", t["kkal"], tg[0], "kkal", 0.9, 1.1,
            "Kalori masih kurang. Tambah porsi atau pilih camilan sehat.",
            "Kalori berlebih. Ganti salah satu menu dengan yang lebih ringan.")
    rentang("Protein", t["protein"], tg[1], "g", 0.8, 1.3,
            "Protein kurang. Tambah lauk seperti ayam, ikan, telur, tahu, atau tempe.",
            "Protein cukup tinggi. Pastikan minum air putih yang cukup.")
    rentang("Karbohidrat", t["karbo"], tg[3], "g", 0.8, 1.15,
            "Karbohidrat rendah. Bisa tambah nasi merah, ubi, atau roti gandum.",
            "Karbohidrat terlalu tinggi untuk gula darahmu. Kurangi porsi nasi."
            if ketat_gula(u) else "Karbohidrat melebihi target harian.")

    sf = t["serat"] / tg[4]
    rows.append({"nama": "Serat", "label": f"{t['serat']:.1f} / min {bulatkan(tg[4])} g", "rasio": sf,
                 "st": "ok" if sf >= 0.9 else ("warn" if sf >= 0.7 else "bad"),
                 "pesan": "" if sf >= 0.9 else "Serat kurang. Tambahkan sayur atau buah."})

    batas("Lemak", t["lemak"], BATAS["l"] * f, "g", "Lemak berlebih. Kurangi gorengan atau masakan bersantan.")
    batas("Natrium", t["natrium"], BATAS["na"] * f, "mg", "Natrium tinggi. Kurangi makanan berkuah asin/instan.")
    batas("Gula", t["gula"], BATAS["g"] * f, "g", "Gula berlebih. Kurangi makanan/minuman manis.")
    return rows


# ===========================================================================
# BAGIAN 3. EVALUASI PENELITIAN (BAB IV)
# ===========================================================================
JALUR_RESPONDEN = os.path.join(FOLDER, "data", "sus_responden.csv")

SKENARIO = [
    {"nama": "Dewasa sehat", "u": {"umur": 25, "jk": "L", "tb": 170, "bb": 65, "suka": ["ayam", "ikan"], "rasa": ["gurih"]}},
    {"nama": "Hipertensi", "u": {"umur": 45, "jk": "P", "tb": 160, "bb": 62, "kondisi": ["hipertensi"], "suka": ["sayur", "tempe"]}},
    {"nama": "Diabetes", "u": {"umur": 52, "jk": "L", "tb": 168, "bb": 78, "kondisi": ["diabetes"], "suka": ["ikan", "tahu"]}},
    {"nama": "Obesitas, alergi seafood", "u": {"umur": 35, "jk": "P", "tb": 158, "bb": 80, "tujuan": -500, "alergi": ["seafood"], "suka": ["ayam", "tempe"]}},
    {"nama": "Hipertensi + diabetes, anggaran 25 rb", "u": {"umur": 58, "jk": "L", "tb": 165, "bb": 82, "kondisi": ["hipertensi", "diabetes"], "anggaran": 25, "suka": ["sayur", "tahu"]}},
    {"nama": "Kolesterol", "u": {"umur": 50, "jk": "L", "tb": 168, "bb": 80, "kondisi": ["kolesterol"], "suka": ["ayam", "sayur"]}},
    {"nama": "Asam urat, 1 kali makan", "u": {"umur": 48, "jk": "P", "tb": 158, "bb": 60, "kondisi": ["asam urat"], "freq": 1, "suka": ["tempe", "sayur"]}},
    {"nama": "Pradiabetes, 3 kali makan", "u": {"umur": 30, "jk": "P", "tb": 162, "bb": 70, "kondisi": ["pradiabetes"], "freq": 3, "suka": ["telur", "buah"], "rasa": ["manis"]}},
]


def audit_aman(m, u, t_kkal, target_harian):
    porsi = t_kkal / target_harian
    if set(m["alergen"]) & set(u["alergi"]) or set(m["bahan"]) & set(u["pantangan"]):
        return False
    if u["anggaran"] > 0 and m["harga"] > u["anggaran"]:
        return False
    if punya(u, "hipertensi") and m["natrium"] > BATAS["na"] * porsi:
        return False
    if punya(u, "kolesterol") and (m["lemak"] > BATAS["l"] * porsi or {"gorengan", "santan"} & set(m["bahan"])):
        return False
    if punya(u, "asam urat") and {"daging", "udang", "jeroan", "ikan asin", "emping", "minuman manis"} & set(m["bahan"]):
        return False
    if ("diabetes" in u["kondisi"] or "pradiabetes" in u["kondisi"]) and m["gula"] > BATAS["g"] * porsi:
        return False
    return True


def jalankan_uji(menu):
    hasil = []
    for sk in SKENARIO:
        u = {**DEFAULT_USER, **sk["u"]}
        pr = hitung_profil(u)
        _, daftar_waktu, kand = hasil_rekom(menu, u, pr, {})
        tot = aman = hit = hit_n = rel_top = rel_top_n = tersaring = 0
        gizi = dev = 0.0
        base_vals = []
        pilihan = {}
        for w in daftar_waktu:
            k = kand[w["id"]]
            tersaring += k["disaring"]
            for d in k["daftar"][:3]:
                tot += 1
                if audit_aman(d["m"], u, w["tKkal"], pr["target"]):
                    aman += 1
                gizi += d["s"]["gizi"]
                dev += abs(d["m"]["kkal"] - w["tKkal"]) / w["tKkal"]
                if u["suka"]:
                    hit_n += 1
                    if any(b in u["suka"] for b in d["m"]["bahan"]):
                        hit += 1
            if u["suka"] and k["daftar"]:
                for d in k["daftar"]:
                    rel_top_n += 1
                    if any(b in u["suka"] for b in d["m"]["bahan"]):
                        rel_top += 1
                semua = k["semua_lolos"]
                base_vals.append(sum(1 for d in semua if any(b in u["suka"] for b in d["m"]["bahan"])) / len(semua))
            if k["daftar"]:
                d0 = k["daftar"][0]
                pilihan[w["id"]] = {"i": d0["i"], "m": d0["m"], "skor": d0["s"]["total"]}
        t = jumlahkan(pilihan, daftar_waktu)
        rows = evaluasi(t, u, pr) if t["n"] else []
        hasil.append({
            "Skenario": sk["nama"], "Jumlah rekomendasi": tot,
            "Kepatuhan (%)": round(aman / tot * 100, 1) if tot else 0,
            "Kecocokan gizi (%)": round(gizi / tot * 100, 1) if tot else 0,
            "Deviasi kalori (%)": round(dev / tot * 100, 1) if tot else 0,
            "Hit preferensi (%)": round(hit / hit_n * 100, 1) if hit_n else None,
            "Precision@5 (%)": round(rel_top / rel_top_n * 100, 1) if rel_top_n else None,
            "Pembanding acak (%)": round(sum(base_vals) / len(base_vals) * 100, 1) if base_vals else None,
            "Indikator sesuai": f"{sum(1 for r in rows if r['st'] == 'ok')}/{len(rows)}",
            "Menu tersaring": tersaring,
        })
    return hasil


SUS = [
    "Saya pikir saya akan sering menggunakan sistem ini.",
    "Saya merasa sistem ini rumit tanpa perlu.",
    "Saya merasa sistem ini mudah digunakan.",
    "Saya perlu bantuan orang teknis untuk dapat menggunakan sistem ini.",
    "Saya merasa fitur-fitur dalam sistem ini terintegrasi dengan baik.",
    "Saya merasa ada terlalu banyak ketidakkonsistenan dalam sistem ini.",
    "Saya membayangkan kebanyakan orang akan belajar menggunakan sistem ini dengan cepat.",
    "Saya merasa sistem ini sangat merepotkan untuk digunakan.",
    "Saya merasa sangat percaya diri menggunakan sistem ini.",
    "Saya perlu belajar banyak hal sebelum dapat menggunakan sistem ini.",
]

EXTRA = [
    "Penjelasan alasan pada setiap rekomendasi membantu saya memahami pilihan menu.",
    "Rekomendasi menu sesuai dengan selera saya.",
    "Rekomendasi terasa aman untuk kondisi kesehatan saya.",
]


def skor_sus(jawaban):
    return sum((v - 1) if i % 2 == 0 else (5 - v) for i, v in enumerate(jawaban)) * 2.5


def interpretasi_sus(x):
    if x >= 80.3:
        return "sangat baik"
    if x >= 68:
        return "di atas rata-rata (dapat diterima)"
    if x >= 51:
        return "di bawah rata-rata"
    return "kurang"


def muat_responden():
    if not os.path.exists(JALUR_RESPONDEN):
        return []
    with open(JALUR_RESPONDEN, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def simpan_responden(jawaban, extra):
    os.makedirs(os.path.dirname(JALUR_RESPONDEN), exist_ok=True)
    ada = os.path.exists(JALUR_RESPONDEN)
    nomor = len(muat_responden()) + 1
    skor = skor_sus(jawaban)
    kolom = ["responden", "waktu"] + [f"Q{i + 1}" for i in range(len(SUS))] + [f"T{i + 1}" for i in range(len(EXTRA))] + ["skor_SUS"]
    baris = [f"R{nomor}", datetime.now().strftime("%Y-%m-%d %H:%M")] + list(jawaban) + list(extra) + [skor]
    with open(JALUR_RESPONDEN, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not ada:
            w.writerow(kolom)
        w.writerow(baris)
    return skor


# ===========================================================================
# BAGIAN 4. TAMPILAN WEB & MOBILE FRIENDLY
# ===========================================================================
def gabung_menu():
    """
    Daftar menu = MENU_BAWAAN (di dalam file ini) + menu tambahan dari data/menu.csv bila ada.

    MENU_BAWAAN selalu dipakai lebih dulu. Menu di CSV hanya DITAMBAHKAN bila namanya belum ada,
    sehingga file menu.csv lama (yang berisi menu versi lama) tidak lagi menimpa menu baru.
    """
    dasar = [dict(m) for m in MENU_BAWAAN]
    sudah_ada = {m["nama"] for m in dasar}
    try:
        dari_csv = muat_menu()
    except Exception:          # CSV tidak ada atau formatnya salah: abaikan, pakai menu bawaan
        dari_csv = []
    return dasar + [m for m in dari_csv if m["nama"] not in sudah_ada]


def versi_menu():
    """
    Kunci cache yang berubah setiap kali isi menu (atau file CSV) berubah.
    Tanpa ini, Streamlit bisa terus memakai daftar menu lama dari cache setelah kode diedit.
    """
    import hashlib
    mtime = os.path.getmtime(JALUR_MENU) if os.path.exists(JALUR_MENU) else 0
    return hashlib.md5((repr(MENU_BAWAAN) + str(mtime)).encode("utf-8")).hexdigest()


@st.cache_resource
def ambil_menu(versi):
    return gabung_menu()


MENU = ambil_menu(versi_menu())
ss = st.session_state
ss.setdefault("user", None)
ss.setdefault("profil", None)
ss.setdefault("pilihan", {})
ss.setdefault("bobot", {})
ss.setdefault("riwayat", [])
ss.setdefault("hasil_uji", None)
ss.setdefault("tab_key", "beranda")
ss.setdefault("antre_tab", None)

IKON = {"ok": "✅", "warn": "⚠️", "bad": "❌"}

mode_penelitian = st.query_params.get("mode") == "penelitian" or ss.get("buka_penelitian", False)
DAFTAR_TAB = ["beranda", "profil", "menu", "hasil", "kalender"]
if mode_penelitian:
    DAFTAR_TAB.append("evaluasi")

LABEL_TAB = {
    "beranda": "🏠 Beranda",
    "profil": "1. Isi Profil",
    "menu": "2. Pilih Menu",
    "hasil": "3. Hasil & Gizi",
    "kalender": "📅 Kalender",
    "evaluasi": "🔬 Evaluasi (Skripsi)",
}


def pindah_tab(kode_tab):
    if kode_tab in DAFTAR_TAB:
        ss.antre_tab = kode_tab


def aksi_pilih(waktu, i, m, skor, nama_waktu):
    ss.pilihan[waktu] = {"i": i, "m": m, "skor": skor}
    st.toast(f"✅ {m['nama']} dipilih untuk {nama_waktu}!", icon="🍽️")


def aksi_umpan(i, arah, nama_menu):
    beri_umpan(ss.bobot, MENU[i], arah)
    if arah > 0:
        st.toast(f"👍 Dicatat! Sistem akan lebih sering menyarankan menu mirip {nama_menu}.")
    else:
        st.toast(f"👎 Dicatat! Sistem akan mengurangi menu mirip {nama_menu}.")


def aksi_reset_bobot():
    ss.bobot = {}
    st.toast("Preferensi belajar direset.")


def pilih_tanggal_kalender(d):
    """Set tanggal aktif di kalender dan sinkronkan bulan, tahun, serta widget input."""
    ss.kal_tanggal = d
    ss.kal_bulan = d.month
    ss.kal_tahun = d.year
    ss.kal_input = d


def aksi_simpan_rencana(item):
    """Simpan rencana ke kalender pada tanggal yang dipilih, lalu buka tab Kalender."""
    ada = any(r["tanggal"] == item["tanggal"] for r in ss.riwayat)
    gabung_riwayat([item])
    d = date.fromisoformat(item["tanggal"])
    pilih_tanggal_kalender(d)
    ss.antre_tab = "kalender"
    st.toast("💾 Rencana tanggal ini diperbarui." if ada else "💾 Rencana disimpan ke kalender.", icon="✅")


def geser_bulan(delta):
    """Pindah kalender ke bulan sebelumnya (-1) atau berikutnya (+1)."""
    m = ss.kal_bulan - 1 + delta
    ss.kal_tahun = max(2024, min(2100, ss.kal_tahun + m // 12))
    ss.kal_bulan = m % 12 + 1


def ke_hari_ini():
    pilih_tanggal_kalender(hari_ini())


def sinkron_tanggal():
    """Dipanggil saat kotak tanggal diubah: simpan pilihan agar kalender langsung menyorotnya."""
    pilih_tanggal_kalender(ss.kal_input)


def aksi_hapus_tanggal(tanggal):
    ss.riwayat = [r for r in ss.riwayat if r["tanggal"] != tanggal]
    st.toast("Rencana dihapus dari kalender.")


def aksi_hapus_riwayat():
    ss.riwayat = []
    st.toast("Seluruh riwayat dihapus.")


def aksi_ulang():
    ss.pilihan = {}
    ss.antre_tab = "menu"


def sekarang():
    return datetime.now(timezone(timedelta(hours=7))).strftime("%d %b %Y, %H:%M")


# ---------------------------------------------------------------------------
# KALENDER DAN RIWAYAT RENCANA
# ---------------------------------------------------------------------------
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober",
         "November", "Desember"]
HARI_PENDEK = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
HARI_PANJANG = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
TUJUAN_LABEL = {-500: "Turun berat badan", 0: "Jaga berat badan", 300: "Naik berat badan"}
WARNA_STATUS = {"pas": "#1f6f54", "hampir": "#e0961e", "perlu": "#b3402f"}
LABEL_STATUS = {"pas": "Sesuai target", "hampir": "Hampir sesuai", "perlu": "Perlu disesuaikan"}
BATAS_RIWAYAT = 400          # jumlah maksimal rencana yang disimpan
KUNCI_GIZI = ["protein", "lemak", "karbo", "serat", "natrium", "gula"]


def hari_ini():
    """Tanggal hari ini menurut WIB (UTC+7)."""
    return datetime.now(timezone(timedelta(hours=7))).date()


def fmt_tanggal(d):
    """Contoh: Selasa, 8 Desember 2026."""
    return f"{HARI_PANJANG[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def status_rencana(rows):
    """Ringkas hasil evaluasi gizi menjadi satu status: pas, hampir, atau perlu."""
    if any(r["st"] == "bad" for r in rows):
        return "perlu"
    if any(r["st"] == "warn" for r in rows):
        return "hampir"
    return "pas"


def buat_item(tanggal, t, rows, pilihan, daftar_waktu, user, profil):
    """Susun satu catatan riwayat dari rencana yang sedang dilihat."""
    return {
        "tanggal": tanggal.isoformat(),
        "dibuat": sekarang(),
        "tujuan": TUJUAN_LABEL.get(user["tujuan"], "Jaga berat badan"),
        "target": round(t["tTarget"]),
        "kkal": round(t["kkal"]),
        "status": status_rencana(rows),
        "bb": float(user["bb"]),
        "imt": round(float(profil["imt"]), 1),
        "menu": [
            {"waktu": w["nama"], "nama": pilihan[w["id"]]["m"]["nama"], "kkal": float(pilihan[w["id"]]["m"]["kkal"]),
             "porsi": float(pilihan[w["id"]]["m"]["mult"])}
            for w in daftar_waktu if w["id"] in pilihan
        ],
        "gizi": {k: round(float(t[k]), 1) for k in KUNCI_GIZI},
    }


def bersihkan_item(x):
    """
    Periksa dan rapikan satu catatan dari file yang diunggah. Mengembalikan None bila tidak valid.
    Hanya tipe data sederhana yang diterima, teks dibatasi panjangnya.
    """
    try:
        d = date.fromisoformat(str(x["tanggal"]))
        status = x.get("status") if x.get("status") in WARNA_STATUS else "hampir"
        menu = []
        for m in list(x.get("menu", []))[:8]:
            menu.append({"waktu": str(m.get("waktu", ""))[:30], "nama": str(m.get("nama", ""))[:120],
                         "kkal": float(m.get("kkal", 0)), "porsi": float(m.get("porsi", 1))})
        gizi = {k: round(float(x.get("gizi", {}).get(k, 0)), 1) for k in KUNCI_GIZI}
        return {
            "tanggal": d.isoformat(), "dibuat": str(x.get("dibuat", ""))[:40], "tujuan": str(x.get("tujuan", ""))[:40],
            "target": int(float(x.get("target", 0))), "kkal": int(float(x.get("kkal", 0))), "status": status,
            "bb": float(x.get("bb", 0)), "imt": float(x.get("imt", 0)), "menu": menu, "gizi": gizi,
        }
    except Exception:
        return None


def gabung_riwayat(baru):
    """Gabungkan catatan baru ke ss.riwayat. Satu tanggal hanya punya satu rencana (yang baru menggantikan)."""
    peta = {r["tanggal"]: r for r in ss.riwayat}
    for r in baru:
        peta[r["tanggal"]] = r
    urut = sorted(peta.values(), key=lambda r: r["tanggal"], reverse=True)
    ss.riwayat = urut[:BATAS_RIWAYAT]


def riwayat_tabel(daftar_riwayat=None):
    """Riwayat dalam bentuk tabel (DataFrame) untuk ditampilkan dan diunduh."""
    sumber = ss.riwayat if daftar_riwayat is None else daftar_riwayat
    return pd.DataFrame([
        {
            "Tanggal": r["tanggal"],
            "Hari": fmt_tanggal(date.fromisoformat(r["tanggal"])).split(",")[0],
            "Tujuan": r["tujuan"],
            "Kalori (kkal)": r["kkal"],
            "Target (kkal)": r["target"],
            "Status": LABEL_STATUS[r["status"]],
            "Protein (g)": r["gizi"]["protein"],
            "Natrium (mg)": r["gizi"]["natrium"],
            "Gula (g)": r["gizi"]["gula"],
            "Menu": " | ".join(f"{m['waktu']}: {m['nama']}" for m in r["menu"]),
            "Diperbarui": r.get("dibuat", "-"),
        }
        for r in sumber
    ])


def tabel_jadwal_mendatang(peta, mulai, jumlah_hari=14):
    """Tabel jadwal mulai `mulai` (hari ini dan seterusnya) beserta status rencana bila sudah ada."""
    baris = []
    for offset in range(jumlah_hari):
        d = mulai + timedelta(days=offset)
        r = peta.get(d.isoformat())
        if offset == 0:
            penanda = "📍 Hari ini"
        elif offset == 1:
            penanda = "Besok"
        else:
            penanda = f"+{offset} hari"

        if r:
            status_str = f"{'✅' if r['status'] == 'pas' else ('⚠️' if r['status'] == 'hampir' else '❌')} {LABEL_STATUS[r['status']]}"
            kal_str = f"{r['kkal']} / {r['target']} kkal"
            menu_str = " | ".join(f"{m['waktu']}: {m['nama']}" for m in r["menu"]) or "(Belum ada menu)"
        else:
            status_str = "⏳ Belum ada rencana"
            kal_str = "-"
            menu_str = "-"

        baris.append({
            "Tanggal": d.isoformat(),
            "Hari": HARI_PANJANG[d.weekday()],
            "Keterangan": penanda,
            "Status": status_str,
            "Kalori": kal_str,
            "Rencana Menu": menu_str,
        })
    return pd.DataFrame(baris)


def kalender_html(tahun, bulan, peta, dipilih):
    """Kalender bulanan (HTML). Titik berwarna menandai tanggal yang punya rencana tersimpan."""
    hari_ini_ = hari_ini()
    kepala = "".join(f'<th style="padding:4px 0;font-size:.78rem;opacity:.7">{h}</th>' for h in HARI_PENDEK)
    baris = ""
    for minggu in calendar.Calendar(0).monthdayscalendar(tahun, bulan):
        sel = ""
        for hari in minggu:
            if hari == 0:
                sel += "<td></td>"
                continue
            d = date(tahun, bulan, hari)
            r = peta.get(d.isoformat())
            titik = (f'<div style="width:9px;height:9px;border-radius:50%;margin:2px auto 0;'
                     f'background:{WARNA_STATUS[r["status"]]}"></div>') if r else '<div style="height:11px"></div>'
            gaya = "padding:5px 0;border-radius:10px;"
            if d == dipilih:
                gaya += "background:rgba(31,111,84,.22);"
            if d == hari_ini_:
                gaya += "outline:2px solid #1f6f54;"
            sel += f'<td style="padding:2px"><div style="{gaya}"><span style="font-size:.92rem">{hari}</span>{titik}</div></td>'
        baris += f"<tr>{sel}</tr>"
    return (f'<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:center">'
            f"<tr>{kepala}</tr>{baris}</table>")


def tampil_detail(r):
    """Tampilkan satu rencana: tanggal, status, menu, dan gizi."""
    d = date.fromisoformat(r["tanggal"])
    warna = WARNA_STATUS[r["status"]]
    st.markdown(
        f'<div style="border-left:6px solid {warna};padding:10px 14px;border-radius:10px;background:rgba(127,127,127,.10)">'
        f'<b>{fmt_tanggal(d)}</b><br><span style="color:{warna};font-weight:600">{LABEL_STATUS[r["status"]]}</span>'
        f' · {r["kkal"]} dari {r["target"]} kkal · {html.escape(r["tujuan"])}</div>',
        unsafe_allow_html=True,
    )
    for m in r["menu"]:
        st.markdown(f"- **{m['waktu']}:** {m['nama']} ({m['kkal']:g} kkal, porsi ×{m['porsi']:g})")
    g = r["gizi"]
    kotak = "".join(
        f'<div style="flex:1;text-align:center;padding:6px 2px;border-radius:10px;background:rgba(127,127,127,.12)">'
        f'<div style="font-size:.7rem;opacity:.7">{n}</div><b style="font-size:.85rem">{g[k]:g}{u}</b></div>'
        for n, k, u in [("Protein", "protein", " g"), ("Lemak", "lemak", " g"), ("Karbo", "karbo", " g"),
                        ("Serat", "serat", " g"), ("Natrium", "natrium", " mg"), ("Gula", "gula", " g")]
    )
    st.markdown(f'<div style="display:flex;gap:6px;margin:8px 0">{kotak}</div>', unsafe_allow_html=True)


ss.setdefault("kal_tanggal", hari_ini())     # tanggal yang sedang dilihat di tab Kalender
ss.setdefault("kal_bulan", hari_ini().month)
ss.setdefault("kal_tahun", hari_ini().year)
ss.setdefault("unggah_ver", 0)


def ring_html(persen, tengah, kecil):
    r = 52
    c = 2 * math.pi * r
    p = max(0, min(1, persen))
    warna = "#b3402f" if persen > 1.1 else "#1f6f54"
    return (
        f'<div style="position:relative;width:132px;height:132px;margin:auto">'
        f'<svg width="132" height="132" viewBox="0 0 132 132">'
        f'<circle cx="66" cy="66" r="{r}" fill="none" stroke="#e1ece4" stroke-width="12"/>'
        f'<circle cx="66" cy="66" r="{r}" fill="none" stroke="{warna}" stroke-width="12" stroke-linecap="round" '
        f'stroke-dasharray="{c}" stroke-dashoffset="{c * (1 - p)}" transform="rotate(-90 66 66)"/></svg>'
        f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
        f'<b style="font-size:1.35rem">{tengah}</b><small style="opacity:.75;font-size:.72rem">{kecil}</small></div></div>'
    )


def titik_html(m):
    return f'<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:{KATEGORI[jenis_menu(m)][1]};margin-right:6px"></span>'


def tag_html(m):
    teks, warna, latar = KATEGORI[jenis_menu(m)]
    return (f'<span style="color:{warna};background:{latar};padding:3px 10px;border-radius:999px;'
            f'font-size:.78rem;font-weight:600">{teks}</span>')


def fmt(x):
    return f"{x:g}"


# Daftar opsi pada form profil. Setiap daftar diawali opsi "tidak ada" saat ditampilkan.
TIDAK_ADA = "tidak ada"
OPSI_SUKA = ["ayam", "ikan", "telur", "tempe", "tahu", "sayur", "buah", "daging", "udang", "singkong", "ubi"]
OPSI_RASA = ["gurih", "manis", "pedas", "asam", "asin", "segar"]
OPSI_ALERGI = ["seafood", "kacang", "telur", "susu"]
OPSI_KONDISI = ["hipertensi", "darah tinggi", "diabetes", "pradiabetes", "kolesterol", "asam urat"]
OPSI_PANTANGAN = ["daging", "ayam", "ikan", "udang", "santan", "gorengan", "minuman manis"]
NAMA_BIDANG = {"suka": "bahan yang disukai", "rasa": "selera rasa", "alergi": "alergi",
               "kondisi": "riwayat kesehatan", "pantangan": "pantangan"}


def dengan_tidak_ada(opsi):
    """Tambahkan opsi 'Tidak ada' di urutan paling atas."""
    return [TIDAK_ADA] + list(opsi)


def bersih(pilihan):
    """Buang 'tidak ada' dari pilihan, sehingga yang tersisa hanya pilihan sebenarnya."""
    return [x for x in (pilihan or []) if x != TIDAK_ADA]


def awal_pilihan(bidang, u0):
    """Isi awal multiselect: tampilkan 'Tidak ada' bila sebelumnya pengguna memilih itu saja."""
    if not u0[bidang] and ss.get("tidak_ada", {}).get(bidang):
        return [TIDAK_ADA]
    return list(u0[bidang])


# ---------------------------------------------------------------------------
# CSS KHUSUS MOBILE & TOMBOL JELAS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    div[data-testid="stRadio"] > div[role="radiogroup"] {
        gap: 8px;
        background: rgba(31, 111, 84, 0.06);
        padding: 6px;
        border-radius: 12px;
        margin-bottom: 16px;
        flex-wrap: wrap;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label {
        background: transparent;
        border-radius: 8px;
        padding: 8px 14px;
        margin: 0;
        cursor: pointer;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label[data-checked="true"] {
        background: #1f6f54;
        color: white !important;
        font-weight: 600;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label[data-checked="true"] p {
        color: white !important;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
        display: none;
    }
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        padding-top: 0.55rem;
        padding-bottom: 0.55rem;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🥗 Menu Sehat Personal")
st.caption("Asisten pintar rekomendasi menu harian untuk **Diet (Turun BB)**, **Jaga BB**, maupun **Naikkan BB**.")

# Proses perpindahan tab sebelum widget st.radio dibuat
if ss.get("antre_tab") in DAFTAR_TAB:
    ss.tab_key = ss.antre_tab
    ss.antre_tab = None

if ss.get("tab_key") not in DAFTAR_TAB:
    ss.tab_key = "beranda"

nav = st.radio(
    "Navigasi",
    DAFTAR_TAB,
    key="tab_key",
    format_func=lambda k: LABEL_TAB[k],
    horizontal=True,
    label_visibility="collapsed",
)


# ---------------------------------------------------------------------------
# TAB 1: BERANDA
# ---------------------------------------------------------------------------
if nav == "beranda":
    sudah_profil = bool(ss.profil)

    st.markdown(
        """
        <div style="background:linear-gradient(135deg,#1f6f54,#2e8b57);color:#fff;padding:24px 26px;border-radius:16px;margin-bottom:18px">
          <h2 style="margin:0 0 8px;color:#fff;font-size:1.55rem">Atur Makan Jadi Gampang & Terukur</h2>
          <p style="margin:0 0 16px;opacity:.95;font-size:0.98rem">
            Mau <b>menurunkan berat badan</b> atau <b>menaikkan berat badan</b>? Cukup masukkan tinggi & berat badanmu, 
            sistem langsung menghitung kebutuhan kalori dan memilihkan menu makanan Indonesia yang pas di kantong & seleramu.
          </p>
          <span style="background:rgba(255,255,255,.2);padding:4px 12px;border-radius:999px;margin-right:6px;font-size:.82rem">🎯 Hitung Kalori Otomatis</span>
          <span style="background:rgba(255,255,255,.2);padding:4px 12px;border-radius:999px;margin-right:6px;font-size:.82rem">🍛 Menu Lokal Harian</span>
          <span style="background:rgba(255,255,255,.2);padding:4px 12px;border-radius:999px;font-size:.82rem">🩺 Aman Alergi & Kesehatan</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not sudah_profil:
        st.button(
            "🚀 Mulai Sekarang — Hitung Kalori & Cari Menu",
            type="primary",
            on_click=pindah_tab,
            args=("profil",),
        )
        st.write("")
        l1, l2, l3 = st.columns(3)
        for kol, judul, teks in [
            (l1, "1. Isi Data Diri (30 Detik)", "Masukkan berat, tinggi, dan tujuanmu (Diet atau Naikkan BB)."),
            (l2, "2. Pilih Menu Rekomendasi", "Sistem menyaring menu sesuai kalori, alergi, dan budget harianmu."),
            (l3, "3. Cek Hasil & Nutrisi", "Langsung lihat total kalori, protein, dan kecocokan gizimu hari ini."),
        ]:
            with kol.container(border=True):
                st.markdown(f"**{judul}**")
                st.caption(teks)
    else:
        pool_d, daftar_d, _ = hasil_rekom(MENU, ss.user, ss.profil, ss.bobot)
        pilihan_d = {k: v for k, v in ss.pilihan.items() if any(w["id"] == k for w in daftar_d)}
        t_d = jumlahkan(pilihan_d, daftar_d)

        c_act1, c_act2 = st.columns(2)
        c_act1.button("🍽️ Lanjut Pilih Menu", type="primary", on_click=pindah_tab, args=("menu",))
        c_act2.button("✏️ Ubah Profil / Tujuan", on_click=pindah_tab, args=("profil",))

        kiri, kanan = st.columns(2)
        with kiri.container(border=True):
            st.markdown("**📊 Target Harianmu**")
            p = ss.profil
            label_tujuan = "Diet (Defisit)" if ss.user["tujuan"] < 0 else ("Naik BB (Surplus)" if ss.user["tujuan"] > 0 else "Jaga BB")
            st.caption(f"Fokus saat ini: **{label_tujuan}**")
            m1, m2, m3 = st.columns(3)
            m1.metric("IMT", f"{p['imt']:.1f}", status_imt(p["imt"]), delta_color="off")
            m2.metric("Kebutuhan Normal", f"{p['tdee']} kkal")
            m3.metric("Target Kamu", f"{p['target']} kkal")
            if daftar_d and pool_d > 0:
                bar = "".join(
                    f'<div style="width:{w["tKkal"] / pool_d * 100}%;background:{WARNA_WAKTU[w["id"]]}"></div>'
                    for w in daftar_d
                )
                st.markdown(f'<div style="display:flex;height:14px;border-radius:999px;overflow:hidden;margin:8px 0">{bar}</div>',
                            unsafe_allow_html=True)
                legenda = " &nbsp; ".join(
                    f'<span style="color:{WARNA_WAKTU[w["id"]]};font-weight:600">● {w["nama"]}: {round(w["tKkal"])} kkal</span>'
                    for w in daftar_d
                )
                st.markdown(f'<div style="font-size:.83rem">{legenda}</div>', unsafe_allow_html=True)

        with kanan.container(border=True):
            st.markdown("**🛒 Menu Terpilih Hari Ini**")
            r1, r2 = st.columns([1, 2])
            r1.markdown(ring_html(t_d["kkal"] / pool_d if pool_d else 0, round(t_d["kkal"]),
                                  f"dari {round(pool_d)} kkal"), unsafe_allow_html=True)
            with r2:
                if t_d["n"]:
                    for w in daftar_d:
                        if w["id"] in pilihan_d:
                            mm = pilihan_d[w["id"]]["m"]
                            st.markdown(f'{titik_html(mm)}<b>{w["nama"]}:</b> {mm["nama"]}', unsafe_allow_html=True)
                    st.write("")
                    st.button("📊 Lihat Hasil Evaluasi Gizi ➡️", on_click=pindah_tab, args=("hasil",))
                else:
                    st.caption("Kamu belum memilih menu hari ini.")
                    st.button("Pilih Menu Sekarang ➡️", on_click=pindah_tab, args=("menu",))

    if ss.riwayat:
        with st.container(border=True):
            st.markdown("**📜 Rencana Tersimpan Terakhir**")
            for r in ss.riwayat[:3]:
                d = date.fromisoformat(r["tanggal"])
                st.markdown(f"- **{d.day} {BULAN[d.month - 1][:3]} {d.year}** · {r['kkal']} kkal "
                            f"(target {r['target']}) · {LABEL_STATUS[r['status']]}")
            st.button("📅 Buka Kalender & Riwayat", on_click=pindah_tab, args=("kalender",), key="buka_kalender")


# ---------------------------------------------------------------------------
# TAB 2: ISI PROFIL
# ---------------------------------------------------------------------------
elif nav == "profil":
    u0 = ss.user or DEFAULT_USER
    st.subheader("1. Isi Data & Tujuanmu")
    st.caption("Tenang, data ini hanya tersimpan sementara di browsermu dan tidak dikirim ke server mana pun.")

    TUJUAN = {
        -500: "📉 Turunkan Berat Badan (Diet / Defisit Kalori)",
        0: "⚖️ Jaga Berat Badan Tetap Stabil",
        300: "📈 Naikkan Berat Badan (Surplus Kalori)",
    }
    AKTIF = {
        1.2: "Jarang olahraga (banyak duduk / kerja depan laptop)",
        1.375: "Ringan (jalan santai / olahraga 1–3x seminggu)",
        1.55: "Sedang (olahraga rutin 3–5x seminggu)",
        1.725: "Berat (olahraga intens hampir setiap hari)",
    }
    FREQ = {1: "1 kali makan (Makan Siang)", 2: "2 kali makan (Siang & Malam)", 3: "3 kali makan (Sarapan, Siang, Malam)", 4: "3 kali makan + 1 Camilan"}
    ANGGARAN = {0: "Bebas (Tidak dibatasi)", 15: "Hemat (Maks Rp15.000/porsi)", 25: "Sedang (Maks Rp25.000/porsi)", 40: "Maks Rp40.000/porsi"}

    with st.form("form_profil"):
        st.markdown("#### 🎯 Tujuan & Data Tubuh")
        tujuan = st.selectbox("Apa tujuan utamamu saat ini?", list(TUJUAN), index=list(TUJUAN).index(u0["tujuan"]),
                              format_func=lambda x: TUJUAN[x])

        c1, c2, c3, c4 = st.columns(4)
        jk = c1.selectbox("Jenis kelamin", ["L", "P"], index=["L", "P"].index(u0["jk"]),
                          format_func=lambda x: "Laki-laki" if x == "L" else "Perempuan")
        umur = c2.number_input("Umur (tahun)", 15, 90, int(u0["umur"]))
        tb = c3.number_input("Tinggi badan (cm)", 120, 220, int(u0["tb"]))
        bb = c4.number_input("Berat badan (kg)", 30, 200, int(u0["bb"]))

        aktif = st.selectbox("Seberapa aktif kamu bergerak?", list(AKTIF), index=list(AKTIF).index(u0["aktif"]),
                             format_func=lambda x: AKTIF[x])

        st.markdown("#### 🍽️ Pola Makan & Budget")
        c5, c6 = st.columns(2)
        freq = c5.selectbox("Jadwal makan dalam sehari", list(FREQ), index=list(FREQ).index(u0["freq"]),
                            format_func=lambda x: FREQ[x],
                            help="Makan 1 kali sehari membuat seluruh kebutuhan kalori harus terpenuhi dalam satu porsi. "
                                 "Umumnya lebih baik 3 kali makan.")
        anggaran = c6.selectbox("Budget per sekali makan", list(ANGGARAN), index=list(ANGGARAN).index(u0["anggaran"]),
                                format_func=lambda x: ANGGARAN[x])

        st.markdown("#### 🥗 Selera & Alergi (Opsional)")
        c7, c8 = st.columns(2)
        suka = c7.multiselect("Lauk / bahan yang disukai", dengan_tidak_ada(OPSI_SUKA),
                              default=awal_pilihan("suka", u0), format_func=str.capitalize)
        rasa = c8.multiselect("Selera rasa", dengan_tidak_ada(OPSI_RASA), default=awal_pilihan("rasa", u0),
                              format_func=str.capitalize)

        c9, c10 = st.columns(2)
        alergi = c9.multiselect("Punya alergi?", dengan_tidak_ada(OPSI_ALERGI),
                                default=awal_pilihan("alergi", u0), format_func=str.capitalize)
        kondisi = c10.multiselect("Riwayat kesehatan khusus", dengan_tidak_ada(OPSI_KONDISI),
                                  default=awal_pilihan("kondisi", u0), format_func=str.capitalize,
                                  help="Hipertensi dan darah tinggi diperlakukan sama oleh sistem.")

        with st.expander("⚙️ Pengaturan Tambahan (Jika hari ini sudah sempat makan / pantangan)"):
            pantangan = st.multiselect("Pantangan bahan makanan", dengan_tidak_ada(OPSI_PANTANGAN),
                                       default=awal_pilihan("pantangan", u0), format_func=str.capitalize)
            sudah_kkal = st.number_input("Kalori yang sudah dimakan hari ini (kkal)", 0, 5000, int(u0["sudah_kkal"]))
            c13, c14 = st.columns(2)
            sayur_buah = c13.number_input("Kebiasaan makan sayur/buah (porsi/hari)", 0, 15, int(u0["sayur_buah"]))
            manis = c14.number_input("Kebiasaan minuman manis (gelas/hari)", 0, 10, int(u0["manis"]))

        kirim = st.form_submit_button("✅ Simpan Profil & Lihat Rekomendasi Menu ➡️", type="primary")

    if kirim:
        mentah = {"suka": suka, "rasa": rasa, "alergi": alergi, "kondisi": kondisi, "pantangan": pantangan}
        # "Tidak ada" yang dipilih sendirian berarti daftar kosong; bila dipilih bersama opsi lain, opsi lain yang dipakai.
        ss.tidak_ada = {k: (TIDAK_ADA in v and not bersih(v)) for k, v in mentah.items()}
        campur = [NAMA_BIDANG[k] for k, v in mentah.items() if TIDAK_ADA in v and bersih(v)]
        if campur:
            ss.catatan = ("Opsi 'Tidak ada' diabaikan pada " + ", ".join(campur)
                          + " karena kamu juga memilih opsi lain.")
        data_baru = {
            "umur": umur, "jk": jk, "tb": tb, "bb": bb, "aktif": aktif, "tujuan": tujuan,
            "kondisi": bersih(kondisi), "alergi": bersih(alergi), "pantangan": bersih(pantangan),
            "suka": bersih(suka), "rasa": bersih(rasa), "anggaran": anggaran,
            "freq": freq, "sayur_buah": sayur_buah, "manis": manis,
            "sudah_kkal": sudah_kkal, "sudah": [],
        }
        ss.user = data_baru
        ss.profil = hitung_profil(data_baru)
        ss.pilihan = {}
        ss.antre_tab = "menu"
        st.rerun()


# ---------------------------------------------------------------------------
# TAB 3: PILIH MENU REKOMENDASI
# ---------------------------------------------------------------------------
elif nav == "menu":
    if not ss.user:
        st.warning("Kamu belum mengisi data tubuh & tujuan.")
        st.button("⬅️ Isi Profil Dulu", type="primary", on_click=pindah_tab, args=("profil",))
    else:
        pool, daftar_waktu, kand = hasil_rekom(MENU, ss.user, ss.profil, ss.bobot)
        if not daftar_waktu or pool <= 0:
            st.warning("Tidak ada sisa kalori atau waktu makan tersisa hari ini.")
            st.button("⬅️ Ubah Pengaturan di Profil", on_click=pindah_tab, args=("profil",))
        else:
            if ss.get("catatan"):
                st.info(ss.catatan)
                ss.catatan = None
            if ss.user["freq"] == 1:
                st.warning("Kamu memilih makan 1 kali sehari, jadi seluruh target kalori dibebankan pada satu waktu makan. "
                           "Porsi menu akan besar dan target kalori mungkin tetap belum tercapai. "
                           "Pertimbangkan 2 atau 3 kali makan.")
            p = ss.profil
            tujuan_txt = "Diet (Turun BB)" if ss.user["tujuan"] < 0 else ("Naikkan BB" if ss.user["tujuan"] > 0 else "Jaga BB")
            st.subheader(f"2. Rekomendasi Menu ({tujuan_txt})")
            st.info(f"🎯 Target harianmu: **{p['target']} kkal** (IMT: {p['imt']:.1f} - {status_imt(p['imt'])}). "
                    f"Pilih **1 menu** untuk setiap waktu makan di bawah ini:")

            # Beri tahu bila ada bahan favorit yang tidak muncul pada rekomendasi manapun.
            if ss.user["suka"]:
                tampil = {b for w in daftar_waktu for d in kand[w["id"]]["daftar"] for b in d["m"]["bahan"]}
                hilang = [b for b in ss.user["suka"] if b not in tampil]
                if hilang:
                    st.info("Bahan favorit yang belum muncul: **" + ", ".join(hilang) + "**. Bahan favorit memengaruhi "
                            "urutan rekomendasi, tetapi menu tetap harus lolos alergi, kondisi kesehatan, pantangan, "
                            "anggaran, dan batas kalori. Kemungkinan belum ada menu dengan bahan itu yang memenuhi syarat.")

            for w in daftar_waktu:
                k = kand[w["id"]]
                dipilih = ss.pilihan.get(w["id"])
                status_w = f"✅ Terpilih: {dipilih['m']['nama']}" if dipilih else "⏳ Belum dipilih"

                st.markdown(f"### 🕒 {w['nama']} · Target ~{round(w['tKkal'])} kkal ({status_w})")

                daftar = list(k["daftar"])
                if dipilih and all(d["i"] != dipilih["i"] for d in daftar):
                    daftar.append({"i": dipilih["i"], "m": dipilih["m"],
                                   "s": skor_menu(dipilih["m"], ss.user, k["tKkal"], ss.bobot)})

                if not daftar:
                    st.error("Tidak ada menu yang cocok dengan filter alergi/budgetmu di waktu ini. Coba longgarkan budget di Profil.")
                    continue

                for d in daftar:
                    m, s, i = d["m"], d["s"], d["i"]
                    terpilih = bool(dipilih) and dipilih["i"] == i
                    with st.container(border=True):
                        a, b = st.columns([4, 1])
                        porsi = f" (Porsi ×{fmt(m['mult'])})" if m["mult"] != 1 else ""
                        a.markdown(f"**{m['nama']}**{porsi}" + ("  ✅ **DIPILIH**" if terpilih else ""))
                        a.markdown(tag_html(m), unsafe_allow_html=True)
                        b.markdown(f"Cocok **{s['total'] * 100:.0f}%**")

                        st.caption(
                            f"🔥 **{fmt(m['kkal'])} kkal** · 🥩 Protein {fmt(m['protein'])}g · "
                            f"🍚 Karbo {fmt(m['karbo'])}g · 🥑 Lemak {fmt(m['lemak'])}g · "
                            f"🥬 Serat {fmt(m['serat'])}g · 💰 Rp{fmt(m['harga'])}.000"
                        )
                        st.markdown(" · ".join([f"✨ *{teks}*" for teks in alasan(m, ss.user, s)]))

                        c1, c2, c3 = st.columns([2, 1, 1])
                        c1.button(
                            "✅ Sudah Dipilih" if terpilih else f"Pilih untuk {w['nama']}",
                            key=f"pilih_{w['id']}_{i}",
                            type="primary" if not terpilih else "secondary",
                            on_click=aksi_pilih,
                            args=(w["id"], i, m, s["total"], w["nama"]),
                            disabled=terpilih,
                        )
                        c2.button("👍 Suka", key=f"suka_{w['id']}_{i}", on_click=aksi_umpan, args=(i, +1, m["nama"]))
                        c3.button("👎 Kurang", key=f"kurang_{w['id']}_{i}", on_click=aksi_umpan, args=(i, -1, m["nama"]))

            st.divider()
            pilihan_aktif = {k: v for k, v in ss.pilihan.items() if any(w["id"] == k for w in daftar_waktu)}
            t_skrg = jumlahkan(pilihan_aktif, daftar_waktu)

            with st.container(border=True):
                st.markdown("### 📋 Ringkasan Pilihanmu Sejauh Ini")
                col_sum1, col_sum2 = st.columns([2, 1])
                with col_sum1:
                    st.write(f"Waktu makan terisi: **{t_skrg['n']} dari {len(daftar_waktu)}** | "
                             f"Total kalori terpilih: **{round(t_skrg['kkal'])} / {round(pool)} kkal**")
                    if t_skrg["n"] > 0:
                        daftar_nama = [f"{w['nama']}: **{pilihan_aktif[w['id']]['m']['nama']}**"
                                       for w in daftar_waktu if w["id"] in pilihan_aktif]
                        st.caption(" • ".join(daftar_nama))
                with col_sum2:
                    if t_skrg["n"] > 0:
                        st.button(
                            "📊 Lihat Hasil & Analisis Gizi ➡️",
                            type="primary",
                            on_click=pindah_tab,
                            args=("hasil",),
                        )
                    else:
                        st.info("Pilih minimal 1 menu di atas untuk melihat hasil.")


# ---------------------------------------------------------------------------
# TAB 4: HASIL & EVALUASI GIZI
# ---------------------------------------------------------------------------
elif nav == "hasil":
    if not ss.user:
        st.warning("Isi profil terlebih dahulu.")
        st.button("⬅️ Ke Halaman Profil", type="primary", on_click=pindah_tab, args=("profil",))
    elif not ss.pilihan:
        st.warning("Kamu belum memilih menu makanan.")
        st.button("⬅️ Pilih Menu Dulu", type="primary", on_click=pindah_tab, args=("menu",))
    else:
        pool, daftar_waktu, _ = hasil_rekom(MENU, ss.user, ss.profil, ss.bobot)
        pilihan = {k: v for k, v in ss.pilihan.items() if any(w["id"] == k for w in daftar_waktu)}
        t = jumlahkan(pilihan, daftar_waktu)

        if not t["n"]:
            st.info("Belum ada menu aktif yang dipilih.")
            st.button("⬅️ Pilih Menu", on_click=pindah_tab, args=("menu",))
        else:
            rows = evaluasi(t, ss.user, ss.profil)
            masalah = [r for r in rows if r["st"] != "ok"]
            skor_rata = round(t["skor"] / t["n"] * 100)
            lengkap = t["n"] == len(daftar_waktu)

            st.subheader("3. Hasil Rencana Makan & Analisis Gizi")
            if not lengkap:
                st.warning(f"Catatan: Kamu baru memilih {t['n']} dari {len(daftar_waktu)} jadwal makan hari ini.")

            kiri, kanan = st.columns(2)
            with kiri.container(border=True):
                st.markdown("**🍽️ Daftar Menu Pilihanmu**")
                a1, a2 = st.columns([1, 2])
                a1.markdown(ring_html(t["kkal"] / t["tTarget"] if t["tTarget"] else 0, round(t["kkal"]),
                                      f"dari {round(t['tTarget'])} kkal"), unsafe_allow_html=True)
                with a2:
                    total_harga = 0
                    for w in daftar_waktu:
                        if w["id"] in pilihan:
                            mm = pilihan[w["id"]]["m"]
                            total_harga += mm["harga"]
                            st.markdown(f'{titik_html(mm)}<b>{w["nama"]}</b> · {mm["nama"]}<br>'
                                        f'<span style="opacity:.7;font-size:.82rem">{fmt(mm["kkal"])} kkal · porsi ×{fmt(mm["mult"])} · Rp{fmt(mm["harga"])}.000</span>',
                                        unsafe_allow_html=True)
                    st.markdown(f"**Estimasi total biaya: Rp{total_harga}.000**")

            with kanan.container(border=True):
                st.markdown("**💡 Kesimpulan & Saran**")
                if not masalah:
                    st.success("Mantap! Rencana makanmu sudah seimbang dan sesuai dengan target kalori serta batas gizimu.")
                else:
                    st.warning(f"Ada {len(masalah)} catatan gizi yang bisa dioptimalkan:")
                    for r in masalah:
                        st.markdown(f"- **{r['nama']}:** {r['pesan']}")
                st.caption(f"Tingkat kecocokan menu dengan profilmu: **{skor_rata}%**")

            with st.container(border=True):
                st.markdown("**📊 Rincian Kecukupan Gizi**")
                KET = {"ok": "Pas / Aman", "warn": "Mendekati Batas", "bad": "Perlu Disesuaikan"}
                for r in rows:
                    c1, c2, c3 = st.columns([2, 4, 1.6])
                    c1.markdown(f"**{r['nama']}**  \n<span style='opacity:.7;font-size:.82rem'>{r['label']}</span>",
                                unsafe_allow_html=True)
                    c2.progress(min(1.0, float(r["rasio"])))
                    c3.markdown(f"{IKON[r['st']]} {KET[r['st']]}")

            baris = []
            for w in daftar_waktu:
                if w["id"] in pilihan:
                    m = pilihan[w["id"]]["m"]
                    baris.append({"Waktu": w["nama"], "Menu": m["nama"], "Porsi": f"×{fmt(m['mult'])}",
                                  "Kalori (kkal)": m["kkal"], "Protein (g)": m["protein"], "Lemak (g)": m["lemak"],
                                  "Karbo (g)": m["karbo"], "Serat (g)": m["serat"],
                                  "Natrium (mg)": m["natrium"], "Gula (g)": m["gula"], "Harga (rb)": m["harga"]})
            df = pd.DataFrame(baris)
            with st.expander("📄 Lihat Tabel Lengkap Kandungan Gizi"):
                st.dataframe(df, hide_index=True, width="stretch")

            tgl_simpan = st.date_input("📅 Simpan rencana ini untuk tanggal", value=hari_ini(), format="DD/MM/YYYY",
                                       key="tgl_simpan")
            item = buat_item(tgl_simpan, t, rows, pilihan, daftar_waktu, ss.user, ss.profil)
            if any(r["tanggal"] == item["tanggal"] for r in ss.riwayat):
                st.caption("Sudah ada rencana di tanggal ini. Menyimpan akan menggantinya.")

            st.write("")
            b1, b2, b3, b4 = st.columns(4)
            b1.button("💾 Simpan ke Kalender", type="primary", on_click=aksi_simpan_rencana, args=(item,))
            b2.button("🔄 Ganti Pilihan Menu", on_click=pindah_tab, args=("menu",))
            b3.download_button("📥 Unduh CSV", df.to_csv(index=False).encode("utf-8"),
                               file_name="rencana_makan.csv", mime="text/csv", width="stretch")
            b4.button("🏠 Ke Beranda", on_click=pindah_tab, args=("beranda",))


# ---------------------------------------------------------------------------
# TAB 5: KALENDER & RIWAYAT RENCANA
# ---------------------------------------------------------------------------
elif nav == "kalender":
    st.subheader("📅 Kalender & Riwayat Rencana Makan")
    st.caption("Simpan rencana dari tab Hasil, lalu pantau jadwal mulai hari ini dan seterusnya serta riwayat per tanggal.")

    today = hari_ini()
    tahun, bulan, dipilih = ss.kal_tahun, ss.kal_bulan, ss.kal_tanggal
    nama_bulan = BULAN[bulan - 1]
    peta = {r["tanggal"]: r for r in ss.riwayat}

    # --- navigasi bulan (satu baris) ---
    try:
        baris_nav = st.container(horizontal=True, vertical_alignment="center")
    except TypeError:
        baris_nav = st.container()
    with baris_nav:
        st.button("◀", on_click=geser_bulan, args=(-1,), key="bulan_mundur", help="Bulan sebelumnya")
        st.markdown(f"**{nama_bulan} {tahun}**")
        st.button("▶", on_click=geser_bulan, args=(1,), key="bulan_maju", help="Bulan berikutnya")
        st.button(f"Hari ini ({today.day} {BULAN[today.month - 1][:3]})", on_click=ke_hari_ini, key="ke_hari_ini")

    # --- kalender bulanan ---
    st.markdown(kalender_html(tahun, bulan, peta, dipilih), unsafe_allow_html=True)
    st.markdown(
        '<div style="font-size:.8rem;margin:6px 0 10px">'
        + " &nbsp; ".join(f'<span style="color:{WARNA_STATUS[k]}">●</span> {LABEL_STATUS[k]}' for k in WARNA_STATUS)
        + ' &nbsp; <span style="outline:2px solid #1f6f54;padding:0 4px;border-radius:4px">Hari ini</span></div>',
        unsafe_allow_html=True,
    )

    # --- pilih tanggal untuk dilihat ---
    if "kal_input" not in ss:
        ss.kal_input = ss.kal_tanggal
    st.date_input("Lihat rencana pada tanggal", key="kal_input", format="DD/MM/YYYY", on_change=sinkron_tanggal)

    # --- ringkasan bulan ---
    bulan_ini = [r for r in ss.riwayat if r["tanggal"].startswith(f"{tahun:04d}-{bulan:02d}")]
    hari_dalam_bulan = calendar.monthrange(tahun, bulan)[1]
    if bulan_ini:
        rata = sum(r["kkal"] for r in bulan_ini) / len(bulan_ini)
        rata_target = sum(r["target"] for r in bulan_ini) / len(bulan_ini)
        n_pas = sum(1 for r in bulan_ini if r["status"] == "pas")
        kotak = "".join(
            f'<div style="flex:1;text-align:center;padding:8px 4px;border-radius:12px;background:rgba(127,127,127,.12)">'
            f'<div style="font-size:.72rem;opacity:.7">{n}</div><b>{v}</b></div>'
            for n, v in [("Hari terisi", f"{len(bulan_ini)}/{hari_dalam_bulan}"),
                         ("Rata-rata kalori", f"{rata:.0f} / {rata_target:.0f}"),
                         ("Sesuai target", f"{n_pas} hari")]
        )
        st.markdown(f'<div style="display:flex;gap:8px;margin:4px 0">{kotak}</div>', unsafe_allow_html=True)
    else:
        st.caption("Belum ada rencana tersimpan pada bulan ini.")

    # --- detail tanggal terpilih ---
    st.markdown("---")
    r = peta.get(dipilih.isoformat())
    if r:
        tampil_detail(r)
        st.button("🗑️ Hapus rencana tanggal ini", on_click=aksi_hapus_tanggal, args=(r["tanggal"],),
                  key="hapus_tanggal")
    else:
        st.info(f"Belum ada rencana untuk {fmt_tanggal(dipilih)}.")
        c1, c2 = st.columns(2)
        c1.button("🍽️ Buat Rencana Baru", type="primary", on_click=pindah_tab, args=("menu" if ss.profil else "profil",),
                  key="buat_baru")
        if ss.pilihan:
            c2.button("📊 Lihat Hasil Saat Ini", on_click=pindah_tab, args=("hasil",), key="lihat_hasil_kal")

    # --- tabel kalender: hari ini dan seterusnya ---
    st.markdown("---")
    st.markdown("#### 🗓️ Tabel Kalender: Hari Ini & Seterusnya")
    st.caption(f"Acuan hari ini: **{fmt_tanggal(today)}**.")

    kol_rentang, kol_buka = st.columns([2, 2])
    rentang_hari = kol_rentang.selectbox(
        "Rentang hari ke depan",
        [7, 14, 21, 30],
        index=1,
        format_func=lambda x: f"Hari ini + {x - 1} hari ke depan ({x} hari)",
        key="rentang_kalender_depan",
    )

    df_jadwal = tabel_jadwal_mendatang(peta, today, jumlah_hari=rentang_hari)
    st.dataframe(df_jadwal, hide_index=True, width="stretch")

    opsi_tgl_depan = [today + timedelta(days=i) for i in range(rentang_hari)]
    default_idx = opsi_tgl_depan.index(dipilih) if dipilih in opsi_tgl_depan else 0
    tgl_depan_pilihan = kol_buka.selectbox(
        "Loncat ke tanggal pada tabel",
        opsi_tgl_depan,
        index=default_idx,
        format_func=lambda d: f"{d.isoformat()} ({HARI_PENDEK[d.weekday()]}) — {'Ada rencana' if d.isoformat() in peta else 'Kosong'}",
        key="loncat_tgl_depan",
    )
    if tgl_depan_pilihan != dipilih:
        pilih_tanggal_kalender(tgl_depan_pilihan)
        st.rerun()

    # --- riwayat lengkap & penampil per tanggal ---
    st.markdown("---")
    st.markdown(f"#### 📜 Riwayat per Tanggal ({len(ss.riwayat)} rencana tersimpan)")
    if ss.riwayat:
        urut_riwayat = sorted(ss.riwayat, key=lambda item: item["tanggal"], reverse=True)
        daftar_tgl_riwayat = [item["tanggal"] for item in urut_riwayat]

        f_col1, f_col2 = st.columns([2, 2])
        filter_status = f_col1.selectbox(
            "Filter status riwayat",
            ["semua", "pas", "hampir", "perlu"],
            format_func=lambda k: "Semua status" if k == "semua" else LABEL_STATUS[k],
            key="filter_status_riwayat",
        )
        riwayat_tersaring = (
            urut_riwayat
            if filter_status == "semua"
            else [item for item in urut_riwayat if item["status"] == filter_status]
        )

        tgl_riwayat_pilihan = f_col2.selectbox(
            "Pilih tanggal dari riwayat untuk melihat rincian",
            daftar_tgl_riwayat,
            index=daftar_tgl_riwayat.index(dipilih.isoformat()) if dipilih.isoformat() in daftar_tgl_riwayat else 0,
            format_func=lambda iso: fmt_tanggal(date.fromisoformat(iso)),
            key="pilih_tgl_riwayat",
        )
        if tgl_riwayat_pilihan != dipilih.isoformat():
            pilih_tanggal_kalender(date.fromisoformat(tgl_riwayat_pilihan))
            st.rerun()

        if riwayat_tersaring:
            st.dataframe(riwayat_tabel(riwayat_tersaring), hide_index=True, width="stretch")
        else:
            st.caption("Tidak ada riwayat dengan status filter tersebut.")

        with st.expander("🔎 Rincian Menu & Nutrisi Tanggal Riwayat Terpilih"):
            item_riwayat_aktif = peta.get(tgl_riwayat_pilihan)
            if item_riwayat_aktif:
                tampil_detail(item_riwayat_aktif)

        d1, d2 = st.columns(2)
        d1.download_button("📥 Unduh Riwayat (CSV)", riwayat_tabel().to_csv(index=False).encode("utf-8"),
                           file_name="riwayat_rencana_makan.csv", mime="text/csv", width="stretch")
        d2.download_button("💾 Cadangkan Riwayat (JSON)",
                           json.dumps({"versi": 1, "riwayat": ss.riwayat}, ensure_ascii=False, indent=1).encode("utf-8"),
                           file_name="cadangan_riwayat.json", mime="application/json", width="stretch")
        with st.expander("🗑️ Hapus seluruh riwayat"):
            yakin = st.checkbox("Saya yakin ingin menghapus semua riwayat", key="yakin_hapus")
            st.button("Hapus Semua", on_click=aksi_hapus_riwayat, disabled=not yakin, key="hapus_semua")
    else:
        st.caption("Belum ada riwayat. Simpan rencana dari tab Hasil & Gizi.")

    # --- pulihkan dari cadangan ---
    with st.expander("♻️ Pulihkan riwayat dari file cadangan"):
        st.caption("Riwayat disimpan sementara selama halaman terbuka. Agar tidak hilang saat halaman dimuat ulang, "
                   "unduh cadangan (JSON) lalu unggah di sini lain kali.")
        berkas = st.file_uploader("File cadangan (.json)", type="json", key=f"unggah_{ss.unggah_ver}")
        if berkas is not None:
            if berkas.size > 1_000_000:
                st.error("File terlalu besar (maksimal 1 MB).")
            else:
                try:
                    isi = json.loads(berkas.getvalue().decode("utf-8"))
                    baru = [b for b in (bersihkan_item(x) for x in isi.get("riwayat", [])) if b]
                except Exception:
                    baru = []
                if baru:
                    gabung_riwayat(baru)
                    ss.unggah_ver += 1
                    st.toast(f"♻️ {len(baru)} rencana dipulihkan.", icon="✅")
                    st.rerun()
                else:
                    st.error("File tidak valid atau tidak berisi riwayat.")


# ---------------------------------------------------------------------------
# TAB 6: EVALUASI SKRIPSI (TERSEMBUNYI UNTUK PENGGUNA UMUM)
# ---------------------------------------------------------------------------
elif nav == "evaluasi":
    st.subheader("Evaluasi Sistem (Mode Penelitian)")
    st.markdown("### A. Uji Performa Algoritma")
    if st.button("Jalankan Uji Skenario"):
        ss.hasil_uji = pd.DataFrame(jalankan_uji(MENU))
    if ss.hasil_uji is not None:
        st.dataframe(ss.hasil_uji, hide_index=True, width="stretch")
        st.download_button("Unduh Hasil Uji (CSV)", ss.hasil_uji.to_csv(index=False).encode("utf-8"),
                           file_name="hasil_uji_skenario.csv", mime="text/csv")

    st.markdown("### B. Kuesioner SUS Responden")
    with st.form("form_sus", clear_on_submit=True):
        jawab = [st.radio(f"{i + 1}. {q}", [1, 2, 3, 4, 5], index=None, horizontal=True, key=f"sus_{i}")
                 for i, q in enumerate(SUS)]
        st.markdown("**Pertanyaan Tambahan**")
        ekstra = [st.radio(f"T{i + 1}. {q}", [1, 2, 3, 4, 5], index=None, horizontal=True, key=f"ex_{i}")
                  for i, q in enumerate(EXTRA)]
        kirim_sus = st.form_submit_button("Kirim Jawaban SUS", type="primary")

    if kirim_sus:
        if None in jawab or None in ekstra:
            st.error("Mohon jawab semua pernyataan.")
        else:
            skor = simpan_responden(jawab, ekstra)
            st.success(f"Terima kasih! Skor SUS: {skor:.1f} ({interpretasi_sus(skor)}).")

    resp = muat_responden()
    if resp:
        skor_semua = [float(r["skor_SUS"]) for r in resp]
        rata = sum(skor_semua) / len(skor_semua)
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Responden", len(resp))
        c2.metric("Rata-rata Skor SUS", f"{rata:.1f}")
        c3.metric("Kategori", interpretasi_sus(rata))
        st.download_button("Unduh Data Responden (CSV)", pd.DataFrame(resp).to_csv(index=False).encode("utf-8"),
                           file_name="sus_responden.csv", mime="text/csv")

# ---------------------------------------------------------------------------
# FOOTER BERSIH + TOMBOL TOGGLE MODE PENELITIAN
# ---------------------------------------------------------------------------
st.divider()
f_kiri, f_kanan = st.columns([4, 1])
f_kiri.caption(
    "Catatan: Kalkulasi kalori dan gizi ini adalah alat bantu edukasi gaya hidup sehat, "
    "bukan pengganti konsultasi dokter atau ahli gizi."
)
if f_kanan.checkbox("Mode Peneliti", value=mode_penelitian, key="buka_penelitian"):
    if not mode_penelitian:
        st.rerun()

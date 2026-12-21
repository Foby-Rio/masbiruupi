import heapq

DAFTAR_SIMPUL = [
    ("v0", "Gerbang Utama UPI CIBIRU", "Titik Awal Kampus"),
    ("v1", "Gateball UPI CIBIRU", "Titik Awal Kampus"),
    ("v2", "Masjid As - Sakinah", "Masjid Kampus"),
    ("v3", "Masjid Ahadiat Noor", "Masjid Sekitar Kampus"),
    ("v4", "Masjid Al - Murtadho", "Masjid Sekitar Kampus"),
    ("v5", "Masjid Al Hidayah", "Masjid Sekitar Kampus"),
    ("v6", "Masjid Al Kautsar", "Masjid Sekitar Kampus"),
    ("v7", "Masjid Al Sahidah", "Masjid Sekitar Kampus"),
    ("v8", "Masjid Al-Amanah", "Masjid Sekitar Kampus"),
    ("v9", "Masjid Al-Fattah", "Masjid Sekitar Kampus"),
    ("v10", "Masjid Al-Mubarok", "Masjid Sekitar Kampus"),
    ("v11", "Masjid At Taqwa Cibiru Indah", "Masjid Sekitar Kampus"),
    ("v12", "Masjid Attibyan", "Masjid Sekitar Kampus"),
    ("v13", "Masjid Baitul Muttaqien Cinunuk", "Masjid Sekitar Kampus"),
    ("v14", "Masjid Istiqomah", "Masjid Sekitar Kampus"),
    ("v15", "Masjid Jami Al Husna", "Masjid Sekitar Kampus"),
    ("v16", "Masjid Jami Al Wustho", "Masjid Sekitar Kampus"),
    ("v17", "Masjid Jami' Nurul Hidayah", "Masjid Sekitar Kampus"),
    ("v18", "Masjid Ummatulbarokah", "Masjid Sekitar Kampus"),
    ("v19", "Mesjid Almuawanah Alihsan", "Masjid Sekitar Kampus"),
]

DAFTAR_SISI = [
    ("v3", "v0", 430.3), ("v3", "v4", 335.7), ("v3", "v5", 298.8), ("v3", "v6", 377.1),
    ("v3", "v2", 589.9), ("v3", "v11", 390.3), ("v3", "v12", 728.5), ("v3", "v18", 514.0),
    ("v1", "v0", 134.0), ("v1", "v9", 405.3), ("v1", "v2", 337.6), ("v1", "v12", 476.3),
    ("v1", "v13", 294.2), ("v1", "v14", 72.7), ("v0", "v6", 288.9), ("v0", "v2", 185.8),
    ("v0", "v13", 334.6), ("v4", "v5", 168.3), ("v4", "v7", 335.0), ("v4", "v15", 483.3),
    ("v4", "v18", 337.1), ("v5", "v11", 182.3), ("v6", "v11", 658.4), ("v6", "v13", 281.4),
    ("v7", "v15", 178.9), ("v7", "v17", 132.5), ("v7", "v18", 15.9), ("v8", "v9", 406.2),
    ("v8", "v10", 594.4), ("v8", "v12", 463.6), ("v8", "v16", 475.7), ("v8", "v17", 79.2),
    ("v9", "v10", 653.3), ("v9", "v12", 817.9), ("v9", "v14", 350.5), ("v9", "v19", 624.0),
    ("v10", "v16", 163.2), ("v10", "v19", 34.8), ("v2", "v12", 226.4), ("v12", "v17", 384.4),
    ("v12", "v18", 397.0), ("v13", "v14", 303.3), ("v15", "v16", 170.6), ("v15", "v17", 311.4),
    ("v16", "v17", 396.5), ("v16", "v19", 167.2), ("v17", "v18", 130.4),
]


def bangun_graf():
    info_simpul = {
        id_simpul: {"nama": nama, "kategori": kategori}
        for id_simpul, nama, kategori in DAFTAR_SIMPUL
    }
    graf_tetangga = {id_simpul: {} for id_simpul in info_simpul}

    for simpul_pertama, simpul_kedua, jarak_meter in DAFTAR_SISI:
        graf_tetangga[simpul_pertama][simpul_kedua] = jarak_meter
        graf_tetangga[simpul_kedua][simpul_pertama] = jarak_meter

    return graf_tetangga, info_simpul


def hitung_dijkstra_semua(graf_tetangga, simpul_asal):
    if simpul_asal not in graf_tetangga:
        raise ValueError("ID simpul tidak ditemukan. Gunakan v0 sampai v19.")

    jarak_terpendek = {simpul_asal: 0.0}
    pendahulu = {}
    antrean_prioritas = [(0.0, simpul_asal)]

    while antrean_prioritas:
        jarak_saat_ini, simpul_aktif = heapq.heappop(antrean_prioritas)
        if jarak_saat_ini > jarak_terpendek.get(simpul_aktif, float("inf")):
            continue

        for simpul_tetangga, bobot_sisi in graf_tetangga[simpul_aktif].items():
            jarak_baru = round(jarak_saat_ini + bobot_sisi, 4)
            if jarak_baru < jarak_terpendek.get(simpul_tetangga, float("inf")):
                jarak_terpendek[simpul_tetangga] = jarak_baru
                pendahulu[simpul_tetangga] = simpul_aktif
                heapq.heappush(antrean_prioritas, (jarak_baru, simpul_tetangga))

    return jarak_terpendek, pendahulu


def susun_lintasan(pendahulu, simpul_tujuan):
    lintasan = []
    simpul_telusur = simpul_tujuan
    while simpul_telusur is not None:
        lintasan.append(simpul_telusur)
        simpul_telusur = pendahulu.get(simpul_telusur)
    lintasan.reverse()
    return lintasan


def cari_masjid_alternatif(graf_tetangga, info_simpul, simpul_asal, jumlah_maksimal=5):
    jarak_terpendek, pendahulu = hitung_dijkstra_semua(graf_tetangga, simpul_asal)

    daftar_kandidat = []
    for id_simpul, detail in info_simpul.items():
        if id_simpul == simpul_asal or detail["kategori"] == "Titik Awal Kampus":
            continue
        daftar_kandidat.append((
            round(jarak_terpendek[id_simpul], 1),
            id_simpul,
            susun_lintasan(pendahulu, id_simpul),
        ))

    daftar_kandidat.sort(key=lambda item: (item[0], int(item[1][1:])))
    jarak_terdekat = daftar_kandidat[0][0]

    return [
        {
            "peringkat": nomor,
            "id_masjid": id_masjid,
            "nama_masjid": info_simpul[id_masjid]["nama"],
            "jarak_meter": jarak_meter,
            "selisih_meter": round(jarak_meter - jarak_terdekat, 1),
            "lintasan": lintasan,
        }
        for nomor, (jarak_meter, id_masjid, lintasan) in enumerate(daftar_kandidat[:jumlah_maksimal], 1)
    ]


def tampilkan_daftar_simpul(info_simpul):
    print("\nDaftar Lokasi:")
    for id_simpul, detail in info_simpul.items():
        print(f"{id_simpul} - {detail['nama']} ({detail['kategori']})")


def tampilkan_hasil_alternatif(info_simpul, simpul_asal, daftar_alternatif):
    print(f"\nTop 5 masjid terdekat dari {simpul_asal} ({info_simpul[simpul_asal]['nama']}):")
    for item in daftar_alternatif:
        jalur = " -> ".join(item["lintasan"])
        print(f"{item['peringkat']}. {item['nama_masjid']} ({item['id_masjid']}) - {item['jarak_meter']} m (+{item['selisih_meter']} m)")
        print(f"   Rute: {jalur}")


def jalankan_program():
    graf_tetangga, info_simpul = bangun_graf()
    tampilkan_daftar_simpul(info_simpul)

    while True:
        simpul_asal = input("\nMasukkan ID lokasi (v0-v19, atau 0 untuk keluar): ").strip().lower()
        if simpul_asal in ("0", "keluar", "exit"):
            break
        if simpul_asal not in info_simpul:
            print("ID simpul tidak valid. Gunakan v0 sampai v19.")
            continue

        daftar_alternatif = cari_masjid_alternatif(graf_tetangga, info_simpul, simpul_asal)
        tampilkan_hasil_alternatif(info_simpul, simpul_asal, daftar_alternatif)


if __name__ == "__main__":
    jalankan_program()

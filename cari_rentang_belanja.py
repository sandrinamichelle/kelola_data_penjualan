# Daftar tetap sama urutan dan nama
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Tentukan batas yang mau dicari: minimal 80, maksimal 95
batas_bawah = 80
batas_atas = 95

print("🎯 DAFTAR PEMBELI AKTIF: Belanja antara 80 - 95 ribu")
print("-" * 45)

jumlah_aktif = 0
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if batas_bawah <= belanja <= batas_atas:
        print(f"✅ {nama} ➡️ Belanja: {belanja} ribu ✅ MASUK KELOMPOK")
        jumlah_aktif += 1

print("-" * 45)
print(f"👥 Jumlah pembeli aktif: {jumlah_aktif} orang")

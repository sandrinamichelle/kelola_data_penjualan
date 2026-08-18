# Daftar nama bersih, urutan seragam
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Hitung patokan rata-rata
rata_rata = sum(jumlah_belanja) / len(jumlah_belanja)

print("📋 Laporan Lengkap & Status Pelanggan:")
print(f"⚖️ Rata-rata belanja: {rata_rata:.1f}\n")

# Beri keterangan status satu per satu jelas
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if belanja > rata_rata:
        status = "⭐ PELANGGAN UTAMA"
    else:
        status = "💛 PELANGGAN SETIA"
    print(f"{nama} ➡️ Belanja: {belanja} | {status}")

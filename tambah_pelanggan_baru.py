# Mulai dari daftar yang sudah ada
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# ✨ Tambah pelanggan baru sekarang
nama_baru = "Bayu"
belanja_baru = 85

# Masukkan ke dalam daftar
daftar_nama.append(nama_baru)
jumlah_belanja.append(belanja_baru)

# Hitung ulang semuanya otomatis
total_baru = sum(jumlah_belanja)
rata2_baru = total_baru / len(jumlah_belanja)

print("📋 DAFTAR SUDAH DITAMBAH PELANGGAN BARU:")
print("-" * 40)
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    print(f"✅ {nama} ➡️ Belanja: {belanja} ribu")
print("-" * 40)
print(f"📊 Total sekarang: {total_baru} ribu rupiah")
print(f"⚖️ Rata-rata baru: {rata2_baru:.1f} ribu rupiah")

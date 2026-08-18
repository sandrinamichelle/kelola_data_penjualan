# Daftar pelanggan yang sudah rapi
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Hitung semua angka penting
total = sum(jumlah_belanja)
rata_rata = total / len(jumlah_belanja)
tertinggi = max(jumlah_belanja)
terendah = min(jumlah_belanja)

# Cari siapa nama yang belanja paling banyak & paling sedikit
nama_tertinggi = daftar_nama[jumlah_belanja.index(tertinggi)]
nama_terendah = daftar_nama[jumlah_belanja.index(terendah)]

print("📈 RINGKASAN LENGKAP DATA BELANJA 📉")
print("=" * 40)
print(f"👥 Jumlah Pelanggan : {len(daftar_nama)} orang")
print(f"💰 Total Pendapatan  : {total} ribu rupiah")
print(f"⚖️ Rata-rata Belanja : {rata_rata:.1f} ribu rupiah")
print("-" * 40)
print(f"🥇 Terbanyak: {nama_tertinggi} ➡️ {tertinggi} ribu rupiah")
print(f"📉 Terkecil : {nama_terendah} ➡️ {terendah} ribu rupiah")
print("=" * 40)
print("✅ Semua terangkum lengkap rapi!")

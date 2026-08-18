# Daftar seragam yang sudah kita pakai
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Hitung patokan rata-rata dulu
rata_rata = sum(jumlah_belanja) / len(jumlah_belanja)

# Pilih kelompok pelanggan utama
pelanggan_utama = [belanja for belanja in jumlah_belanja if belanja > rata_rata]

# Hitung berapa persennya dari keseluruhan
jumlah_semua = len(daftar_nama)
jumlah_utama = len(pelanggan_utama)
persen_utama = (jumlah_utama / jumlah_semua) * 100

print("📊 LAPORAN PERSENTASE PELANGGAN UTAMA:")
print(f"⚖️ Rata-rata belanja: {rata_rata:.1f}")
print(f"👥 Jumlah seluruh pelanggan: {jumlah_semua} orang")
print(f"⭐ Jumlah pelanggan utama: {jumlah_utama} orang")
print(f"💯 Persentase: {persen_utama:.1f} % dari seluruh pelanggan")

# Panggil alat bawaan yang bisa ambil tanggal hari ini
from datetime import date

# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Ambil tanggal hari ini secara otomatis
hari_ini = date.today()

print("📅 LAPORAN LENGKAP PENJUALAN")
print(f"🗓️ Tanggal: {hari_ini}")
print("=" * 40)

total = sum(jumlah_belanja)
rata = total / len(jumlah_belanja)

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    print(f"✅ {nama} ➡️ Belanja: {belanja} ribu rupiah")

print("-" * 40)
print(f"💰 Total Pendapatan: {total} ribu rupiah")
print(f"⚖️ Rata-rata per orang: {rata:.1f} ribu rupiah")
print("=" * 40)
print("✅ Laporan selesai dicatat lengkap dengan tanggalnya!")

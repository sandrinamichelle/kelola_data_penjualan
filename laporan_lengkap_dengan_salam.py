# Tetap sertakan tanggal hari ini
from datetime import date

# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

hari_ini = date.today()
total = sum(jumlah_belanja) * 1000
rata = total / len(jumlah_belanja)

print("🛍️ LAPORAN PENJUALAN HARIAN TOKO KITA")
print(f"📅 Tanggal: {hari_ini}")
print("=" * 45)

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    nilai = belanja * 1000
    print(f"✅ {nama} ➡️ Belanja: Rp {nilai:,.0f}")

print("-" * 45)
print(f"💰 Total Pendapatan Hari Ini: Rp {total:,.0f}")
print(f"⚖️ Rata-rata Belanja: Rp {rata:,.0f}")
print("=" * 45)
# Tambah ucapan manis yang tulus
print("\n💐 Terima kasih banyak atas kunjungan dan dukunganmu!")
print("🙏 Semoga sehat selalu dan selamat beraktivitas kembali!")
print("✨ Kami tunggu kedatanganmu lagi di lain hari!")

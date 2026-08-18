# Panggil ambil tanggal hari ini juga biar lengkap
from datetime import date

# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

hari_ini = date.today()
total = sum(jumlah_belanja) * 1000 # kali seribu jadi nilai rupiah asli
rata = total / len(jumlah_belanja)

print("💳 LAPORAN PENJUALAN - ANGKA MUDAH DIBACA")
print(f"📅 Tanggal: {hari_ini}")
print("=" * 45)

# Pakai titik pemisah ribuan rapi
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    nilai_rupiah = belanja * 1000
    print(f"✅ {nama} ➡️ Rp {nilai_rupiah:,.0f}")

print("-" * 45)
print(f"💰 TOTAL PENDAPATAN: Rp {total:,.0f}")
print(f"⚖️ RATA-RATA PER ORANG: Rp {rata:,.0f}")
print("=" * 45)
print("✅ Angka rapi, jelas, seperti laporan toko resmi!")

# Daftar tetap sama urutan dan nama
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Jumlahkan semuanya otomatis
total_pendapatan = sum(jumlah_belanja)
rata_rata = total_pendapatan / len(jumlah_belanja)

print("💰 LAPORAN TOTAL SELURUH BELANJA:")
print("-" * 35)
print(f"✅ Jumlah seluruh pelanggan: {len(daftar_nama)} orang")
print(f"💵 TOTAL PENDAPATAN: {total_pendapatan} ribu rupiah")
print(f"⚖️ Rata-rata per orang: {rata_rata:.1f} ribu rupiah")
print("-" * 35)
print("Semua angka terhitung selesai tanpa salah hitung! 🎯")

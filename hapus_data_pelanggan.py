# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Nama yang mau dihapus
nama_hapus = "Andrew"

print(f"🗑️ Sedang menghapus data: {nama_hapus}\n")

# Cari lalu hapus pasangannya sekaligus
berhasil = False
for indeks, nama in enumerate(daftar_nama):
    if nama == nama_hapus:
        # Hapus dari kedua daftar
        del daftar_nama[indeks]
        del jumlah_belanja[indeks]
        berhasil = True
        print(f"✅ Berhasil dihapus bersih!")
        break

if not berhasil:
    print(f"❌ Tidak ditemukan nama: {nama_hapus}")

# Tampilkan keadaan terbaru
print("\n📋 DAFTAR SETELAH DIPERBARUI:")
print("-" * 40)
total = sum(jumlah_belanja)
rata = total / len(jumlah_belanja)
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    print(f"✅ {nama} ➡️ Belanja: {belanja} ribu")
print("-" * 40)
print(f"👥 Jumlah sekarang: {len(daftar_nama)} orang | Total: {total} ribu")

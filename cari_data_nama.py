# Daftar tetap sama persis
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Nama yang mau dicari
nama_cari = "Diana"

print("🔍 CARI DATA PELANGGAN:")
print("-" * 30)

# Periksa satu per satu sampai ketemu
ketemu = False
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if nama == nama_cari:
        print(f"✅ Ditemukan!")
        print(f"👤 Nama: {nama}")
        print(f"🛒 Belanja: {belanja} ribu rupiah")
        ketemu = True
        break # Sudah ketemu, selesai cari

if not ketemu:
    print(f"❌ Nama {nama_cari} tidak ada dalam daftar.")
()
# Contoh ada nama yang tercatat dua kali
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Luis", "Riko", "Andrew", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 60, 80, 55, 50]

print("🔎 Periksa lalu bersihkan nama yang kembar:")
print("-" * 45)

nama_sudah_ada = []
nama_bersih = []
belanja_bersih = []

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if nama not in nama_sudah_ada:
        nama_sudah_ada.append(nama)
        nama_bersih.append(nama)
        belanja_bersih.append(belanja)
        print(f"✅ {nama} ➡️ Masuk tercatat pertama kali")
    else:
        print(f"⚠️ {nama} ➡️ Sudah ada, salinan ini dibersihkan")

# Tampilkan daftar yang sudah bersih rapi
print("\n✨ DAFTAR SUDAH BERSIH TIDAK ADA YANG BERULANG:")
print("-" * 45)
for nama, belanja in zip(nama_bersih, belanja_bersih):
    print(f"💠 {nama} ➡️ Belanja: {belanja} ribu")
print("-" * 45)
print(f"👥 Dari awal {len(daftar_nama)} orang → bersih menjadi {len(nama_bersih)} orang unik")

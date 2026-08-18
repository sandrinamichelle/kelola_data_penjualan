# Daftar yang sudah kita kenal baik
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Mau cari yang huruf depannya huruf A
huruf_awal = "A"

print(f"🔍 Cari nama yang diawali huruf: {huruf_awal}")
print("-" * 35)

# Periksa huruf pertama tiap nama
ada = False
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if nama.startswith(huruf_awal):
        print(f"✅ {nama} ➡️ Belanja: {belanja} ribu")
        ada = True

if not ada:
    print("❌ Tidak ada nama yang diawali huruf itu.")

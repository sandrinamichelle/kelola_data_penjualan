# Daftar tetap sama semua
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Batas syarat dapat kupon: minimal belanja 90
batas_hadiah = 90

print("🎁 DAFTAR PENERIMA KUPON BELANJA ISTIMEWA:")
print("=" * 45)

# Periksa satu per satu berikan tulisan hadiahnya
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if belanja >= batas_hadiah:
        print(f"✅ {nama} | Belanja: {belanja} ribu 🎫 DAPAT KUPON DISKON!")
    else:
        print(f"◻️ {nama} | Belanja: {belanja} ribu — Terima kasih sudah berbelanja!")

# Daftar tetap sama urutan dan nama
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Batas yang kita tentukan: di bawah 80 ribu
batas = 80

print("📉 DAFTAR BELANJA DI BAWAH 80 RIBU:")
print("-" * 40)

hitung = 0
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if belanja < batas:
        print(f"⚠️ {nama} ➡️ Belanja: {belanja} ribu")
        hitung += 1

print("-" * 40)
print(f"👥 Jumlahnya ada: {hitung} orang")

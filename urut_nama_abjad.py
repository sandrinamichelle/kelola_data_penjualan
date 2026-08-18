# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

print("🔤 DAFTAR DIURUT BERDASARKAN ABJAD A-Z:")
print("-" * 40)

# Gabung lalu urut otomatis nama duluan yang disusun abjad
pasangan = list(zip(daftar_nama, jumlah_belanja))
urut_abjad = sorted(pasangan)

for nama, belanja in urut_abjad:
    print(f"✅ {nama} ➡️ Belanja: {belanja} ribu")

# Daftar nama bersih, tidak ada yang kembar
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

# Hitung rata-rata belanja seluruhnya
rata_rata = sum(jumlah_belanja) / len(jumlah_belanja)

# Ambil yang belanjanya di atas rata-rata saja
unggul = [(nama, belanja) for nama, belanja in zip(daftar_nama, jumlah_belanja) if belanja > rata_rata]

print("📊 Laporan Belanja Pelanggan:")
print(f"💸 Rata-rata belanja: {rata_rata:.1f}")
print("\n🌟 Yang belanja DI ATAS RATA-RATA:")
for nama, belanja in unggul:
    print(f"✅ {nama} ➡️ Belanja: {belanja}")
print(f"\nJumlah pelanggan unggul: {len(unggul)} orang")

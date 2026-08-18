# Daftar nama, ada satu yang belum isi angka belanja untuk contoh
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, None, 95, 80, 50] # None artinya BELUM TERISI

print("📋 HASIL PERIKSA KELENGKAPAN DATA:")
print("-" * 40)

lengkap = 0
kurang = 0

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    if belanja is not None:
        print(f"✅ {nama} → Data belanja: {belanja} ribu | SUDAH LENGKAP")
        lengkap += 1
    else:
        print(f"⚠️ {nama} → Belanja: --- | BELUM DIISI ANGKA!")
        kurang += 1

print("-" * 40)
print(f"📊 Ringkasan: Lengkap {lengkap} orang | Masih kurang {kurang} orang")

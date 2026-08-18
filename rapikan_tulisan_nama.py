# Contoh ada tulisan nama belum seragam hurufnya
daftar_nama = ["andrew", "LUIS", "ClArA", "DIANA", "riko", "eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

print("✨ DAFTAR NAMA DIPERINDAH SERAGAM:")
print("-" * 35)

# Ubah tiap nama jadi: Huruf Awal Besar, sisanya kecil rapi
for nama, belanja in zip(daftar_nama, jumlah_belanja):
    nama_rapi = nama.capitalize() # perintah ajaib merapikan huruf otomatis! 💫
    print(f"✅ {nama_rapi} ➡️ Belanja: {belanja} ribu")

# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]

print("🔤 TOTAL KELOMPOK BERDASARKAN HURUF AWAL NAMA:")
print("-" * 45)

# Siapkan tempat kumpulkan tiap huruf
kumpul_huruf = {}

for nama, belanja in zip(daftar_nama, jumlah_belanja):
    huruf = nama[0] # ambil huruf paling depan
    if huruf in kumpul_huruf:
        kumpul_huruf[huruf] += belanja
    else:
        kumpul_huruf[huruf] = belanja

# Tampilkan rapi satu per satu
for huruf, total in kumpul_huruf.items():
    print(f"🔹 Huruf {huruf} ➡️ Seluruhnya: {total} ribu rupiah")

print("-" * 45)
print("✅ Selesai dikelompokkan & dijumlahkan otomatis!")

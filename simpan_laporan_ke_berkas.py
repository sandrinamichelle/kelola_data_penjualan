# Daftar pelanggan kita
daftar_nama = ["Andrew", "Luis", "Clara", "Diana", "Riko", "Eka"]
jumlah_belanja = [75, 90, 88, 95, 80, 50]
total = sum(jumlah_belanja)
rata_rata = total / len(jumlah_belanja)

# Buka & tulis laporan ke berkas bernama laporan_belanja.txt
with open("laporan_belanja.txt", "w") as tulis:
    tulis.write("===== LAPORAN BELANJA PELANGGAN =====\n")
    tulis.write(f"Jumlah pelanggan: {len(daftar_nama)} orang\n")
    tulis.write(f"Total pendapatan: {total} ribu rupiah\n")
    tulis.write(f"Rata-rata belanja: {rata_rata:.1f} ribu rupiah\n\n")
    tulis.write("Rincian masing-masing:\n")
    for nama, belanja in zip(daftar_nama, jumlah_belanja):
        tulis.write(f"- {nama} : {belanja} ribu\n")

print("✅ Selesai! Laporan sudah tersimpan rapi jadi berkas: laporan_belanja.txt")
print("Buka berkas itu kapan saja untuk lihat atau kirim! 📄")

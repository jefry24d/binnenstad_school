import os, time
import warna
from datetime import datetime

def surat_masuk(username):
    from edu import bersihin, baca_json, simpan_json, catat_log
    from edu import FILE_SURAT_MASUK
    from edu import FILE_LOG_GLOBAL
    while True:
        bersihin(1.5)
        print("=================================================================")
        print(f"\n{warna.BIRU}🖨📃SURAT MASUK BINNENSTAD SCHOOL 📥{warna.RESET}")
        print("=================================================================")
        print(f"Halo, {warna.KUNING}{username.upper()}{warna.RESET}, silahkan disposisi suratmu boloo!!")
        print("1. SR(Sarana Prasarana) || 2. DP(Disposisi Pimpinan) || 3. S(Untuk Siswa) || 4. P(Pegawai) ")
        print(f"{warna.GRIJS}tekan 5 untuk kembali ke menu utama!{warna.RESET}")
        print(f"{warna.KUNING}untuk memilih sifat surat menggunakan opsi:{warna.RESET} {warna.BIRU}a. sangat segera{warna.RESET}, b. segera, {warna.MERAH}c. rahasia{warna.RESET}")
        pilihan_surat_masuk = input(f"monggo: ")
        if pilihan_surat_masuk == "1":
            kategori = "SR"
        elif pilihan_surat_masuk == "2":
            kategori = "DP"
        elif pilihan_surat_masuk == "3":
            kategori = "S"
        elif pilihan_surat_masuk == "4":
            kategori = "P"
        elif pilihan_surat_masuk == "5":
            print("\nKembali ke Halaman Utama...")
            break
        else:
            print(f"{warna.MERAH}lu mabok apa gimana mbing?! pilih yang bener (1/2/3/4) 😹{warna.RESET}")
            input("Tekan Enter...")
            continue
        opsi_sifat = input(f"sifatnya bolooo...")
        if opsi_sifat in ["a", "A"]:
            sifat = "sangat segera"
        elif opsi_sifat in ["b", "B"]:
            sifat = "segera"
        elif opsi_sifat in ["c", "C"]:
            sifat = "rahasia"
        else:
            print(f"{warna.MERAH}Sifat surat salah bolo!!{warna.RESET}")
            input("salah bolooo, ulangi...")
            continue
        bersihin()
        db_masuk = baca_json(FILE_SURAT_MASUK)
        jumlah_surat_masuk = len(db_masuk) + 1
        nomor_surat_masuk = f"{str(jumlah_surat_masuk).zfill(3)}//{kategori}/{sifat}/2026"
        print(f"{warna.KUNING}🌸🌸🌸  BINNENSTAD SCHOOL   🌸🌸🌸{warna.RESET}")
        print(f"======================================================")
        surat_dari = input(f"Surat dari: ").strip()
        no_surat = input(f"Nomor surat dari instansi: ").strip()
        tgl_surat = input(f"Tanggal surat: ").strip()
        diterima_tgl = input(f"Diterima tanggal: ").strip()
        perihal = input("perihal: ").strip()
        upload = input("Upload surat: ").strip()

        if not surat_dari or not perihal:
            print(f"\n{warna.MERAH}💀Maaf ye, tapi formulir tidak boleh kosong pak!")
            input("\nTekan Enter untuk melanjutkan pengisian form...")
            continue

        db_masuk[nomor_surat_masuk] = {
            "surat_dari": surat_dari,
            "no_surat": no_surat,
            "tgl_surat": tgl_surat,
            "diterima_tgl": diterima_tgl,
            "perihal": perihal,
            "upload": upload,
            "penerima": username
        }
        simpan_json(FILE_SURAT_MASUK, db_masuk)
        catat_log(username, f"telah membuat surat masuk dengan nomor {no_surat}")
        print(f"\n{warna.HIJAU}😗AMAN BOLO! surat tersimpan hehe!{warna.RESET}")
        input("\nTekan Enter untuk kembali ke menu surat keluar!")
        break
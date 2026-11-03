import os, time
import warna
from datetime import datetime

def surat_keluar(username):
    from edu import bersihin, baca_json, simpan_json, catat_log
    from edu import FILE_SURAT_KELUAR
    from edu import FILE_LOG_GLOBAL
    while True:
        bersihin(1.5)
        print("=================================================================")
        print(f"\n{warna.BIRU}🖨📃SURAT KELUAR BINNENSTAD SCHOOL 🖊{warna.RESET}")
        print("=================================================================")
        print(f"Halo mbing, {warna.KUNING}{username.upper()}{warna.RESET}, silahkan pilih menu di bawah ini!")
        print("1. SURAT TUGAS SISWA")
        print("2. SURAT TUGAS GURU")
        print("3. SURAT REKOMENDASI")
        print("4. SURAT UNDANGAN RAPAT")
        print("5. SURAT PEMBERITAHUAN")
        print("6. SURAT KETERANGAN SISWA")
        print("7. SURAT KETERANGAN GURU")
        print("8. SURAT PENGANTAR")
        print("9. BACK TO MENU")
        pilihan_surat = input(f"\n{warna.GRIJS}Silhkan pilih opsi (1-8) untuk mulai membuat surat")
        
        db_surat = baca_json(FILE_SURAT_KELUAR)
        jumlah_surat = len(db_surat) + 1

        if pilihan_surat in ["1", "2"]:
            if pilihan_surat == "1":
                kategori = "Siswa"
                kode_surat = "STS"
            else:
                kategori = "Guru"
                kode_surat = "STG"
            bersihin()
            nomor_surat = f"{str(jumlah_surat).zfill(3)}/{kode_surat}/BNS/2026"
            print(f"🌺======     SURAT TUGAS {kategori.upper()}       =======🌺")
            print(f"NOMOR SURAT: {warna.KUNING}{nomor_surat}{warna.RESET}")
            print("-----------------------------------------")
        elif pilihan_surat == "3":
            while True:
                opsi_kategori = input("Masukkan kategori (S atau P):").upper()
                if opsi_kategori == "S":
                    kategori = "Siswa"
                    kode_surat = "SR-S"
                    break
                elif opsi_kategori == "P":
                    kategori = "Guru"
                    kode_surat = "SR-P"
                    break
                else:
                    print(f"{warna.MERAH}salah ketik bolo!! ☝️(￣▽￣～){warna.RESET}")
            bersihin()
            nomor_surat = f"{str(jumlah_surat).zfill(3)}/{kode_surat}/BNS/2026"
            print(f"💫======     SURAT REKOMENDASI {kategori.upper()}       =======💫")
            print(f"NOMOR SURAT: {warna.KUNING}{nomor_surat}{warna.RESET}")
            print("-----------------------------------------")
        elif pilihan_surat == "9":
            print("\nKembali ke Halaman Utama...")
            break
        else:
            print(f"\n{warna.MAGENTA}SURAT LAIN SEDANG DALAM PEMBANGUNAN MBING ✋😌")
            input(f"\n{warna.GRIJS}Tekan Enter untuk kembali...{warna.RESET}")
            break
        nama_target = input(f"Nama Lengkap {kategori}: ").strip()
        sub_target = input(f"Kelas/Jabatan: ").strip()
        keperluan = input("Keperluan / Tugas: ").strip()
        hari_tanggal = input("Hari/Tanggal: ").strip()
        waktu = input("Waktu: ").strip()
        tempat = input("Tempat: ").strip()

        if not nama_target or not sub_target or not keperluan:
            print(f"\n{warna.MERAH}💀Maaf ye, tapi formulir tidak boleh kosong pak!")
            input("\nTekan Enter untuk melanjutkan pengisian form...")
            continue
        jenis = f"Surat Tugas {kategori}" if pilihan_surat in ["1", "2"] else f"Surat Rekomendasi {kategori}"
        
        db_surat[nomor_surat] = {
            "jenis_surat": jenis,
            "nama": nama_target,
            "sub_data": sub_target,
            "keperluan": keperluan,
            "hari_tanggal": hari_tanggal,
            "waktu": waktu,
            "tempat": tempat,
            "pembuat": username,
            "status_surat": "pending",
            "ttd_kambing": "-"
        }
        simpan_json(FILE_SURAT_KELUAR, db_surat)
        catat_log(username, f"telah membuat surat keluar dengan nomor {nomor_surat}")
        print(f"\n{warna.HIJAU}😗AMAN BOLO! surat tersimpan hehe! menunggu verifikasi/ttd dari atasan.{warna.RESET}")
        input("\nTekan Enter untuk kembali ke menu surat keluar!")
        break
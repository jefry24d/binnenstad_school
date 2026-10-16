import sys, os, time
import json
import hashlib, msvcrt
import warna
from datetime import datetime

def bersihin(detik=0):
    time.sleep(detik)
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

FOLDER_DATABASE = "data_kambing"
FILE_DATABASE = os.path.join(FOLDER_DATABASE, "users.json")
FILE_SURAT_KELUAR = os.path.join(FOLDER_DATABASE, "surat_keluar.json")

def enkripsi_hatimu(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_dag():
    return datetime.now().day

def get_maand():
    maanden = [
        "Januari", "Februari", "Maart", "April", "Mei", "Juni", 
        "Juli", "Augustus", "September", "Oktober", "November", "December"
    ]
    maand_index = datetime.now().month - 1
    return maanden[maand_index]

def get_jaar():
    return datetime.now().year

def data_kambing():
    if not os.path.exists(FOLDER_DATABASE):
        os.makedirs(FOLDER_DATABASE)

    if not os.path.exists(FILE_DATABASE):
        with open(FILE_DATABASE, 'w') as f:
            json.dump({}, f)
        return {}

    with open(FILE_DATABASE, 'r') as f:
        return json.load(f)

def data_surat_keluar():
    if not os.path.exists(FOLDER_DATABASE):
        os.makedirs(FOLDER_DATABASE)

    if not os.path.exists(FILE_SURAT_KELUAR):
        with open(FILE_SURAT_KELUAR, 'w') as f:
            json.dump({}, f)
        return {}

    with open(FILE_SURAT_KELUAR, 'r') as f:
        return json.load(f)

def simpan_surat_keluar(data):
    with open(FILE_SURAT_KELUAR, 'w') as f:
        json.dump(data, f, indent=4)

def simpan_data_user(data):
    with open(FILE_DATABASE, 'w') as f:
        json.dump(data, f, indent=4)

def daftar_member_kambing():
    bersihin()
    print("================================================")
    print("🎒DAFTAR USER BARU🎒")
    print("================================================")
    user_new = input("username baru: ").strip().lower()
    database = data_kambing()

    if user_new in database:
        print("\n ☝️🤡 username udah terdaftar kocag! cari yang lain")
        input("\nTekan enter untuk kembali...")
        return

    pass_new = input("sandi baru: ")
    pass_aman = enkripsi_hatimu(pass_new)
    wa_new = input("Masukkan nomor hp: ")
    bio_new = input("Bio Singkat: ")
    email_new = input("Email: ")
    ig_new = input("Instagram: ")

    database[user_new] = {
        "password": pass_aman,
        "wa": wa_new,
        "bio": bio_new,
        "email": email_new,
        "ig": ig_new
    }
    simpan_data_user(database)

    print(f"\n{warna.KUNING}💫selamat, akun kamu berhasil dibuat, sekarang resmi jadi member Kambing! 🐐{warna.RESET}")
    input("\nTekan enter untuk kembali ke halaman login!")

def profil_kambing(username):
    while True:
        bersihin(1.5)
        print("=============================================")
        print(f"Halo bolo, {warna.BIRU}{username.upper()}{warna.RESET}")
        print("a. lihat profil")
        print("b. ubah data user")
        print("c. ubah password")
        print("d. kembali ke homepage")
        print("=============================================")

        pilihan_profil = input("pilih sub-menu dengan ketik (a/b/c/d) ya mbing!").lower()
        if pilihan_profil == "a":
            bersihin()
            database = data_kambing()
            user_info = database[username]
            print(f"\n🐼 [PROFIL KAMBING AKTIF]: {warna.KUNING}{username.upper()}{warna.RESET}")
            print(f"📧 Email    : {user_info['email']}")
            print(f"{warna.HIJAU}💬 Whatsapp{warna.RESET} : {user_info['wa']}")
            print(f"📸 Instagram: {user_info['ig']}")
            print(f"⭐ Bio      : {user_info['bio']}")
            input("\nTekan Enter untuk kembali!")
        elif pilihan_profil == "b":
            while True:
                bersihin()
                database = data_kambing()
                user_info = database[username]
                print(f"\n{warna.BIRU}=== FORM UBAH PROFIL KAMBING ==={warna.RESET}")
                print(f"1. Ganti {warna.HIJAU}Whatsapp (wa){warna.RESET} || 2. Ganti Instagram (ig) || 3. Ganti Bio (bio) || 4. Ganti Email (em) || 5. Kembali ke Profil Kambing (back)")
                opsi_edit = input("pilih opsi edit dengan mengetik (wa/ig/bio/em/back)")
                if opsi_edit == "wa":
                    print(f"{warna.HIJAU}💬 Whatsapp{warna.RESET} : {user_info['wa']}")
                    database[username]["wa"] = input("Masukkan WA baru: ")
                    simpan_data_user(database)
                    print("✅Nomor Whatsapp berhasil diubah bolo! cusss nge-WA mantan! 🤡")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "ig":
                    print(f"📸 Instagram: {user_info['ig']}")
                    database[username]["ig"] = input("Masukkan akun instagram baru bolo: ")
                    simpan_data_user(database)
                    print("✅Akun IG berhasil diubah bolo! bolo, dilarang stalk mantan! ☝️💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "bio":
                    print(f"⭐ Bio      : {user_info['bio']}")
                    database[username]["bio"] = input("Ketik bio baru kamu yang paling bijak bolo: ")
                    simpan_data_user(database)
                    print("✅Bio berhasil diubah, siap mengisi kajian musholla terdekat 🗣️")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "em":
                    print(f"📧 Email    : {user_info['email']}")
                    database[username]["email"] = input("Ganti email terus, bikin akun smurf lu? yaudah ketik sini: ")
                    simpan_data_user(database)
                    print("✅Email berhasil diubah, karena email lama dipakai slot gacor! 💀💀💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "back":
                    break
                else:
                    print(f"\n{warna.MERAH}SALAH KETIK GOBLOG!! 😹{warna.RESET}")
                    input(f"\nKetik Enter untuk Coba lagi!")
        elif pilihan_profil == "c":
            bersihin()
            database = data_kambing()
            print(f"{warna.BIRU}=======FORM UBAH PASSWORD BINNENSTAD SCHOOL======={warna.RESET}")
            while True:
                pass_lama = input("Masukkan password lama kamu kambing: ")
                pass_lama_aman = enkripsi_hatimu(pass_lama)
                if pass_lama_aman == database[username]["password"]:
                    pass_baru = input("🔐GASSS masukkan password baru kamu: ")
                    database[username]["password"] = enkripsi_hatimu(pass_baru)
                    simpan_data_user(database)
                    print(f"\n{warna.HIJAU}🤗 Password berhasil diubah bolo!🐐{warna.RESET}")
                    input("\nTekan Enter untuk kembali, jangan tekan tombol power, nanti komputernya mati!")
                    break                    
                else:
                    print(f"\n{warna.MERAH}LHO LHO LHO, HAYOLOH, APA PASSWORD LAMA? LUPA? YNTKTS 🗿{warna.RESET}")
                input("\nCOBA LAGI BOS!")
        elif pilihan_profil == "d":
            bersihin()
            print("\nKembali ke Dashboard...")
            break
        else:
            print(f"\n{warna.MERAH}Ngantuk bolo? 🐼{warna.RESET}")
            input("\nTekan Enter untuk coba lagi ketik yang bener njirr, gue tampol lu wkwkw")

def surat_keluar(username):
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
        pilihan_surat = input(f"\n{warna.GRIJS}Silhkan pilih opsi (1-8) untuk mulai membuat surat")
        if pilihan_surat in ["1", "2"]:
            if pilihan_surat == "1":
                kategori = "Siswa"
                kode_surat = "STS"
            else:
                kategori = "Guru"
                kode_surat = "STG"
            bersihin()
            print(f"🌺======     SURAT TUGAS {kategori.upper()}       =======🌺")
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
                    input("\nMasukkan ulang bos!")
            bersihin()
            db_surat = data_surat_keluar()
            jumlah_surat = len(db_surat) + 1
            nomor_surat = f"{str(jumlah_surat).zfill(3)}/{kode_surat}/BNS/2026"
            print(f"💫======     SURAT REKOMENDASI {kategori.upper()}       =======💫")
            print(f"NOMOR SURAT: {warna.KUNING}{nomor_surat}{warna.RESET}")
            print("-----------------------------------------")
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
            "pembuat": username
        }
        simpan_surat_keluar(db_surat)
        print(f"\n{warna.HIJAU}😗AMAN BOLO! surat tersimpan hehe!")
        input("\nTekan Enter untuk kembali ke menu surat keluar!")
        break
def menu_arsip(username):
    while True:
        bersihin(1)
        print("===============================================")
        print(f"{warna.KUNING}📝ARSIP SURAT MENYURAT🌻{warna.RESET}")
        print(f"Halo bolo, {warna.BIRU}{username.upper()}{warna.RESET}")
        print("a. SURAT KELUAR")
        print("b. SURAT MASUK")
        print("c. kembali ke homepage")
        print("===============================================")

        pilihan_arsip = input("pilih sub-menu dengan ketik (a/b/c) ya bos:... ").lower()
        if pilihan_arsip == "a":
            bersihin(1)
            db_surat = data_surat_keluar()
            daftar_kambing = list(db_surat.keys())
            daftar_kambing.append("BACK")
            sorotan = 0
            while True:
                bersihin()
                print(f"\n{warna.BIRU}[anda masuk ke dalam arsip SURAT KELUAR 💠]{warna.RESET}")
                print("==============================================")
                print("pilih daftar surat di bawah ini!")
                print("===============================================")
                print("     NOMOR SURAT || PENERIMA SURAT || PETUGAS")

                if len(daftar_kambing) == 1 and daftar_kambing[0] == "BACK":
                    print(f"{warna.KUNING}Belum ada surat yang diarsipkan mbing! 🐏{warna.RESET}")
                    print(f" {warna.KUNING}-->{warna.RESET} {warna.MERAH}[ KEMBALI KE MENU ARSIP]{warna.RESET}")

                    tombol = msvcrt.getch()
                    if tombol == b'\r' or tombol == 13:
                        break
                    continue
                    
                for index, no_surat in enumerate(daftar_kambing):
                    if no_surat == "BACK":
                        if index == sorotan:
                            print(f" {warna.KUNING}-->{warna.MERAH}[KEMBALI KE MENU ARSIP]{warna.RESET}")
                        else:
                            print(f"    {warna.GRIJS}[KEMBALI KE MENU ARSIP]{warna.RESET}")
                    else:
                        info_surat = db_surat[no_surat]
                        if index == sorotan:
                            print(f" {warna.KUNING}-->{warna.RESET} {no_surat} || {info_surat.get('nama', info_surat.get('nama_siswa'))} || {info_surat['pembuat']}")
                        else:
                            print(f"    {no_surat} || {info_surat.get('nama', info_surat.get('nama_siswa'))} || {info_surat['pembuat']}")                        

                print("===================================================================================")
                tombol = msvcrt.getch()

                if tombol == b'\xe0' or tombol == 224:
                    arah = msvcrt.getch()

                    if arah == b'H' or arah == 72:
                        if sorotan > 0:
                            sorotan -= 1

                    elif arah == b'P' or arah == 80:
                        if sorotan < len(daftar_kambing) - 1:
                            sorotan += 1

                elif tombol == b'\r' or tombol == 13:
                    no_surat_chosen = daftar_kambing[sorotan]
                    if no_surat_chosen == "BACK":
                        print("Loading...")
                        break
                    else:
                        bersihin()
                        info_surat = db_surat[no_surat_chosen]

                        print(f"🌺======     {info_surat['jenis_surat'].upper()}       =======🌺")
                        print(f"NOMOR SURAT: {warna.KUNING}{no_surat_chosen}{warna.RESET}")
                        print("===============================================")
                        if "siswa" in info_surat['jenis_surat'].lower() or "STS" in no_surat_chosen:
                            label_posisi = "Kelas"
                        else:
                            label_posisi = "Jabatan"
                        nama_penerima = info_surat.get('nama', info_surat.get('nama_siswa', 'Tanpa Nama'))
                        data_pendukung = info_surat.get('sub_data', info_surat.get('kelas', 'Tanpa Data'))
                        print(f"Nama                : {nama_penerima}")
                        print(f"{label_posisi:<16}  : {data_pendukung}")
                        if "rekomendasi" in info_surat['jenis_surat'].lower():
                            print("yang bertanda tangan di bawah ini:")
                            print("Nama             : Willem van Limburg")
                            print("Jabatan          : Binnenstad Schooldirecteur")
                            print("Alamat           : Louis Couperusplein 33, 2514 HP Den Haag, Nederland")
                            print(f"Diberikan rekomendasi untuk keperluan {info_surat['keperluan']} pada,")
                        else:
                            print(f"untuk mengikuti kegiatan {info_surat['keperluan']} pada,")
                        print(f"hari, tanggal   : {info_surat['hari_tanggal']}")
                        print(f"waktu           : {info_surat['waktu']}")
                        print(f"tempat          : {info_surat['tempat']}")
                        print(f"\nDen Haag, {get_dag()} {get_maand()} {get_jaar()}")
                        print("Schooldirecteur")
                        print("Willem van Limburg")
                        print(f"==============================================")
                        input(f"\n{warna.MAGENTA} tekan enter untuk kembali ke arsip surat menyurat!{warna.RESET}")
        
        elif pilihan_arsip == "b":
            print(f"\n{warna.BIRU}[anda masuk ke dalam arsip SURAT MASUK 💠]{warna.RESET}")
            input(f"\n{warna.MAGENTA} tekan enter untuk kembali ke arsip surat menyurat!{warna.RESET}")
        elif pilihan_arsip == "c":
            print("\nKembali ke Halaman Utama...")
            break
        else:
            print(f"\n{warna.MERAH}Gendeng lu? input yang bener (a/b/c){warna.RESET}")
            input("\nTekan enter untuk coba lagi... jangan tekan perasaan ye")

def binnenstad_homepage(username):
    while True:
        bersihin(1.5)
        print("\n=============================================")
        print(f"{warna.KUNING}      SISTEM ADMINISTRASI BINNENSTAD SCHOOL      {warna.RESET}")
        print("===============================================")
        print(f"Halo, Kambing: 🐐 {warna.BIRU}{username.upper()}{warna.RESET}")
        print("1. Arsip || 2. Data Log || 3. Surat-Menyurat || 4. Inventaris || 5. Profil || 6. Keluar")
        print("===============================================")

        pilihan = input("silahkan beralih ke menu dasbor berikut (1-6): ")

        if pilihan == "1":
            menu_arsip(username)
        elif pilihan in ["2", "4"]:
            print(f"\nfitur belum ada hehehehe")
            input("\nTekan enter untuk kembali ke home!")
        elif pilihan == "3":
            surat_keluar(username)
        elif pilihan == "5":
            profil_kambing(username)
        elif pilihan == "6":
            print("\nAnda telah keluar dari sistem, bai-baiii 👋🤓")
            time.sleep(1.5)
            bersihin(0)
            sys.exit()
        else:
            print("\n Salah BOSSS!! 🤡")
            input("\nTekan enter untuk coba lagi... jangan tekan perasaan ye")

def halaman_login():
        while True:
            bersihin()
            print(f"{warna.KUNING}=== BINNENSTAD SCHOOL ==={warna.RESET}")
            print("a. Login Masuk")
            print("b. Register")
            print("c. Keluar Aplikasi")
            print("=========================")
            opsi_aksi = input("Pilih opsi (a/b/c): ")

            if opsi_aksi == "a":
                while True:
                    bersihin()
                    print(f"{warna.BIRU}=== LOGIN ==={warna.RESET}")
                    username = input("Username: ").strip().lower()
                    password = input("Password: ")

                    database = data_kambing()
                    pass_aman = enkripsi_hatimu(password)

                    if username in database and database[username]["password"] == pass_aman:
                        print("\nLogin Berhasil! Selamat datang di Binnenstad School.")
                        time.sleep(1)
                        binnenstad_homepage(username)
                    else:
                        print("\nLogin Gagal! yang bener dong masukkan username dan passwordnye mbing! 🐐")
                        input(f"\nTekan Enter untuk coba lagi!")
            
            elif opsi_aksi == "b":
                daftar_member_kambing()
            elif opsi_aksi == "c":
                print("\nKeluarrrr boloo . . . Baiii 🚶")
                time.sleep(0.5)
                bersihin(0)
                sys.exit()
            else:
                print(f"\n{warna.MERAH}Bro? Haus? Ketik a, b, atau c njirrrr.{warna.RESET}")
                input("\nTekan Enter!")

halaman_login()
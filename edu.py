import sys, os, time
import json
import hashlib, msvcrt
import warna
from datetime import datetime
from rute_surat.surat_keluar import surat_keluar
from rute_surat.surat_masuk import surat_masuk

def bersihin(detik=0):
    time.sleep(detik)
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

FOLDER_DATABASE = "data_kambing"
FILE_BOLO = os.path.join(FOLDER_DATABASE, "users.json")
FILE_SURAT_MASUK = os.path.join(FOLDER_DATABASE, "surat_masuk.json")
FILE_SURAT_KELUAR = os.path.join(FOLDER_DATABASE, "surat_keluar.json")
FILE_INVENTARIS = os.path.join(FOLDER_DATABASE, "inventaris_kambing.json")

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

def navigasi_kambing(focus_now, max_limit):
    tombol = msvcrt.getch()

    if tombol == b'\xe0' or tombol == 224:
        arah = msvcrt.getch()
        if arah == b'H' or arah == 72:
            if focus_now > 0:
                focus_now -= 1
        elif arah == b'P' or arah == 80:
            if focus_now < max_limit:
                focus_now += 1
        return "GESER", focus_now

    elif tombol == b'\r' or tombol == 13:
        return "ENTER", focus_now

    elif tombol == b'd' or tombol == b'D':
        return "DELETE", focus_now

    return "CUEKIN", focus_now

def baca_json(alamat_kambing):
    if not os.path.exists(FOLDER_DATABASE):
        os.makedirs(FOLDER_DATABASE)

    if not os.path.exists(alamat_kambing):
        with open(alamat_kambing, 'w') as f:
            json.dump({}, f)
        return {}

    with open(alamat_kambing, 'r') as f:
        return json.load(f)

def simpan_json(alamat_kambing, data):
    with open(alamat_kambing, 'w') as f:
        json.dump(data, f, indent=4)

def daftar_member_kambing():
    bersihin()
    print("================================================")
    print("🎒DAFTAR USER BARU🎒")
    print("================================================")
    user_new = input("username baru: ").strip().lower()
    database = baca_json(FILE_BOLO)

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
    simpan_json(FILE_BOLO, database)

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
            database = baca_json(FILE_BOLO)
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
                database = baca_json(FILE_BOLO)
                user_info = database[username]
                print(f"\n{warna.BIRU}=== FORM UBAH PROFIL KAMBING ==={warna.RESET}")
                print(f"1. Ganti {warna.HIJAU}Whatsapp (wa){warna.RESET} || 2. Ganti Instagram (ig) || 3. Ganti Bio (bio) || 4. Ganti Email (em) || 5. Kembali ke Profil Kambing (back)")
                opsi_edit = input("pilih opsi edit dengan mengetik (wa/ig/bio/em/back)")
                if opsi_edit == "wa":
                    print(f"{warna.HIJAU}💬 Whatsapp{warna.RESET} : {user_info['wa']}")
                    database[username]["wa"] = input("Masukkan WA baru: ")
                    simpan_json(FILE_BOLO, database)
                    print("✅Nomor Whatsapp berhasil diubah bolo! cusss nge-WA mantan! 🤡")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "ig":
                    print(f"📸 Instagram: {user_info['ig']}")
                    database[username]["ig"] = input("Masukkan akun instagram baru bolo: ")
                    simpan_json(FILE_BOLO, database)
                    print("✅Akun IG berhasil diubah bolo! bolo, dilarang stalk mantan! ☝️💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "bio":
                    print(f"⭐ Bio      : {user_info['bio']}")
                    database[username]["bio"] = input("Ketik bio baru kamu yang paling bijak bolo: ")
                    simpan_json(FILE_BOLO, database)
                    print("✅Bio berhasil diubah, siap mengisi kajian musholla terdekat 🗣️")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "em":
                    print(f"📧 Email    : {user_info['email']}")
                    database[username]["email"] = input("Ganti email terus, bikin akun smurf lu? yaudah ketik sini: ")
                    simpan_json(FILE_BOLO, database)
                    print("✅Email berhasil diubah, karena email lama dipakai slot gacor! 💀💀💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "back":
                    break
                else:
                    print(f"\n{warna.MERAH}SALAH KETIK GOBLOG!! 😹{warna.RESET}")
                    input(f"\nKetik Enter untuk Coba lagi!")
        elif pilihan_profil == "c":
            bersihin()
            database = baca_json(FILE_BOLO)
            print(f"{warna.BIRU}=======FORM UBAH PASSWORD BINNENSTAD SCHOOL======={warna.RESET}")
            while True:
                pass_lama = input("Masukkan password lama kamu kambing: ")
                pass_lama_aman = enkripsi_hatimu(pass_lama)
                if pass_lama_aman == database[username]["password"]:
                    pass_baru = input("🔐GASSS masukkan password baru kamu: ")
                    database[username]["password"] = enkripsi_hatimu(pass_baru)
                    simpan_json(FILE_BOLO, database)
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

def menu_surat_menyurat(username):
    menu_input_sm = ["SURAT KELUAR", "SURAT MASUK", "KEMBALI KE HOMEPAGE"]
    sorotan_input_sm = 0

    while True:
        bersihin()
        print("=============================================")
        print("📥 MENU SURAT-MENYURAT BINNENSTAD 📤")
        print("=============================================")
        for index_input, menu_penerbitan in enumerate(menu_input_sm):
            if index_input == sorotan_input_sm:
                print(f" {warna.KUNING}-->{warna.RESET}{warna.BIRU}[ {menu_penerbitan} ]{warna.RESET}")
            else:
                print(f"    {warna.GRIJS}[ {menu_penerbitan} ]{warna.RESET}")
        print("===============================================")

        batas_input = len(menu_input_sm) - 1
        aksi_input, sorotan_input_sm = navigasi_kambing(sorotan_input_sm, batas_input)

        if aksi_input == "ENTER":
            if sorotan_input_sm == 0:
                bersihin()
                surat_keluar(username)
                while msvcrt.kbhit():
                    msvcrt.getch()

            elif sorotan_input_sm == 1:
                bersihin()
                surat_masuk(username)
                while msvcrt.kbhit():
                    msvcrt.getch()

            elif sorotan_input_sm == 2:
                print("otw balikk boloo... 👋😹")
                time.sleep(1)
                break

def inventaris_kambing(username):
    pilih_menu_inventaris = ["TAMBAH STOK", "AMBIL STOK", "PINJAM BARANG", "INFO USER", "BACK"]
    sorotan_inventaris = 0
    while True:
        bersihin()
        print("===============================================")
        print(f"{warna.KUNING}📦 INVENTORY KAMBING 🐐{warna.RESET}")
        print(f"Halo bolo, {warna.BIRU}{username.upper()}{warna.RESET}")
        print("===============================================")
        for index, nama_menu_inv in enumerate(pilih_menu_inventaris):
            if index == sorotan_inventaris:
                print(f" {warna.KUNING}-->{warna.RESET}{warna.BIRU}[ {nama_menu_inv} ]{warna.RESET}")
            else:
                print(f"    {warna.GRIJS}[ {nama_menu_inv} ]{warna.RESET}")
        print("===============================================")

        batas_arsip = len(pilih_menu_inventaris) - 1
        aksi, sorotan_inventaris = navigasi_kambing(sorotan_inventaris, batas_arsip)
        if aksi == "ENTER":
            if sorotan_inventaris == 4:
                print("Kembali Ke Dashboard utama...")
                time.sleep(1)
                break
            elif sorotan_inventaris == 0:
                bersihin()
                db_inventaris = baca_json(FILE_INVENTARIS)

                print(f"{warna.BIRU}=== 📦 TAMBAH STOK BARANGMU MBING 📥 ==={warna.RESET}")
                nama_barang = input("Masukkan Nama Barang: ").strip().upper()

                if not nama_barang:
                    print(f"{warna.MERAH}Nama Barangnya gak boleh kosong ye bol! 🗿{warna.RESET}")
                    input("\nTekan enter untuk kembali...")
                    continue
                try:
                    jumlah_baru = int(input(f"Masukkan Jumlah Stok untuk {nama_barang}: "))
                except ValueError:
                    print(f"{warna.MERAH}Jumlah harus berupa angka ya kocag! 🤡{warna.RESET}")
                    input("\nTekan enter...")
                    continue
                if nama_barang in db_inventaris:
                    db_inventaris[nama_barang]["stok"] += jumlah_baru
                else:
                    db_inventaris[nama_barang] = {
                        "stok": jumlah_baru,
                        "dipinjam": 0
                    }

                simpan_json(FILE_INVENTARIS, db_inventaris)
                print(f"\n{warna.HIJAU}☑ Stok {nama_barang} berhasil diperbarui bolo!{warna.RESET}")
                input("\nTekan Enter untuk kembali ke menu inventaris...")
            
            elif sorotan_inventaris == 1:
                sorotan_ambil_barang = 0
                while True:
                    bersihin()
                    db_inventaris = baca_json(FILE_INVENTARIS)
                    db_user = baca_json(FILE_BOLO)
                    daftar_barang = list(db_inventaris.keys())
                    daftar_barang.append("BACK")

                    print(f"{warna.MERAH}=== 🛒FORM AMBIL BARANG 🛒 ==={warna.RESET}")
                    print("pilih daftar barang di bawah ini!")
                    print("===============================================")
                    print("     NAMA BARANG || SISA STOK      ")
                    print("===============================================")
                    if len(daftar_barang) == 1 and daftar_barang[0] == "BACK":
                        print(f"{warna.KUNING}Belum ada barangnya bzirrr! tambahin dulu gih baru comot 🐏{warna.RESET}")
                        print(f" {warna.KUNING}-->{warna.RESET} {warna.MERAH}[ KEMBALI KE MENU INVENTARIS]{warna.RESET}")
                        print("===============================================")

                        tombol = msvcrt.getch()
                        if tombol == b'\r' or tombol == 13:
                            break
                        continue
                    for index, barang in enumerate(daftar_barang):
                        if barang == "BACK":
                            if index == sorotan_ambil_barang:
                                print(f" {warna.KUNING}-->{warna.MERAH}[KEMBALI KE MENU INVENTARIS]{warna.RESET}")
                            else:
                                print(f"    {warna.GRIJS}[KEMBALI KE MENU INVENTARIS]{warna.RESET}")
                        else:
                            stok_ada = db_inventaris[barang]["stok"]
                            if index == sorotan_ambil_barang:
                                print(f" {warna.KUNING}-->{warna.RESET} {warna.BIRU}{barang:<20}{warna.RESET} ||    {stok_ada}")
                            else:
                                print(f"    {warna.GRIJS}{barang:<20}{warna.RESET} ||   {stok_ada}")
                    print("===============================================")

                    batas_ambil_barang = len(daftar_barang) - 1
                    aksi_ambil_barang, sorotan_ambil_barang = navigasi_kambing(sorotan_ambil_barang, batas_ambil_barang)
                    if aksi_ambil_barang == "ENTER":
                        barang_terpilih = daftar_barang[sorotan_ambil_barang]
                        if barang_terpilih == "BACK":
                            break
                        stok_now = db_inventaris[barang_terpilih]["stok"]
                        if stok_now <= 0:
                            print(f"\n{warna.MERAH}Stok {barang_terpilih} habis mbul, belanja dulu yeee!{warna}")
                            time.sleep(1)
                            continue
                        try:
                            jumlah_ambil = int(input(f"\nMau ambil {barang_terpilih} berapa? (Maks {stok_now}): "))
                        except ValueError:
                            print(f"{warna.MERAH}Jumlah harus berupa angka kocag! 🤡{warna.RESET}")
                            input("\nTekan enter...")
                            continue

                        db_inventaris[barang_terpilih]["stok"] -= jumlah_ambil
                        if "barang_diambil" not in db_user[username]:    
                            db_user[username]["barang_diambil"] = {}
                        if barang_terpilih in db_user[username]["barang_diambil"]:
                            db_user[username]["barang_diambil"][barang_terpilih] += jumlah_ambil
                        else:
                            db_user[username]["barang_diambil"][barang_terpilih] = jumlah_ambil

                        simpan_json(FILE_INVENTARIS, db_inventaris)
                        simpan_json(FILE_BOLO, db_user)

                        print(f"\n{warna.HIJAU}☑SUKSES PAK! {jumlah_ambil} {barang_terpilih} resmi dicomot! 🐉💨{warna.RESET}")
                        time.sleep(1)
                        sorotan_ambil_barang = 0
            elif sorotan_inventaris in ["2", "3"]:
                print("hehehe fitur belum tersedia bolo! 😁maap yak, puter balik dulu")
                time.sleep(1)

def menu_arsip(username):
    pilih_menu = ["SURAT KELUAR", "SURAT MASUK", "KEMBALI KE HOMEPAGE"]
    sorotan_arsip = 0

    while True:
        bersihin()
        print("===============================================")
        print(f"{warna.KUNING}📝 ARSIP SURAT MENYURAT 🌻{warna.RESET}")
        print(f"Halo bolo, {warna.BIRU}{username.upper()}{warna.RESET}")
        print("===============================================")
        for index, nama_menu in enumerate(pilih_menu):
            if index == sorotan_arsip:
                print(f" {warna.KUNING}-->{warna.RESET}{warna.BIRU}[ {nama_menu} ]{warna.RESET}")
            else:
                print(f"    {warna.GRIJS}[ {nama_menu} ]{warna.RESET}")
        print("===============================================")

        batas_arsip = len(pilih_menu) - 1
        aksi, sorotan_arsip = navigasi_kambing(sorotan_arsip, batas_arsip)

        if aksi  == "ENTER":
            if sorotan_arsip == 0:
                bersihin()
                db_surat = baca_json(FILE_SURAT_KELUAR)
                daftar_kambing = list(db_surat.keys())
                daftar_kambing.append("BACK")
                sorotan = 0
                while True:
                    bersihin()
                    print(f"\n{warna.BIRU}[anda masuk ke dalam arsip SURAT KELUAR 💠]{warna.RESET}")
                    print("==============================================")
                    print("pilih daftar surat di bawah ini!")
                    print("untuk menghapus, tekan D atau d.")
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
                    batas_menu = len(daftar_kambing) -1
                    aksi, sorotan = navigasi_kambing(sorotan, batas_menu)

                    if aksi == "ENTER":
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
                    
                    elif aksi == "DELETE":
                        no_surat_chosen = daftar_kambing[sorotan]

                        if no_surat_chosen != "BACK":
                            konfirmasi = input(f"\n{warna.MERAH}yakin nih mau dihapus bolo?? tekan 'y' kalau setuju, tekan 'g' kalau engga setuju!{warna.RESET}").lower()
                            if konfirmasi == "y":
                                del db_surat[no_surat_chosen]
                                simpan_json(FILE_SURAT_KELUAR, db_surat)
                                print(f"\n{warna.HIJAU}MANTEB BOLO, SUDAH TERHAPUS! KAYAK PERASAANMU KE DIA! 🐐{warna.RESET}")
                                time.sleep(1.5)
                            else:
                                print("surat gak jadi dihapus bolo! 😊")
                                time.sleep(1.5)

                            daftar_kambing = list(db_surat.keys())
                            daftar_kambing.append("BACK")
                            sorotan = 0

            if sorotan_arsip == 1:
                bersihin()
                db_masuk = baca_json(FILE_SURAT_MASUK)
                daftar_masuk = list(db_masuk.keys())
                daftar_masuk.append("BACK")
                sorotan_m = 0
                while True:
                    bersihin()
                    print(f"======================================================")
                    print(f"{warna.KUNING}ARSIP SURAT MASUK BINNENSTAD SCHOOL{warna.RESET}")
                    print(f"======================================================")
                    if len(daftar_masuk) == 1 and daftar_masuk[0] == "BACK":
                        print(f"{warna.MAGENTA}Belum ada surat masuk bol! 🐐{warna.RESET}")
                    for index, no_surat in enumerate(daftar_masuk):
                        if no_surat == "BACK":
                            if index == sorotan_m:
                                print(f" {warna.KUNING}-->{warna.MERAH}[KEMBALI KE MENU ARSIP]{warna.RESET}")
                            else:
                                print(f"    {warna.GRIJS}[KEMBALI KE MENU ARSIP]{warna.RESET}")
                        else:
                            masuk_aktif = db_masuk[no_surat]
                            if index == sorotan_m:
                                print(f" {warna.KUNING}-->{warna.RESET} {no_surat:<24} || {masuk_aktif['surat_dari']} || {masuk_aktif['perihal']} || {masuk_aktif['penerima']}")
                            else:
                                print(f"    {no_surat:<24} || {masuk_aktif['surat_dari']} || {masuk_aktif['perihal']} || {masuk_aktif['penerima']}")                        

                    print("===================================================================================")
                    batas_menu_masuk = len(daftar_masuk) -1
                    aksi_m, sorotan_m = navigasi_kambing(sorotan_m, batas_menu_masuk)

                    if aksi_m == "ENTER":
                        no_dipilih = daftar_masuk[sorotan_m]
                        if no_dipilih == "BACK":
                            break
                        else:
                            bersihin()
                            masuk_aktif = db_masuk[no_dipilih]        
                            print(f"{warna.KUNING}===               🌸🌸🌸  BINNENSTAD SCHOOL   🌸🌸🌸                    ==={warna.RESET}")
                            print(f"----------------------------------------------------------------------------------------")
                            print("                                    LEMBAR DISPOSISI                                     ")
                            print(f"========================================================================================")
                            print(f"\n Surat dari: {masuk_aktif['surat_dari']:<40}  ||  Diterima tanggal: {masuk_aktif['diterima_tgl']}")
                            print(f"\n No. Surat: {masuk_aktif['no_surat']:<40}     ||  Nomor Agenda: {'no_dipilih'}")
                            print(f"\n Tgl. Surat: {masuk_aktif['tgl_surat']:<40}   ||")
                            print(f"------------------------------------------------------")
                            print(f"Diteruskan kepada: .................................")
                            print(f"Instruksi / Catatan: .................................")
                            print(f"------------------------------------------------------")
                            print("Schooldirecteur")
                            print("Willem van Limburg")
                            print(f"======================================================")
                            input(f"\n{warna.MAGENTA} tekan enter untuk kembali ke arsip surat menyurat!{warna.RESET}")
                    elif aksi_m == "DELETE":
                        no_dipilih = daftar_masuk[sorotan_m]

                        if no_dipilih != "BACK":
                            konfirmasi = input(f"\n{warna.MERAH}yakin nih mau dihapus bolo?? tekan 'y' kalau setuju, tekan 'g' kalau engga setuju!{warna.RESET}").lower()
                            if konfirmasi == "y":
                                del db_masuk[no_dipilih]
                                simpan_json(FILE_SURAT_MASUK, db_masuk)
                                print(f"\n{warna.HIJAU}MANTEB BOLO, SUDAH TERHAPUS! KAYAK PERASAANMU KE DIA! 🐐{warna.RESET}")
                                time.sleep(1.5)
                            else:
                                print("surat gak jadi dihapus bolo! 😊")
                                time.sleep(1.5)

                            daftar_kambing = list(db_surat.keys())
                            daftar_kambing.append("BACK")
                            sorotan = 0

            if sorotan_arsip == 2:
                print("\nKembali ke Halaman Utama...")
                break

def binnenstad_homepage(username):
    while True:
        bersihin(1)
        print("\n=============================================")
        print(f"{warna.KUNING}      SISTEM ADMINISTRASI BINNENSTAD SCHOOL      {warna.RESET}")
        print("===============================================")
        print(f"Halo, Kambing: 🐐 {warna.BIRU}{username.upper()}{warna.RESET}")
        print("1. Arsip || 2. Data Log || 3. Surat-Menyurat || 4. Inventaris || 5. Profil || 6. Keluar")
        print("===============================================")

        pilihan = input("silahkan beralih ke menu dasbor berikut (1-6): ")

        if pilihan == "1":
            menu_arsip(username)
        elif pilihan == "2":
            print(f"\nfitur belum ada hehehehe")
            input("\nTekan enter untuk kembali ke home!")
        elif pilihan == "3":
            menu_surat_menyurat(username)
            msvcrt.getch() if msvcrt.kbhit() else None
        elif pilihan == "4":
            inventaris_kambing(username)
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
            opsi_aksi = input("Pilih opsi (a/b/c): ").strip().lower()

            if opsi_aksi in ["a", "A"]:
                while True:
                    bersihin()
                    print(f"{warna.BIRU}=== LOGIN ==={warna.RESET}")
                    username = input("Username: ").strip().lower()
                    password = input("Password: ")

                    database = baca_json(FILE_BOLO)
                    pass_aman = enkripsi_hatimu(password)

                    if username in database and database[username]["password"] == pass_aman:
                        print("\nLogin Berhasil! Selamat datang di Binnenstad School.")
                        time.sleep(1)
                        binnenstad_homepage(username)
                        while msvcrt.kbhit():
                            msvcrt.getch()
                    else:
                        print("\nLogin Gagal! yang bener dong masukkan username dan passwordnye mbing! 🐐")
                        input(f"\nTekan Enter untuk coba lagi!")
            
            elif opsi_aksi in ["b", "B"]:
                daftar_member_kambing()
            elif opsi_aksi in ["c", "C"]:
                print("\nKeluarrrr boloo . . . Baiii 🚶")
                time.sleep(0.5)
                bersihin(0)
                sys.exit()
            else:
                print(f"\n{warna.MERAH}Bro? Haus? Ketik a, b, atau c njirrrr.{warna.RESET}")
                input("\nTekan Enter!")

if __name__ == "__main__":
    halaman_login()
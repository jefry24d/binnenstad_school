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
FILE_LOG_GLOBAL = os.path.join(FOLDER_DATABASE, "log_kambing.json")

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

def catat_log(username, aktivitas):
    db_log = baca_json(FILE_LOG_GLOBAL)
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(db_log, dict) and len(db_log) == 0:
        db_log = []

    db_log.append({
        "waktu": time_now,
        "user": username.upper(),
        "aktivitas": aktivitas
    })

    simpan_json(FILE_LOG_GLOBAL, db_log)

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

    print("\nPilih Pengajuan Role Jabatan:")
    print("1. staff || 2. teacher || 3. Schooldirecteur")
    pilihan_role = input("Pilih opsi (1/2/3): ").strip()

    if pilihan_role == "2":
        role_req = "teacher"
    elif pilihan_role == "3":
        role_req = "Schooldirecteur"
    else:
        role_req = "staff"

    database[user_new] = {
        "password": pass_aman,
        "wa": wa_new,
        "bio": bio_new,
        "email": email_new,
        "ig": ig_new,
        "role": "pending",
        "request_role": role_req,
        "status": "pending"
    }
    simpan_json(FILE_BOLO, database)

    print(f"\n{warna.KUNING}💫selamat, akun kamu berhasil dibuat, sekarang resmi jadi member Kambing! 🐐{warna.RESET}")
    input("\nTekan enter untuk kembali ke halaman login!")

##untuk mengembalikan password yang telah di enkripsi menjadi dapat dilihat
def bongkar_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def godmode_organizer(username):
    while True:
        bersihin()
        # Selalu baca database terbaru biar realtime
        database = baca_json(FILE_BOLO) 
        
        print(f"\n{warna.BIRU}---- KELOLA PARA KAMBING (GODMODE) ----{warna.RESET}")
        print(f"1. Edit {warna.KUNING}Username{warna.RESET} Kambing")
        print(f"2. Edit {warna.MERAH}Password{warna.RESET} Kambing")
        print(f"3. {warna.GRIJS}Kembali ke Halaman Profil{warna.RESET}")
        
        opsi = input("Pilih menu (1-3): ").strip()
            
        if opsi == "1":
            bersihin()
            print(f"\n🐼 DAFTAR SELURUH {warna.KUNING}KAMBING DI KANDANG{warna.RESET} 🐼")
            print("=" * 50)
            for user_kambing, info in database.items():
                print(f"Username    : {warna.BIRU}{user_kambing.upper()}{warna.RESET}")
                print(f"Role        : {info.get('role', '-')}")
                print(f"Password    : {warna.KUNING}{info.get('password', '-')}{warna.RESET}")
                print("-" * 50)
            target = input("Masukkan username yang ingin diubah: ").strip().lower()
            
            if target == "" or target == "back":
                continue
            
            if target in database:
                baru = input("Masukkan username baru: ").strip().lower()
                if baru == "" or baru == "back":
                    print("Perubahan dibatalkan bolo!")
                elif baru in database:
                    print("\n[x] Username baru udah dipake akun lain mbing! 🐐")
                else:
                    # Pindahkan data ke key baru dan hapus key lama
                    database[baru] = database.pop(target)
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"mengubah username {target} menjadi {baru}")
                    print(f"\n{warna.HIJAU}[+] Username berhasil diganti dari '{target}' jadi '{baru}'.{warna.RESET}")
            else:
                print("\n[x] Username target gak ada di kandang nyed! 🤡")
            time.sleep(2)
            
        elif opsi == "2":
            bersihin()
            print(f"\n🐼 DAFTAR SELURUH {warna.KUNING}KAMBING DI KANDANG{warna.RESET} 🐼")
            print("=" * 50)
            for user_kambing, info in database.items():
                print(f"Username    : {warna.BIRU}{user_kambing.upper()}{warna.RESET}")
                print(f"Role        : {info.get('role', '-')}")
                print(f"Password    : {warna.KUNING}{info.get('password', '-')}{warna.RESET}")
                print("-" * 50)
            target = input("Masukkan username yang mau diganti passwordnya: ").strip().lower()
            
            if target == "" or target == "back":
                continue
                
            if target in database:
                pwd_baru = input("Masukkan password baru (teks biasa): ").strip()
                if pwd_baru == "" or pwd_baru.lower() == "back":
                    print("Perubahan dibatalkan bolo!")
                else:
                    # Enkripsi ke SHA-256 sebelum disimpan
                    database[target]["password"] = enkripsi_hatimu(pwd_baru)
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"mengubah password akun {target}")
                    print(f"\n{warna.HIJAU}[+] Password si {target} sukses diobrak-abrik! {warna.RESET}")
            else:
                print("\n[x] Username target gak ada di kandang nyed! 🤡")
            time.sleep(2)
            
        elif opsi == "3" or opsi.lower() == "back":
            break
        else:
            print(f"\n{warna.MERAH}Salah pencet tombol lu mbing! 😹{warna.RESET}")
            time.sleep(1.5)

##ini adalah untuk menampilkan dan pengelolaan data user
def profil_kambing(username):
    while True:
        bersihin(1.5)
        database = baca_json(FILE_BOLO)
        role_now = database[username].get("role", "staff")
        print("=============================================")
        print(f"Halo bolo, {warna.BIRU}{username.upper()}{warna.RESET}")
        print("a. lihat profil")
        print("b. ubah data user")
        print("c. ubah password")
        if role_now == "godmode":
            print(f"{warna.KUNING}v. Verifikasi Member Baru{warna.RESET}")
            print(f"{warna.MERAH}x. Hapus Akun Member{warna.RESET}")
            print(f"{warna.MAGENTA}g. Godmode Organizer{warna.RESET}")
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
            catat_log(username, "mengakses lihat profil")
            input("\nTekan Enter untuk kembali!")

        ##digunakan untuk edit data user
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
                    catat_log(username, f"telah mengubah nomor whatsapp {user_info['wa']}")
                    print("✅Nomor Whatsapp berhasil diubah bolo! cusss nge-WA mantan! 🤡")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "ig":
                    print(f"📸 Instagram: {user_info['ig']}")
                    database[username]["ig"] = input("Masukkan akun instagram baru bolo: ")
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"telah mengubah akun instagram {user_info['ig']}")
                    print("✅Akun IG berhasil diubah bolo! bolo, dilarang stalk mantan! ☝️💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "bio":
                    print(f"⭐ Bio      : {user_info['bio']}")
                    database[username]["bio"] = input("Ketik bio baru kamu yang paling bijak bolo: ")
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"telah mengubah bio {user_info['bio']}")
                    print("✅Bio berhasil diubah, siap mengisi kajian musholla terdekat 🗣️")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "em":
                    print(f"📧 Email    : {user_info['email']}")
                    database[username]["email"] = input("Ganti email terus, bikin akun smurf lu? yaudah ketik sini: ")
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"telah mengubah email {user_info['email']}")
                    print("✅Email berhasil diubah, karena email lama dipakai slot gacor! 💀💀💀")
                    input("\nTekan Enter untuk kembali. . .")
                elif opsi_edit == "back":
                    break
                else:
                    print(f"\n{warna.MERAH}SALAH KETIK GOBLOG!! 😹{warna.RESET}")
                    input(f"\nKetik Enter untuk Coba lagi!")
        ##fungsi ubah password untuk user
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
        elif pilihan_profil == "v" and role_now == "godmode":
            while True:
                bersihin()
                database = baca_json(FILE_BOLO)
                daftar_pending = [u for u in database if database[u].get("status") == "pending"]

                print(f"=== {warna.BIRU}🧾 DAFTAR ANTREAN KAMBING BARU 🧾{warna.RESET}  ===")
                if not daftar_pending:
                    print(f"{warna.KUNING}Bersih bolo! Gak ada kambing baru yang minta ACC. ✋😌{warna.RESET}")
                    input("\nTekan Enter untuk kembali...")
                    break
                for idx, u_pending in enumerate(daftar_pending):
                    print(f"{idx + 1}. Username: {u_pending} | mohon role: {database[u_pending].get('request_role')}")
                print("===========================================")

                pilihan_acc = input("Ketik username yang mau diproses (atau ketik 'back' untuk keluar): ").strip().lower()
                if pilihan_acc == "back":
                    break
                if pilihan_acc in daftar_pending:
                    bersihin()
                    print(f"PROSES KAMBING: {pilihan_acc.upper()}")
                    print(f"Role yang diajukan: {database[pilihan_acc].get('request_role')}")
                    aksi = input("Mau di-ACC atau TOLAK? (ketik acc / tolak): ").strip().lower()

                    if aksi == "acc":
                        role_final = database[pilihan_acc].get("request_role", "staff")
                        database[pilihan_acc]["role"] = role_final
                        database[pilihan_acc]["status"] = "status"
                        simpan_json(FILE_BOLO, database)
                        catat_log(username, f"Meng-ACC akun baru {pilihan_acc} sebagai {role_final}")
                        print(f"✅ Mantabbb Nyed! Akun {pilihan_acc} resmi aktif jadi {role_final}!")
                    elif aksi == "tolak":
                        del database[pilihan_acc]
                        simpan_json(FILE_BOLO, database)
                        catat_log(username, f"Menolak Pendaftaran akun {pilihan_acc}")
                        print("❌ Pendaftaran ditolak dan data dihapus dari antrean!")

                    input("\nTekan Enter untuk lanjut...")
                else:
                    print("Username salah atau gak ada di antrean nyedd!! 🤡")
                    time.sleep(1.5)
        elif pilihan_profil == "x" and role_now == "godmode":
            bersihin()
            data = baca_json(FILE_BOLO)
            print(f"\n🐼 [DAFTAR USER]: ")
            for index, username in enumerate(data.keys(), start=1):
                print(f"{index}. {username}")
            print(f"=== {warna.BIRU}🤡 DEPAK MEMBER DARI KANDANG 🤡{warna.RESET}  ===")
            
            target_depak = input("Masukkan username member yang mau di kick!: ").strip().lower()

            if target_depak == username:
                print("Masa mau ngedepak diri sendiri bol?")
            elif target_depak in database:
                konfirmasi = input(f"Yakin mau hapus akun {target_depak} ini? ntar nyesel loh 😹 (y/g): ").lower()
                if konfirmasi == 'y':
                    del database[target_depak]
                    simpan_json(FILE_BOLO, database)
                    catat_log(username, f"Telah menghapus akun {target_depak}")
                    print("✅Sukses! akun dibanting ke tong sampah!")
            else:
                print("Username gak ada mbing!")
            input("\nTekan Enter untuk kembali...")
        elif pilihan_profil == "g" and role_now == "godmode":
            godmode_organizer(username)
        else:
            print(f"\n{warna.MERAH}Ngantuk bolo? 🐼{warna.RESET}")
            input("\nTekan Enter untuk coba lagi ketik yang bener njirr, gue tampol lu wkwkw")

##merupakan menu untuk input surat menyurat inti, untuk def surat keluar masuk memiliki jalur mandiri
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

##fungsi untuk pengembalian barang
def info_user_kembali(username):
    sorotan_kembali = 0
    while True:
        bersihin()
        db_user = baca_json(FILE_BOLO)
        db_inventaris = baca_json(FILE_INVENTARIS)

        semua_log = db_user[username].get("log_pinjem", [])
        pinjem_aktif = [item for item in semua_log if item["status"] == "DIPINJEM"]

        daftar_menu = pinjem_aktif.copy()
        daftar_menu.append("BACK")

        print(f"{warna.KUNING}=== 📂 INFO PINJAMAN & PENGEMBALIAN BOLO {username.upper()} ==={warna.RESET}")
        print("Pilih barang yang mau dikembalikan lalu tekan ENTER!")
        print("==========================================================")

        if len(daftar_menu) == 1 and daftar_menu[0] == "BACK":
            print(f"{warna.HIJAU} Bersih mbing! Lu gak punya tanggungan barang! {warna.RESET}")
            print(f" {warna.KUNING}-->{warna.RESET} {warna.MERAH}[KEMBALI KE MENU INVENTARIS]{warna.RESET}")
            print("===========================================================================")
            tombol = msvcrt.getch()
            if tombol == b'\r' or tombol == 13:
                break
            continue
        for index, item in enumerate(daftar_menu):
            if item == "BACK":
                if index == sorotan_kembali:
                    print(f" {warna.KUNING}-->{warna.MERAH}[KEMBALI KE MENU INVENTARIS].{warna.RESET}")
                else:
                    print(f"    {warna.GRIJS}[KEMBALI KE MENU INVENTARIS].{warna.RESET}")
            else:
                if index == sorotan_kembali:
                    print(f" {warna.KUNING}-->{warna.RESET} {warna.BIRU}{item['nama_barang']:<20}{warna.RESET} || Qty:{item['jumlah']:<3} || Tgl Pinjam: {item['waktu_pinjem']}")
                else:
                    print(f"    {warna.GRIJS}{item['nama_barang']:<20}{warna.RESET} || Qty:{item['jumlah']:<3} || Tgl Pinjam: {item['waktu_pinjem']}")
        print("===========================================================================")

        batas_kembali = len(daftar_menu) - 1
        aksi_kembali, sorotan_kembali = navigasi_kambing(sorotan_kembali, batas_kembali)
        if aksi_kembali == "ENTER":
            user_kembaliin = daftar_menu[sorotan_kembali]
            if user_kembaliin == "BACK":
                break

            barang_terpilih = user_kembaliin["nama_barang"]
            jumlah_kembali = user_kembaliin["jumlah"]
            waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if barang_terpilih in db_inventaris:
                db_inventaris[barang_terpilih]["stok"] += jumlah_kembali
                db_inventaris[barang_terpilih]["dipinjam"] = max(0, db_inventaris[barang_terpilih]["dipinjam"] - jumlah_kembali)

            for item in db_user[username]["log_pinjem"]:
                if item["nama_barang"] == barang_terpilih and item["waktu_pinjem"] == user_kembaliin["waktu_pinjem"] and item["status"] == "DIPINJEM":
                    item["status"] = "DIKEMBALIKAN"
                    item["waktu_kembali"] = waktu_sekarang
                    break

            simpan_json(FILE_INVENTARIS, db_inventaris)
            simpan_json(FILE_BOLO, db_user)

            catat_log(username, f"mengembalikan {barang_terpilih}.")
            print(f"\n{warna.HIJAU}✅ OK WOK! SUKSES NGEMBALIIN, barang ({barang_terpilih}), jumlah kembali ({jumlah_kembali}), pada jam {waktu_sekarang}!{warna.RESET}")
            time.sleep(2)
            sorotan_kembali = 0

def pinjam_barang(username):
    sorotan_pinjem = 0
    while True:    
        bersihin()
        db_inventaris = baca_json(FILE_INVENTARIS)
        db_user = baca_json(FILE_BOLO)
        daftar_barang = list(db_inventaris.keys())
        daftar_barang.append("BACK")

        print(f"{warna.BIRU}=== 📦 FORM PEMINJAMAN 🗃️  ==={warna.RESET}")
        print("     NAMA BARANG || SISA STOK      ")
        print("===============================================")
        if len(daftar_barang) == 1 and daftar_barang[0] == "BACK":
            print(f"{warna.KUNING}Belum ada barangnya bzirrr! 🐏{warna.RESET}")
            print(f" {warna.KUNING}-->{warna.RESET} {warna.MERAH}[ KEMBALI KE MENU INVENTARIS]{warna.RESET}")
            print("===============================================")

            tombol = msvcrt.getch()
            if tombol == b'\r' or tombol == 13:
                break
            continue
        for index, barang in enumerate(daftar_barang):
            if barang == "BACK":
                if index == sorotan_pinjem:
                    print(f" {warna.KUNING}-->{warna.MERAH}[KEMBALI KE MENU INVENTARIS]{warna.RESET}")
                else:
                    print(f"    {warna.GRIJS}[KEMBALI KE MENU INVENTARIS]{warna.RESET}")
            else:
                stok_ada = db_inventaris[barang]["stok"]
                if index == sorotan_pinjem:
                    print(f" {warna.KUNING}-->{warna.RESET} {warna.BIRU}{barang:<70}{warna.RESET} ||    {stok_ada}")
                else:
                    print(f"    {warna.GRIJS}{barang:<70}{warna.RESET} ||   {stok_ada}")
        print("===============================================")

        batas_pinjem = len(daftar_barang) - 1
        aksi_pinjem, sorotan_pinjem = navigasi_kambing(sorotan_pinjem, batas_pinjem)
        if aksi_pinjem == "ENTER":
            barang_terpilih = daftar_barang[sorotan_pinjem]
            if barang_terpilih == "BACK":
                break

            stok_now = db_inventaris[barang_terpilih]["stok"]
            if stok_now <= 0:
                print(f"\n{warna.MERAH}Stok {barang_terpilih} habis mbing! maaf ya! 🙏😌{warna.RESET}")
                time.sleep(1.5)
                continue
            try:
                jumlah_pinjam = int(input(f"\nMau pinjem {barang_terpilih} berapa mbing? (Maks {stok_now}): "))
            except ValueError:
                print(f"{warna.MERAH} masukkin angka mbing!! gue gibeng lu wkwkwk 😹{warna.RESET}")
                time.sleep(1.5)
                continue

            if jumlah_pinjam <= 0 or jumlah_pinjam > stok_now:
                print(f"{warna.MERAH}Jumlah input gak valid, gak sesuai stok sekarang!{warna.RESET}")
                time.sleep(1.5)
                continue

            time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            db_inventaris[barang_terpilih]["stok"] -= jumlah_pinjam
            db_inventaris[barang_terpilih]["dipinjam"] += jumlah_pinjam

            if "log_pinjem" not in db_user[username]:
                db_user[username]["log_pinjem"] = []

            db_user[username]["log_pinjem"].append({
                "nama_barang": barang_terpilih,
                "jumlah": jumlah_pinjam,
                "waktu_pinjem": time_now,
                "waktu_balik": "-",
                "status": "DIPINJEM"
            })

            simpan_json(FILE_INVENTARIS, db_inventaris)
            simpan_json(FILE_BOLO, db_user)

            catat_log(username, f"meminjam barang {barang_terpilih} sebanyak {jumlah_pinjam}.")
            print(f"{warna.HIJAU}✅JOSJIS BOLO! JANGAN LUPA DIKEMBALIKAN YE!!☝️😌{warna.RESET}")
            time.sleep(1.5)
            sorotan_pinjem = 0

##menu untuk menambah barang, mengurangi barang, dan meminjam barang
##info user untuk menampilkan barang apa saja yang dipinjam oleh user tanpa menampilkan detail profil user, hanya menampilkan username pengguna dan waktu peminjaman, pengambilan serta penambahan secara realtime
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
                catat_log(username, f"telah menambahkan barang {nama_barang} sejumlah {jumlah_baru}")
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
                                print(f" {warna.KUNING}-->{warna.RESET} {warna.BIRU}{barang:<60}{warna.RESET} ||    {stok_ada}")
                            else:
                                print(f"    {warna.GRIJS}{barang:<60}{warna.RESET} ||   {stok_ada}")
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

                        catat_log(username, f"telah mengambil barang {barang_terpilih} sejumlah {jumlah_ambil}")
                        print(f"\n{warna.HIJAU}☑SUKSES PAK! {jumlah_ambil} {barang_terpilih} resmi dicomot! 🐉💨{warna.RESET}")
                        time.sleep(1)
                        sorotan_ambil_barang = 0
            elif sorotan_inventaris == 2:
                pinjam_barang(username)

            elif sorotan_inventaris == 3:
                info_user_kembali(username)

##menu arsip adalah untuk melihat arsip surat, keluar dan masuk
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
                            if info_surat.get("status_surat") == "APPROVED":
                                label_status = f"{warna.HIJAU}[ACC]{warna.RESET}"
                            else:
                                label_status = f"{warna.MERAH}[PEN]{warna.RESET}"

                            nama_penerima = info_surat.get('nama', info_surat.get('nama_siswa', 'Tanpa Nama'))
                            if index == sorotan:
                                print(f" {warna.KUNING}-->{warna.RESET} {label_status} {no_surat} || {info_surat.get('nama', info_surat.get('nama_siswa'))} || {info_surat['pembuat']}")
                            else:
                                print(f"    {label_status} {no_surat} || {info_surat.get('nama', info_surat.get('nama_siswa'))} || {info_surat['pembuat']}")                        

                    print("===================================================================================")
                    batas_menu = len(daftar_kambing) -1
                    aksi, sorotan = navigasi_kambing(sorotan, batas_menu)

                    if aksi == "ENTER":
                        no_surat_chosen = daftar_kambing[sorotan]
                        if no_surat_chosen == "BACK":
                            print("Loading...")
                            break
                        else:
                            while True:
                                bersihin()
                                db_surat = baca_json(FILE_SURAT_KELUAR)
                                info_surat = db_surat[no_surat_chosen]

                                database = baca_json(FILE_BOLO)
                                role_now = database[username].get("role", "staff")
                                
                                print(f"🌺======     {info_surat['jenis_surat'].upper()}       =======🌺")
                                print(f"NOMOR SURAT: {warna.KUNING}{no_surat_chosen}{warna.RESET}")
                                print(f"STATUS SURAT: " + (f"{warna.HIJAU}APPROVED{warna.RESET}" if info_surat.get('status_surat') == 'APPROVED' else f"{warna.MERAH}PENDING{warna.RESET}"))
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
                                print(f"Digital Sign: {warna.HIJAU}{info_surat.get('ttd_kambing', '-')}{warna.RESET}")
                                print("Willem van Limburg")
                                print(f"==============================================")

                                if role_now in ["godmode", "Schooldirecteur"] and info_surat.get("status_surat", "pending") == "pending":
                                    print(f"{warna.KUNING}MENU ATASAN: Surat ini butuh ttd wedhus!{warna.RESET}")
                                    acc_surat = input("Mau ACC dan tanda tangani surat ini bwos? (y/g): ").strip().lower()
                                    if acc_surat == "y":
                                        db_surat[no_surat_chosen]["status_surat"] = "APPROVED"
                                        db_surat[no_surat_chosen]["ttd_kambing"] = f"SIGNED BY {username.upper()}"
                                        simpan_json(FILE_SURAT_KELUAR, db_surat)
                                        catat_log(username, f"telah menandatangani surat keluar nomor {no_surat_chosen}")
                                        print(f"\n{warna.HIJAU}✅JOSJIS BOLO, surat sudah ACC! gas ngopi!{warna.RESET}")
                                        time.sleep(1.5)
                                    else:
                                        print("\nSurat dilewati, status masih pending nyot!")
                                        time.sleep(1)
                                    break
                                else:
                                    input(f"\n{warna.MAGENTA} tekan enter untuk kembali ke arsip surat menyurat!{warna.RESET}")
                                    break
                        
                    elif aksi == "DELETE":
                        ##hanya super admin, kepsek, dan staff bolo yang bisa hapus surat
                        database = baca_json(FILE_BOLO)
                        role_now = database[username].get("role", "staff")
                        if role_now not in ["godmode", "Schooldirecteur", "staff"]:
                            print(f"\n{warna.MERAH}❌ LU GAK PUNYA HAK AKSES HAPUS NJIR, MAU APE LU?! ✋😌{warna.RESET}")
                            time.sleep(1.5)
                            continue

                        ##fungsi delete asli
                        no_surat_chosen = daftar_kambing[sorotan]

                        if no_surat_chosen != "BACK":
                            konfirmasi = input(f"\n{warna.MERAH}yakin nih mau dihapus bolo?? tekan 'y' kalau setuju, tekan 'g' kalau engga setuju!{warna.RESET}").lower()
                            if konfirmasi == "y":
                                del db_surat[no_surat_chosen]
                                simpan_json(FILE_SURAT_KELUAR, db_surat)
                                catat_log(username, f"telah menghapus surat keluar dengan nomor {no_surat}")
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
                                catat_log(username, f"telah menghapus surat masuk dengan nomor {no_surat}")
                                print(f"\n{warna.HIJAU}MANTEB BOLO, SUDAH TERHAPUS! KAYAK PERASAANMU KE DIA! 🐐{warna.RESET}")
                                time.sleep(1.5)
                            else:
                                print("surat gak jadi dihapus bolo! 😊")
                                time.sleep(1.5)

                            daftar_kambing = list(db_surat.keys())
                            daftar_kambing.append("BACK")
                            sorotan = 0

            if sorotan_arsip == 2:
                catat_log(username, "kembali ke halaman utama")
                print("\nKembali ke Halaman Utama...")
                break

def lihat_log(username):
    bersihin()
    db_log = baca_json(FILE_LOG_GLOBAL)
    print(f"{warna.KUNING}=== 📃 GLOBAL DATA LOG AKTIVITAS KAMBING 📃  ==={warna.RESET}")
    print("===============================================================================")
    print(f"{'WAKTU':<19} | {'USER':<12} | {'AKTIVITAS'}")
    print("===============================================================================")

    if not db_log or len(db_log) == 0:
        print(" Belum ada catatan aktivitas dari kambing manapun, belum ada yang masuk/keluar kandang")
    else:
        for log in db_log[::-1]:
            print(f"{log['waktu']} | {log['user']:<12} | {log['aktivitas']}")

    print("===============================================================================")
    input("\nTekan Enter untuk kembali ke dashboard utama...")
##menu utama aplikasi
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
            lihat_log(username)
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
                    if username == "" or username.lower() == "back":
                        break
                    password = input("Password: ")
                    if password == "" or password.lower() == "back":
                        break

                    database = baca_json(FILE_BOLO)
                    pass_aman = enkripsi_hatimu(password)

                    if username in database and database[username]["password"] == pass_aman:
                        if database[username].get("status", "active") == "pending":
                            print(f"\n{warna.MERAH}☠️ AKUN BELUM DI ACC MBING! ☠️")
                            input(f"\nTekan Enter untuk kembali")
                            continue
                        print("\nLogin Berhasil! Selamat datang di Binnenstad School.")
                        catat_log(username, "Telah masuk ke sistem(login)")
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
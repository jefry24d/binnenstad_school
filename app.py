import os, json, hashlib
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = 'hasyaadelayuana'

FOLDER_DATABASE = "data_kambing"
FILE_BOLO = os.path.join(FOLDER_DATABASE, "users.json")
FILE_LOG_GLOBAL = os.path.join(FOLDER_DATABASE, "log_kambing.json")
FILE_SURAT_MASUK = os.path.join(FOLDER_DATABASE, "surat_masuk.json")
FILE_SURAT_KELUAR = os.path.join(FOLDER_DATABASE, "surat_keluar.json")
FILE_INVENTARIS = os.path.join(FOLDER_DATABASE, "inventaris_kambing.json")

def enkripsi_hatimu(password):
    return hashlib.sha256(password.encode()).hexdigest()

def baca_json(alamat_kambing):
    if not os.path.exists(FOLDER_DATABASE): os.makedirs(FOLDER_DATABASE)
    if not os.path.exists(alamat_kambing):
        with open(alamat_kambing, "w") as f: json.dump({}, f)
        return {}
    with open(alamat_kambing, "r") as f: return json.load(f)

def simpan_json(alamat_kambing, data):
    with open(alamat_kambing, "w") as f: json.dump(data, f, indent=4)

def catat_log(username, aktivitas):
    db_log = baca_json(FILE_LOG_GLOBAL)
    if isinstance(db_log, dict) and len(db_log) == 0: db_log = []
    db_log.append({
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": username.upper(),
        "aktivitas": aktivitas
    })
    simpan_json(FILE_LOG_GLOBAL, db_log)

@app.route("/", methods=["GET", "POST"])
def login():
    pesan = None
    if request.method == "POST":
        username = request.form["username"].strip().lower()
        password = request.form["password"]
        db_wedhus = baca_json(FILE_BOLO)
        pass_aman = enkripsi_hatimu(password)
        if username in db_wedhus and db_wedhus[username]["password"] == pass_aman:
            if db_wedhus[username].get("status", "active") == "pending":
                pesan = "AKUN LU BELUM ACC WOK! TELPON ADMIN BIAR DIURUS! 😭"
            else:
                session["username"] = username
                catat_log(username, "Login Berhasil 🥳")
                return redirect(url_for("dashboard"))
        else:
            pesan = "Login Gagal! Username atau Password salah wok! 😭"

    return render_template("login.html", pesan=pesan)

@app.route("/register", methods=["GET", "POST"])
def register():
    pesan = None
    if request.method == "POST":
        username = request.form["username"].strip().lower()
        password = request.form["password"]
        db_wedhus = baca_json(FILE_BOLO)

        if username in db_wedhus:
            pesan = "Username udah dipake kambing lain wok! buat yang lain 😭"
        else:
            db_wedhus[username] = {
                "password": enkripsi_hatimu(password),
                "wa": request.form["wa"].strip(),
                "bio": request.form["bio"].strip(),
                "email": request.form["email"].strip(),
                "ig": request.form["ig"].strip(),
                "role": "pending",
                "request_role": request.form["request_role"],
                "status": "pending",
            }
            simpan_json(FILE_BOLO, db_wedhus)
            catat_log(username, "mendaftar akun baru (Status: Pending)")
            pesan = "pendaftaran berhasil! tapi masih nunggu ACC admin kandang mbing! 😎"

    return render_template("register.html", pesan=pesan)

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    database = baca_json(FILE_BOLO)
    role_now = database[username].get("role", "staff")

    return render_template("dashboard.html", username=username, role=role_now)

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

@app.route("/log")
def lihat_log():
    if "username" not in session:
        return redirect(url_for("login"))

    db_log = baca_json(FILE_LOG_GLOBAL)
    if isinstance(db_log, dict) and len(db_log) == 0:
        db_log = []
    return render_template("log.html", data_log=db_log)

@app.route("/profil", methods=["GET", "POST"])
def profil():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now = db_wedhus[username].get("role", "staff")
    pesan = None
    if request.method == "POST":
        aksi = request.form.get("aksi")
        if aksi == "edit_profil":
            db_wedhus[username]["wa"] = request.form.get("wa", "").strip()
            db_wedhus[username]["ig"] = request.form.get("ig", "").strip()
            db_wedhus[username]["bio"] = request.form.get("bio", "").strip()
            db_wedhus[username]["email"] = request.form.get("email", "").strip()
            simpan_json(FILE_BOLO, db_wedhus)
            catat_log(username, f"telah mengubah data profil")
            pesan = "data profil telah berhasil diperbarui wok!"

        elif aksi == "ubah_password":
            pass_lama = request.form.get("pass_lama", "")
            pass_baru = request.form.get("pass_baru", "")
            if enkripsi_hatimu(pass_lama) == db_wedhus[username]["password"]:
                db_wedhus[username]["password"] = enkripsi_hatimu(pass_baru)
                simpan_json(FILE_BOLO, db_wedhus)
                catat_log(username, f"telah mengubah password akun")
                pesan = "Password berhasil diubah bolo, jangan sampai lupa ya!"
            else:
                pesan = "Lho, hayooo lupa ya password lama? bodo amat sih 🙄"

        elif role_now == "godmode":
            target = request.form.get("target_user", "").strip().lower()

            if aksi == "acc_user" and target in db_wedhus:
                role_final = db_wedhus[target].get("request_role", "staff")
                db_wedhus[target]["role"] = role_final
                db_wedhus[target]["status"] = "active"
                simpan_json(FILE_BOLO, db_wedhus)
                catat_log(username, f"telah menyetujui pembuatan akun baru dengan nama {target} sebagai {role_final}")
                pesan = f"akun {target.upper()} resmi aktif menjadi {role_final}!"

            elif aksi == "tolak_user" and target in db_wedhus:
                del db_wedhus[target]
                simpan_json(FILE_BOLO, db_wedhus)
                catat_log(username, f"tidak menyetujui pendaftaran akun {target}")
                pesan = f"pendaftaran {target.upper()} tidak disetujui dan dihapus dari antrean!"

            elif aksi == "depak_user" and target in db_wedhus and target != username:
                del db_wedhus[target]
                simpan_json(FILE_BOLO, db_wedhus)
                catat_log(username, f"telah menghapus akun {target}")
                pesan = f"akun {target.upper()} sukses dibuang ke tong sampah!"

            elif aksi == "god_edit_username" and target in db_wedhus:
                user_baru = request.form.get("user_baru", "").strip().lower()
                if user_baru and user_baru not in db_wedhus:
                    db_wedhus[user_baru] = db_wedhus.pop(target)
                    simpan_json(FILE_BOLO, db_wedhus)
                    catat_log(username, f"mengubah username {target} menjadi {user_baru}")
                    pesan = f"username '{target}' diganti menjadi '{user_baru}'!"
                else:
                    pesan = "username baru kosong atau sudah dipakai oleh pengguna yang lain wok!"
            elif aksi == "god_edit_password" and target in db_wedhus:
                pwd_baru = request.form.get("pwd_baru", "").strip()
                if pwd_baru:
                    db_wedhus[target]["password"] = enkripsi_hatimu(pwd_baru)
                    simpan_json(FILE_BOLO, db_wedhus)
                    catat_log(username, f"mengubah password akun {target}")
                    pesan = f"password si {target.upper()} telah diganti!"

    return render_template(
        "profil.html",
        username=username,
        user_data=db_wedhus[username],
        semua_user=db_wedhus,
        pesan=pesan
    )

@app.route("/arsip-surat")
def menu_arsip_surat():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now = db_wedhus[username].get("role", "staff")
    return render_template("arsip_surat.html", role=role_now)

@app.route("/surat-keluar", methods=["GET", "POST"])
def kelola_surat_keluar():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now = db_wedhus[username].get("role", "staff")
    db_surat = baca_json(FILE_SURAT_KELUAR)
    pesan = None
    if request.method == "POST":
        aksi = request.form.get("aksi")
        if aksi == "buat_surat":
            kode_surat = request.form["kode_surat"]
            map_jenis = {
                "STS": "Surat Tugas Siswa",
                "STG": "Surat Tugas Guru",
                "SR-S": "Surat Rekomendasi Siswa",
                "SR-P": "Surat Rekomendasi Guru"
            }
            jumlah_surat = len(db_surat) + 1
            nomor_surat = f"{str(jumlah_surat).zfill(3)}/{kode_surat}/BNS/2026"

            db_surat[nomor_surat] = {
                "jenis_surat": map_jenis.get(kode_surat, "Surat Tugas"),
                "nama": request.form["nama"].strip(),
                "sub_data": request.form["sub_data"].strip(),
                "keperluan": request.form["keperluan"].strip(),
                "hari_tanggal": request.form["hari_tanggal"].strip(),
                "waktu": request.form["waktu"].strip(),
                "tempat": request.form["tempat"].strip(),
                "pembuat": username.upper(),
                "status_surat": "pending",
                "ttd_kambing": "-"
            }
            simpan_json(FILE_SURAT_KELUAR, db_surat)
            catat_log(username, f"menerbitkan surat keluar nomor {nomor_surat}")
            pesan = f"surat {nomor_surat} berhasil diterbitkan (menungu ACC)"

    return render_template("surat_keluar.html", db_surat=db_surat, role=role_now, pesan=pesan)

@app.route("/outbound-letter", methods=["GET", "POST"])
def arsip_surat_keluar():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now = db_wedhus[username].get("role", "staff")
    db_surat = baca_json(FILE_SURAT_KELUAR)
    pesan = None

    if request.method == "POST":
        aksi = request.form.get("aksi")

        if aksi == "acc_surat" and role_now in ["godmode", "Schooldirecteur"]:
            no_surat = request.form.get("no_surat")
            if no_surat in db_surat:
                db_surat[no_surat]["status_surat"] = "APPROVED"
                db_surat[no_surat]["ttd_kambing"] = f"signed by {username.upper()}"
                simpan_json(FILE_SURAT_KELUAR, db_surat)
                catat_log(username, f"menandatangani surat keluar nomor {no_surat}")
                pesan = f"SIPPP! surat {no_surat} beress!"

        elif aksi == "hapus_surat" and role_now in ["godmode", "Schooldirecteur", "staff"]:
            no_surat = request.form.get("no_surat")
            if no_surat in db_surat:
                del db_surat[no_surat]
                simpan_json(FILE_SURAT_KELUAR, db_surat)
                catat_log(username, f"menghapus surat keluar nomor {no_surat}")
                pesan = f"surat {no_surat} telah dihapus!"

    return render_template("arsip_surat_keluar.html", db_surat=db_surat, role=role_now, pesan=pesan)

@app.route("/cetak-surat-keluar/<path:no_surat>")
def cetak_surat_keluar(no_surat):
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_surat = baca_json(FILE_SURAT_KELUAR)
    if no_surat not in db_surat:
        return "Surat tidak ditemukan mbing! 🐐😌", 404

    info_surat = db_surat[no_surat]
    maanden = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    vandaag = datetime.now()
    tgl_belanda = f"{vandaag.day} {maanden[vandaag.month - 1]} {vandaag.year}"

    return render_template("cetak_surat_keluar.html", no_surat=no_surat, info=info_surat, tgl_belanda=tgl_belanda)

@app.route("/surat-masuk", methods=["GET", "POST"])
def kelola_surat_masuk():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_masuk = baca_json(FILE_SURAT_MASUK)
    pesan = None

    if request.method == "POST":
        kategori = request.form["kategori"]
        sifat = request.form["sifat"]
        jumlah_masuk = len(db_masuk) + 1
        nomor_agenda = f"{str(jumlah_masuk).zfill(3)}//{kategori}/{sifat}/2026"

        db_masuk[nomor_agenda] = {
            "surat_dari": request.form["surat_dari"].strip(),
            "no_surat": request.form["no_surat"].strip(),
            "tgl_surat": request.form["tgl_surat"].strip(),
            "diterima_tgl": request.form["diterima_tgl"].strip(),
            "perihal": request.form["perihal"].strip(),
            "upload": request.form.get("upload", "-").strip(),
            "penerima": username
        }
        simpan_json(FILE_SURAT_MASUK, db_masuk)
        catat_log(username, f"telah mencatat surat masuk dengan agenda {nomor_agenda}")
        pesan = f"AMAN BOLO! Surat masuk telah tersimpan dengan agenda {nomor_agenda}"

    return render_template("surat_masuk.html", pesan=pesan)

@app.route("/inbound-letter", methods=["GET", "POST"])
def arsip_surat_masuk():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now = db_wedhus[username].get("role", "staff")
    db_masuk = baca_json(FILE_SURAT_MASUK)

    if request.method == "POST":
        aksi = request.form.get("aksi")
        if aksi == "hapus_masuk" and role_now in ["godmode", "Schooldirecteur", "staff"]:
            no_agenda = request.form.get("no_agenda")
            if no_agenda in db_masuk:
                del db_masuk[no_agenda]
                simpan_json(FILE_SURAT_MASUK, db_masuk)
                catat_log(username, f"telah menghapus surat masuk dengan nomor {no_agenda}")

    return render_template("arsip_surat_masuk.html", db_masuk=db_masuk, role=role_now)

@app.route("/inventaris", methods=["GET", "POST"])
def kelola_inventaris():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_inv = baca_json(FILE_INVENTARIS)
    db_user = baca_json(FILE_BOLO)
    pesan = None

    if request.method == "POST":
        aksi = request.form.get("aksi")
        nama_barang = request.form.get("nama_barang", "").strip().upper()
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if aksi == "tambah_stok":
            jumlah = int(request.form.get("jumlah", 0))
            if nama_barang and jumlah > 0:
                if nama_barang in db_inv:
                    db_inv[nama_barang]["stok"] += jumlah
                else:
                    db_inv[nama_barang] = {"stok": jumlah, "dipinjam": 0}
                simpan_json(FILE_INVENTARIS, db_inv)
                catat_log(username, f"telah menambahkan barang {nama_barang} dengan jumlah {jumlah}")
                pesan = f"stok {nama_barang} telah diperbarui bolo!"

        elif aksi == "ambil_barang":
            jumlah = int(request.form.get("jumlah", 0))
            if nama_barang in db_inv and 0 < jumlah <= db_inv[nama_barang]["stok"]:
                db_inv[nama_barang]["stok"] -= jumlah
                if "barang_diambil" not in db_user[username]:
                    db_user[username]["barang_diambil"] = {}
                db_user[username]["barang_diambil"][nama_barang] = db_user[username]["barang_diambil"].get(nama_barang, 0) + jumlah

                simpan_json(FILE_INVENTARIS, db_inv)
                simpan_json(FILE_BOLO, db_user)
                catat_log(username, f"telah mengambil barang {nama_barang} dengan jumlah {jumlah}")
                pesan = f"SUKSES WOK! {jumlah} {nama_barang} udah diambil"

        elif aksi == "pinjam_barang":
            jumlah = int(request.form.get("jumlah", 0))
            if nama_barang in db_inv and 0 < jumlah <= db_inv[nama_barang]["stok"]:
                db_inv[nama_barang]["stok"] -= jumlah
                db_inv[nama_barang]["dipinjam"] += jumlah
                if "log_pinjem" not in db_user[username]:
                    db_user[username]["log_pinjem"] = []
                db_user[username]["log_pinjem"].append({
                    "nama_barang": nama_barang,
                    "jumlah": jumlah,
                    "waktu_pinjem": time_now,
                    "waktu_balik": "-",
                    "status": "DIPINJEM"
                })
                simpan_json(FILE_INVENTARIS, db_inv)
                simpan_json(FILE_BOLO, db_user)
                catat_log(username, f"meminjam barang {nama_barang} dengan jumlah {jumlah}.")
                pesan = f"{nama_barang} sejumlah {jumlah} berhasil dipinjem, jangan lupa dibalikin wok!"

        elif aksi == "kembalikan_barang":
            waktu_pinjem = request.form.get("waktu_pinjem")
            for item in db_user[username].get("log_pinjem", []):
                if item["nama_barang"] == nama_barang and item["waktu_pinjem"] == waktu_pinjem and item["status"] == "DIPINJEM":
                    qty = item["jumlah"]
                    item["status"] = "DIKEMBALIKAN"
                    item["waktu_kembali"] = time_now
                    if nama_barang in db_inv:
                        db_inv[nama_barang]["stok"] += qty
                        db_inv[nama_barang]["dipinjam"] = max(0, db_inv[nama_barang]["dipinjam"] - qty)
                    simpan_json(FILE_INVENTARIS, db_inv)
                    simpan_json(FILE_BOLO, db_user)
                    catat_log(username, f"telah mengembalikan {nama_barang}.")
                    pesan = f"OK WOK! SUKSES MENGEMBALIKAN {nama_barang} ({qty})!"
                    break

    semua_log = db_user[username].get("log_pinjem", [])
    pinjem_aktif = [item for item in semua_log if item["status"] == "DIPINJEM"]

    return render_template("inventaris.html", username=username, db_inv=db_inv, pinjem_aktif=pinjem_aktif, pesan=pesan)

if __name__ == "__main__":
    app.run(debug=True)
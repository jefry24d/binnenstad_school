import os, json, hashlib
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = 'hasyaadelayuana'  # Change this to a random secret key

FOLDER_DATABASE = "data_kambing"
FILE_BOLO = os.path.join(FOLDER_DATABASE, "users.json")
FILE_LOG_GLOBAL = os.path.join(FOLDER_DATABASE, "log_kambing.json")
FILE_SURAT_MASUK = os.path.join(FOLDER_DATABASE, "surat_masuk.json")
FILE_SURAT_KELUAR = os.path.join(FOLDER_DATABASE, "surat_keluar.json")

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
    pesan = None
    if request.method == "POST":
        aksi = request.form.get("aksi")
        if aksi == "edit_bio":
            db_wedhus[username]["bio"] = request.form.get("bio", "").strip()
            simpan_json(FILE_BOLO, db_wedhus)
            catat_log(username, "mengubah biodata profil")
            pesan = "Biodata berhasil diupdate mbing!"

        elif aksi == "acc_user":
            target = request.form.get("target_user")
            if target in db_wedhus:
                role_final = db_wedhus[target].get("request_role", "staff")
                db_wedhus[target]["role"] = role_final
                db_wedhus[target]["status"] = "active"
                simpan_json(FILE_BOLO, db_wedhus)
                catat_log(username, f"ACC member baru: {target.upper()}")
                pesan = f"akun {target.upper()} resmi di-ACC! ✅"

    return render_template(
        "profil.html",
        username=username,
        user_data=db_wedhus[username],
        semua_user=db_wedhus,
        pesan=pesan
    )

@app.route("/surat-keluar", methods=["GET", "POST"])
def kelola_surat_keluar():
    if "username" not in session:
        return redirect(url_for("login"))
    username = session["username"]
    db_wedhus = baca_json(FILE_BOLO)
    role_now =

if __name__ == "__main__":
    app.run(debug=True)
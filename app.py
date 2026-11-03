from flask import Flask, render_template, request, redirect, url_for, session
from edu import enkripsi_hatimu, baca_json, simpan_json, FILE_INVENTARIS, FILE_BOLO, catat_log

app = Flask(__name__)
app.secret_key = "kambing_marinasi_sangat_rahasia_bolo"

@app.route("/dashboard_kambing")
def dashboard_kambing():
    if "username" not in session:
        return redirect(url_for("homepage_login"))

    username = session["username"]
    db_kambing = baca_json(FILE_BOLO)
    role_now = db_kambing[username].get("role", "staff")

    return render_template("dashboard.html", username=username, role=role_now)

@app.route("/profil_kambing")
def profil_kambing():
    if "username" not in session:
        return redirect(url_for("homepage_login"))

    username = session["username"]
    db_kambing = baca_json(FILE_BOLO)
    user_data = db_kambing[username]

    return render_template(
        "profil.html",
        username=username,
        role=user_data.get("role", "staff"),
        email=user_data.get("email", "-"),
        wa=user_data.get("wa", "-"),
        ig=user_data.get("ig", "-"),
        bio=user_data.get("bio", "-")
    )

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("homepage_login"))

@app.route("/")
def homepage_login():
    return render_template("index.html")

@app.route("/proses_login", methods=["POST"])
def proses_login():
    user_type = request.form.get("input_user").strip().lower()
    pass_type = request.form.get("input_pass")
    db_kambing = baca_json(FILE_BOLO)
    pass_aman = enkripsi_hatimu(pass_type)

    if user_type in db_kambing and db_kambing[user_type]["password"] == pass_aman:
        if db_kambing[user_type].get("status", "active") == "pending":
            return "<h1>❌ Login Gagal Bolo! Akun kamu sedang menunggu persetujuan!🤡</h1>"
        catat_log(user_type, "Telah masuk ke sistem(login)")
        session["username"] = user_type
        return redirect(url_for("dashboard_kambing"))
    else:
        catat_log(user_type, "Gagal login")
        return "<h1>❌ Login Gagal Bolo! Username atau Password yang kamu masukkan salah!🤡</h1>"

@app.route("/register")
def halaman_register():
    return render_template("register.html")

@app.route("/proses_register", methods=["POST"])
def proses_register():
    user_new = request.form.get("reg_user").strip().lower()
    pass_new = request.form.get("reg_pass")
    wa_new = request.form.get("reg_wa")
    bio_new = request.form.get("reg_bio")
    email_new = request.form.get("reg_email")
    ig_new = request.form.get("reg_ig")
    pilihan_role = request.form.get("reg_role")

    database = baca_json(FILE_BOLO)
    if user_new in database:
        return "<h1>❌ Pendaftaran Gagal Bolo! Username sudah dipake kocag!🤡</h1>"
    pass_aman = enkripsi_hatimu(pass_new)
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
    catat_log(user_new, "Telah mendaftar ke sistem")
    return "<h1>✅ Pendaftaran Sukses! Silakan tunggu persetujuan admin!🤡 kembali ke halaman <a href='/'>Login</a></h1>"

if __name__ == "__main__":
    app.run(debug=True)
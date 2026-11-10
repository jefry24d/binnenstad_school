from flask import Flask, render_template, request, redirect, url_for, session
import edu

app = Flask(__name__)

app.secret_key = "adelayuana"

@app.route("/", methods=["GET", "POST"])
def login_page():
    pesan = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        database = edu.baca_json(edu. FILE_BOLO)
        pass_aman = edu.enkripsi_hatimu(password)
        if username in database:
            if database[username]["password"] == pass_aman:
                if database[username].get("status", "active") == "pending":
                    pesan = "Akun Anda belum diaktifkan. Silakan hubungi admin."
                else:
                    session["username"] = username
                    edu.catat_log(username, "Login")
                    return redirect(url_for("dashboard"))
            else:
                pesan = "Password salah!"
        else:
            pesan = "Username tidak ditemukan!"
    return render_template("login.html", pesan=pesan)

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login_page"))
    username = session["username"]
    database = edu.baca_json(edu.FILE_BOLO)
    inventaris = edu.baca_json(edu.FILE_INVENTARIS)
    surat_masuk = edu.baca_json(edu.FILE_SURAT_MASUK)
    surat_keluar = edu.baca_json(edu.FILE_SURAT_KELUAR)
    log_aktivitas = edu.baca_json(edu.FILE_LOG_GLOBAL)

    user_info = database.get(username, {})
    total_stok = sum(
        item.get("stok", 0)
        for item in inventaris.values()
    )

    return render_template(
        "dashboard.html",
        username=username,
        role=user_info.get("role", "staff"),
        total_user=len(database),
        total_inventaris=len(inventaris),
        total_stok=total_stok,
        total_surat_masuk=len(surat_masuk),
        total_surat_keluar=len(surat_keluar),
        total_log=len(log_aktivitas) if isinstance(log_aktivitas, list) else 0
    )

@app.route("/inventaris")
def inventaris():
    if "username" not in session:
        return redirect(url_for("login_page"))
    username = session["username"]
    database = edu.baca_json(edu.FILE_INVENTARIS)
    data_user = edu.baca_json(edu.FILE_BOLO)
    user_info = data_user.get(username, {})

    return render_template(
        "inventaris.html",
        username=username,
        role=user_info.get("role", "staf"),
        daftar_barang=database
    )

@app.route("/logout", methods=["POST"])
def logout():
    username = session.get("username")
    if username:
        edu.catat_log(username, "Logout")
    session.clear()
    return redirect(url_for("login_page"))

if __name__ == "__main__":
    app.run(debug=True)
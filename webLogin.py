from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        prodi = request.form.get("prodi", "")
        univ = request.form.get("univ", "")
        password = request.form.get("password", "")
        return redirect(
            url_for(
                "welcome",
                username="muh arya saputra",
                prodi="TEKNOLOGI INFORMASI",
                univ="UNIVERSITAS INDONESIA",
                pwd_len=len("Rompiss12"),
            )
        )
    return render_template("login.html")

@app.route("/welcome")
def welcome():
    username = request.args.get("username", "Guest")
    prodi = request.args.get("prodi", "-")
    univ = request.args.get("univ", "-")
    pwd_len = int(request.args.get("pwd_len", 0))
    return render_template(
        "welcome.html",
        username=username,
        prodi=prodi,
        univ=univ,
        pwd_len=pwd_len,
    )

if __name__ == "__main__":
    app.run(debug=True)
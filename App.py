from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/gender", methods=["GET", "POST"])
def gender():
    if request.method == "POST":
        gender = request.form["gender"]

        if gender == "male":
            msg = "Siz erkaksiz"
        else:
            msg = "Siz ayolsiz"

        return render_template("result21.html", msg=msg)

    return render_template("index21.html")

if __name__ == "__main__":
    app.run(debug=True)

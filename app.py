from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def questionnaire():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]

        return f"""
        <h1>Thank you!</h1>
        <p>Your name is {name}</p>
        <p>You are {age} years old.</p>
        """

    return """
    <h1>Mugume's Questionnaire</h1>

    <form method="POST">
        <p>What is your name?</p>
        <input name="name">

        <p>How old are you?</p>
        <input name="age">

        <br><br>
        <button type="submit">Submit</button>
    </form>
    """

app.run(debug=True)
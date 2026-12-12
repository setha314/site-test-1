from flask import Flask
import random
import string

app = Flask(__name__)

facts = [
    "Many people experience stress when they cannot access the internet.",
    "More than 50% of young adults consider themselves dependent on smartphones.",
    "Technology addiction is a major area of scientific research.",
    "Many people respond to work messages within minutes of leaving work.",
    "Offline hobbies can help reduce technology dependence.",
    "Social networks are designed to maximise engagement.",
    "Social media has both benefits and drawbacks.",
    "Being aware of screen time can lead to healthier habits."
]

@app.route("/")
def home():
    return """
    <h1>Technology Dependency Website</h1>

    <p>
        Welcome! Click the link below to see a random fact about
        technology dependency.
    </p>

    <a href="/random_fact">View a random fact!</a>
    <a href="/coin">flip a coin</a>
    <a href="/password">passwords get your free passwords</a>
    """

@app.route("/random_fact")
def random_fact():
    return f"""
    <h1>Random Fact</h1>
    <p>{random.choice(facts)}</p>
    <a href="/random_fact">one more</a>
    <a href="/">Back to Home</a>
    """

@app.route("/coin")
def coin():
    result = random.choice(["Heads", "Tails"])

    return f"""
    <html>
    <head>
        <title>Coin Toss</title>
    </head>
    <body>

        <h1>🪙 Coin Toss</h1>

        <h2>{result}</h2>

        <a href="/coin">
            <button>Flip Again!</button>
        </a>

        <br><br>

        <a href="/">Back Home</a>

    </body>
    </html>
    """


@app.route("/password")
def password():
    chars = string.ascii_letters + string.digits + "!@#$%"
    password = "".join(random.choice(chars) for _ in range(12))

    return f"""
    <h1>Password Generator</h1>
    <p>{password}</p>
    <a href="/">back home</a>
    <a href="/password">Generate Another</a>
    """

app.run(debug=True)
from flask import Flask, jsonify

app = Flask(__name__)

employees = [
        {
            "id": 1,
            "name": "Brad Pitt",
            "role": "Backend Developer"
        },
        {
            "id": 2,
            "name": "Sarah Smith",
            "role": "UI Designer"
        },
        {
            "id": 3,
            "name": "John Smith",
            "role": "DevOps Engineer"
        }
    ]

@app.route("/")
def home():
    return jsonify({
        "message": "Employee Portal API is running"
    })

@app.route("/employees")
def get_employees():
    return jsonify(employees)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

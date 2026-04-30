from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask("Траты на комплектующие")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///project.db'
db = SQLAlchemy(app)

# id, hardware_part, price
class Hardware(db.Model):
    id = db.Column(db.Integer, primary_key=True) 
    hardware_part = db.Column(db.String(300))
    price = db.Column(db.Integer)

@app.route("/")
def main():
    hardwares = Hardware.query.all()
    total_price = sum(item.price for item in hardwares)
    return render_template("index.html", 
                           hardware_list=hardwares, 
                           total_price=total_price)

@app.route("/add", methods=["POST"])
def add_item():
    data = request.json
    hardware = Hardware(**data)
    db.session.add(hardware)
    db.session.commit()
    return "Ok"


@app.route("/clear", methods=["POST"])
def clear_all():
    Hardware.query.delete()
    db.session.commit()
    return "Ok"


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True) 
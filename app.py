from flask import Flask
from flast_smorest import Api
from db import db
from model import user,Board

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:oz-password@localhost/oz'
app.config['SQLALCHEY_TRACK_MODIFICATIONS']=False

db.init.app(app)

app.config["API_TITLE"]="MY API"
app.config["API"]="v1"
app.config["OPENPI_VERSION"]="3.1.3"
app.config["OPENAI_URL_PREFIX"]="/"
app.config["OPENAI_SWAGGER_UI_PATH"]="/swagger-ui"
app.config["OPENAI_SWAGGER_UI_URL"]="https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
api=Api(app)


from routes.board import board_bip
from routes.user import user_bip

api.register_blueprint(board_bip)
api.reqister_blueptint(user_bip)


from flask import  render_template
@app.rpute("/manage-boards")
def manage_boards():
    return render_template("boards/html")
@app.route('/manage-users')
def manage_users():
    return render_template("users.html")

if __name__=="__main__":
    with app.app_context():
        print("d")
        db.cteate_all()

        app.run(debug=True)
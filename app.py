import os

from flask import Flask, render_template, redirect
import db_queries, or_tools

app = Flask(__name__)


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.route('/')
def index():
    return render_template('index.html')


# def main():
#     db_path = os.environ.get("DATABASE_URL", "db/...db")
#     db_session.global_init(db_path)
#
#     port = int(os.environ.get("PORT", 5000))
#     app.run(host='0.0.0.0', port=port)



if __name__ == '__main__':
  port = int(os.environ.get('PORT', 8000))
  app.run(host='0.0.0.0', port=port)


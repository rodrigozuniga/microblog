import datetime
import os
from flask import Flask, render_template, url_for, request
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__,
                template_folder="C:\\Users\\rodri\\PycharmProjects\\flaskproject\\venv\\.venv\\templates",
                static_folder='C:\\Users\\rodri\\PycharmProjects\\flaskproject\\venv\\.venv\\static')

    client = MongoClient(os.getenv("MONGODB_URI"))
    print('URI',os.getenv("MONGODB_URI"))
    app.db = client.microblog
    entries = []
    old_entries = []

    @app.route("/",methods=["GET","POST"])
    def fun1():
        print(old_entries)
        if request.method == "POST" and len(request.form.get('entry-field'))>0:
            entry_content = request.form.get("entry-field")
            dt = datetime.datetime.today().strftime("%Y-%m-%d :: %H:%M:%S")
            entries.append([entry_content,dt])
            app.db.microblog_entries.insert_one({"content":entry_content,"date":dt})
            print(entries)
            x = [e for e in app.db.microblog_entries.find({})]
            for i in x:
                old_entries.append([i.get('content'), i.get('date')])
            print(old_entries)

            return render_template("index.html",entries=entries,old_entries=old_entries[1:])
        else:
            old_entries.clear()
            x = [e for e in app.db.microblog_entries.find({})]
            for i in x:
                old_entries.append([i.get('content'), i.get('date')])

            return render_template("index.html",old_entries=old_entries[1:])
    return app

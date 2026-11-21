# let's import the flask
from flask import Flask, render_template, request, redirect, url_for
import os # importing operating system module
import pymongo
from bson.objectid import ObjectId

app = Flask(__name__)

#Connect to MongoDB
MONGO_URI = 'mongodb+srv://tidianedoubayacamara_db_user:XAk5fbQk3FdHPJVJ@30daysofpython.8whblrh.mongodb.net/base_doubaya?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGO_URI)
db = client.base_doubaya
collection = db.posts

# to stop caching static file
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# Route to display all posts
@app.route('/post', methods=['GET'])
def post():
    notes = list(collection.find().sort("_id", -1))  # Sort by _id in descending order
    for note in notes:
        note['_id'] = str(note['_id'])
    return render_template('post.html', notes=notes, title='My Diary')

# Route to add a new note
@app.route('/add_note', methods=['POST'])
def add_note():
    content = request.form.get('content')
    day = request.form.get('day')

    if content:
        collection.insert_one({'content': content, 'day': day})
    return redirect(url_for('post'))



@app.route('/') # this decorator create the home route
def home ():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '30 Days Of Python Programming'
    return render_template('home.html', techs=techs, name = name, title = 'Home')

@app.route('/about')
def about():
    name = '30 Days Of Python Programming'
    return render_template('about.html', name = name, title = 'About Us')

@app.route('/result')
def result():
    return render_template('result.html')


if __name__ == '__main__':
    # for deployment
    # to make it work for both production and development
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
# let's import the flask
from flask import Flask, render_template, request, redirect, url_for, abort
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

@app.route('/edit_note/<note_id>', methods=['GET', 'POST'])
def edit_note(note_id):
    if not ObjectId.is_valid(note_id):
        abort(404)

    note = collection.find_one({'_id': ObjectId(note_id)})
    if not note:
        abort(404)

    if request.method == 'POST':
        content = request.form.get('content')
        day = request.form.get('day')

        if content:
            collection.update_one(
                {'_id': ObjectId(note_id)},
                {'$set': {'content': content, 'day': day}}
            )
        return redirect(url_for('post'))

    notes = list(collection.find().sort("_id", -1))
    for item in notes:
        item['_id'] = str(item['_id'])
    note['_id'] = str(note['_id'])
    return render_template(
        'post.html',
        notes=notes,
        editing_note=note,
        title='Edit Note'
    )

@app.route('/delete_note/<note_id>', methods=['POST'])
def delete_note(note_id):
    if not ObjectId.is_valid(note_id):
        abort(404)

    collection.delete_one({'_id': ObjectId(note_id)})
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
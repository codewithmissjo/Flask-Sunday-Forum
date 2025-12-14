from flask import Flask, render_template, request, redirect
app = Flask(__name__)

posts1 = [
  {"name": "big bird", "content": "I like seeds."},
  {"name": "oscar", "content": "I like trash."}
]

@app.route('/')
def index():
  return render_template("index.html", posts=posts1)

@app.route('/message')
def show_form():
  return render_template("form.html")

# process form
@app.route('/do-post', methods=['POST'])
def do_post():
  name = request.form.get('username')
  content = request.form.get('message')
  posts1.append({"name": name, "content": content})
  return redirect('/')

# look at a route that does both GET and POST
# maybe form validation

if __name__ == '__main__':
  app.run()

from flask import Flask, render_template

app = Flask(__name__)

# Default route added using a decorator,
# for view function 'welcome'
@app.route('/')
def welcome():
# Use render_template() and pass the HTML file name,
# to be rendered, to the browser.
# The file should be present, in the 'templates' folder.
    return render_template("exercise.html")

# Start with flask web app, with debug as True,
# only if this is the starting page
if(__name__ == "__main__"):
    app.run(debug=True)
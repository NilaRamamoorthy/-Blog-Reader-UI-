from flask import Flask, render_template

app = Flask(__name__)

@app.route("/blogs")
def blogs():
    blog_list = [
        {
            "title": "Flask for Beginners",
            "author": "Alice",
            "snippet": "Learn how to build simple web apps using Flask.",
            "image": "blog1.jpg",
            "featured": True
        },
        {
            "title": "Understanding Jinja2",
            "author": "Bob",
            "snippet": "A deep dive into templating with Jinja2 in Flask.",
            "image": "blog2.jpg",
            "featured": False
        },
        {
            "title": "Deploying Flask Apps",
            "author": "Carol",
            "snippet": "Tips for deploying your Flask projects to production.",
            "image": "blog3.avif",
            "featured": True
        }
    ]
    return render_template("blogs.html", blogs=blog_list)

if __name__ == "__main__":
    app.run(debug=False)

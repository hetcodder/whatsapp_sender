from flask import Flask, render_template, request
import urllib.parse

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    links = []

    if request.method == 'POST':
        numbers = request.form['numbers'].split(',')
        message = request.form['message']

        encoded_message = urllib.parse.quote(message)

        for num in numbers:
            num = ''.join(filter(str.isdigit, num))

            if len(num) == 10:
                num = "91" + num

            if len(num) < 12:
                continue

            link = f"https://wa.me/{num}?text={encoded_message}"
            links.append(link)

    return render_template('index.html', links=links)


if __name__ == '__main__':
    app.run()
from flask import Flask, render_template

app = Flask(__name__)

# Replace with actual client IPs and streams
STREAM_URLS = [
    'http://31.0.2.161:5000/video',
    'http://31.0.3.66:5000/video',
    'http://192.168.0.70:5000/video',
    'http://192.168.0.58:5000/video',
    'http://192.168.0.109:5000/video',
    'http://192.168.0.109:5000/video',
]

@app.route('/')
def index():
    return render_template('index.html', streams=STREAM_URLS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
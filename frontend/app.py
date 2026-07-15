from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    """Ana sayfa"""
    return render_template('index.html')


@app.route('/index.html')
def index_html():
    """Ana sayfa (alternatif rota)"""
    return render_template('index.html')


@app.route('/about')
def about():
    """Hakkımızda sayfası"""
    return render_template('about.html')


@app.route('/about.html')
def about_html():
    """Hakkımızda sayfası (alternatif rota)"""
    return render_template('about.html')


@app.route('/faq')
def faq():
    """Sık sorulanlar sayfası"""
    return render_template('faq.html')


@app.route('/faq.html')
def faq_html():
    """Sık sorulanlar sayfası (alternatif rota)"""
    return render_template('faq.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

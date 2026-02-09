from flask import Flask, render_template, request
from scrapers.site_scraper import scrape_products
from comparator.compare import compare_products

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('base.html')

@app.route('/compare', methods=['POST'])
def compare():
    url1 = request.form['url1']
    url2 = request.form['url2']
    
    products1 = scrape_products(url1)
    products2 = scrape_products(url2)
    
    available, unavailable = compare_products(products1, products2)
    
    return render_template('available.html', products=available), render_template('unavailable.html', products=unavailable)

if __name__ == '__main__':
    app.run(debug=True)
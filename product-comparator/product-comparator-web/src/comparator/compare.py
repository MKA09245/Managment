from flask import Blueprint, render_template, request
from ..scrapers.site_scraper import scrape_product_data

comparator_bp = Blueprint('comparator', __name__)

@comparator_bp.route('/compare', methods=['GET', 'POST'])
def compare():
    available_products = []
    unavailable_products = []
    
    if request.method == 'POST':
        urls = request.form.getlist('urls')
        for url in urls:
            product_data = scrape_product_data(url)
            if product_data:
                available_products.append(product_data)
            else:
                unavailable_products.append(url)

    return render_template('available.html', products=available_products), render_template('unavailable.html', urls=unavailable_products)
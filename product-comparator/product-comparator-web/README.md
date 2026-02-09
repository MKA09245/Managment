# Product Comparator Web

This project is a web application designed to compare products from different websites. It allows users to input URLs of product pages and retrieves relevant information to display in a user-friendly format.

## Features

- **Product Comparison**: Users can compare available and unavailable products side by side.
- **Web Scraping**: The application scrapes product details such as article number, name, and model from specified URLs.
- **Responsive Design**: The web interface is designed to be user-friendly and responsive.

## Project Structure

```
product-comparator-web
├── src
│   ├── app.py                # Main application file
│   ├── templates             # HTML templates for rendering pages
│   │   ├── base.html         # Base template for the application
│   │   ├── available.html     # Template for displaying available products
│   │   └── unavailable.html   # Template for displaying unavailable products
│   ├── static                # Static files (CSS, JS, images)
│   │   └── css
│   │       └── styles.css    # Styles for the application
│   ├── scrapers              # Web scraping logic
│   │   ├── __init__.py       # Init file for scrapers package
│   │   └── site_scraper.py   # Logic for scraping product data from websites
│   ├── models                # Data models
│   │   └── product.py        # Product data model
│   ├── comparator            # Logic for comparing products
│   │   └── compare.py        # Comparison logic
│   └── utils                 # Utility functions
│       └── http.py           # HTTP utility functions for making requests
├── tests                     # Test cases for the application
│   └── test_comparator.py    # Tests for the comparator functionality
├── requirements.txt          # Python package dependencies
└── README.md                 # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd product-comparator-web
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python src/app.py
   ```
2. Open your web browser and go to `http://localhost:5000` to access the application.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
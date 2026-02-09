class Product:
    def __init__(self, article, name, model):
        self.article = article
        self.name = name
        self.model = model

    def __repr__(self):
        return f"Product(article={self.article}, name={self.name}, model={self.model})"
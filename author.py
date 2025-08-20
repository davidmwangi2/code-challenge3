
class Author:
    def __init__(self, name):
        if not isinstance(name, str):
            raise TypeError("Author name must be a string.")
        if len(name.strip()) == 0:
            raise ValueError("Author name must be longer than 0 characters.")
        self._name = name  # set once here

    @property
    def name(self):
        return self._name

    def __setattr__(self, key, value):
        if key == '_name' and hasattr(self, '_name'):
            raise AttributeError("Cannot change author name after instantiation.")
        super().__setattr__(key, value)

    def articles(self):
        from article import Article
        return [article for article in Article.all if article.author == self]

    def magazines(self):
        return list({article.magazine for article in self.articles()})

    def add_article(self, magazine, title):
        from article import Article
        return Article(self, magazine, title)

    def topic_areas(self):
        if not self.articles():
            return None
        return list({mag.category for mag in self.magazines()})

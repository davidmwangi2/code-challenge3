
class Magazine:
    all = []

    def __init__(self, name, category):
        self.name = name  # uses setter for validation
        self.category = category  # uses setter for validati
        Magazine.all.append(self)

    # -------- name property --------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 2 <= len(value) <= 16:
            self._name = value
        else:
            raise ValueError("Name must be a string between 2 and 16 characters.")

    # -------- category property --------
    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if isinstance(value, str) and len(value.strip()) > 0:
            self._category = value
        else:
            raise ValueError("Category must be a non-empty string.")

    # -------- instance methods --------
    def articles(self):
        from article import Article
        return [article for article in Article.all if article.magazine == self]

    def contributors(self):
        return list({article.author for article in self.articles()})

    def article_titles(self):
        articles = self.articles()
        if articles:
            return [article.title for article in articles]
        return None

    def contributing_authors(self):
        authors = self.contributors()
        result = [author for author in authors if len(
            [a for a in self.articles() if a.author == author]
        ) > 2]
        return result if result else None

    # -------- class method --------
    @classmethod
    def top_publisher(cls):
        from article import Article
        if not Article.all:
            return None
        return max(cls.all, key=lambda mag: len(mag.articles()), default=None)

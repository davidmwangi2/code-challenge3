
from author import Author
from article import Article
from magazine import Magazine

print("\n Sample Data Setup for Author, Article, and Magazine Relationships\n")

# Create Authors
author1 = Author("Carry Bradshaw")
author2 = Author("Nathaniel Hawthorne")
author3 = Author("Giorgio Faletti")

# Create Magazines
mag1 = Magazine("Vogue", "Fashion")
mag2 = Magazine("AD", "Architecture")
mag3 = Magazine("GQ", "Lifestyle")

# Create Articles manually
article1 = Article(author1, mag1, "How to wear a tutu with style")
article2 = Article(author1, mag2, "2023 Eccentric Design Trends")
article3 = Article(author1, mag2, "Carrara Marble is so 2020")
article4 = Article(author1, mag1, "Dating life in NYC")
article5 = Article(author2, mag1, "Single and thriving")
article6 = Article(author2, mag2, "Gothic Revival in Modern Homes")

# Using add_article method
author2.add_article(mag3, "Power Dressing in Milan")
author2.add_article(mag3, "Cultural Identity in Italian Fashion")

# Print out results
print(" All Articles:")
for article in Article.all:
    print(f"- '{article.title}' by {article.author.name} in {article.magazine.name}")

print("\n Author -> Articles:")
print(f"{author1.name}: {[a.title for a in author1.articles()]}")
print(f"{author2.name}: {[a.title for a in author2.articles()]}")
print(f"{author3.name}: {author3.articles()}")

print("\n Author -> Magazines:")
print(f"{author1.name}: {[m.name for m in author1.magazines()]}")
print(f"{author2.name}: {[m.name for m in author2.magazines()]}")

print("\n Author -> Topic Areas:")
print(f"{author1.name}: {author1.topic_areas()}")
print(f"{author2.name}: {author2.topic_areas()}")
print(f"{author3.name}: {author3.topic_areas()}")

print("\n Magazine -> Articles:")
print(f"{mag1.name}: {[a.title for a in mag1.articles()]}")
print(f"{mag2.name}: {[a.title for a in mag2.articles()]}")

print("\n Magazine -> Contributors:")
print(f"{mag1.name}: {[a.name for a in mag1.contributors()]}")
print(f"{mag3.name}: {[a.name for a in mag3.contributors()]}")

print("\n Magazine -> Contributing Authors (3+ articles):")
print(f"{mag1.name}: {[a.name for a in (mag1.contributing_authors() or [])]}")
print(f"{mag2.name}: {[a.name for a in (mag2.contributing_authors() or [])]}")
print(f"{mag3.name}: {[a.name for a in (mag3.contributing_authors() or [])]}")

print("\n Top Publisher:")
top_mag = Magazine.top_publisher()
print(f"{top_mag.name if top_mag else 'None'}")

print("\n Debug complete.\n")

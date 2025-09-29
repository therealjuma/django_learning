from enum import Enum

class Post:
    def __init__(self, title, slug, status, publish_date):
        self.title = title
        self.slug = slug
        self.status = status   # "DF" or "PB"
        self.publish_date = publish_date  # (year, month, day)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        year, month, day = self.publish_date
        return f"/blog/{year}/{month}/{day}/{self.slug}/"
    

    class Status(Enum):
        DRAFT = "DF"
        PUBLISHED = "PB"


p = Post("My First Post", "my-first-post", "PB", (2025, 9, 29))
print(Post.Status.DRAFT.value)
print(Post.Status.PUBLISHED.value)

print(p.get_absolute_url())

p = Post("My First Post", "my-first-post", Post.Status.PUBLISHED, (2025, 9, 29))
print(p.status)
import re


def slugify(title):
    """Turn a post title into a URL slug.

    "Hello World" becomes "hello-world".
    """
    slug = title.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[-\s]+", "-", slug)
    return slug.strip("-")



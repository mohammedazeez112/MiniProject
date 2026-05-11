from app import create_app
from models import Product

app = create_app()
with app.app_context():
    p = Product.query.get(17)
    if p:
        print(f"ID 17: {p.name}")
        print(f"IMAGE: {p.image_url}")
    else:
        print("ID 17 NOT FOUND")

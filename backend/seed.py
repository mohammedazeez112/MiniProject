from app import create_app
from models import db, Product, ProductImage
import os
import time

db_path = os.path.join('instance', 'ecommerce.db')
if os.path.exists(db_path):
    try:
        os.remove(db_path)
    except:
        pass

app = create_app()
with app.app_context():
    db.create_all()
    ts = int(time.time())
    
    seed_data = [
        # ELECTRONICS & ACCESSORIES (21 Items)
        {"name": "Google Pixel 8 Pro", "p": 999, "c": "Electronics", "ids": ["photo-1598327105666-5b89351aff97", "photo-1511707171634-5f897ff02aa9", "photo-1616348436168-de43ad0db179"]},
        {"name": "Microsoft Surface Laptop", "p": 1299, "c": "Electronics", "ids": ["photo-1588872657578-7efd1f1555ed", "photo-1496181133206-80ce9b88a853", "photo-1517336714731-489689fd1ca8"]},
        {"name": "Samsung Galaxy S24", "p": 899, "c": "Electronics", "ids": ["photo-1610945415295-d9bbf067e59c", "photo-1551817958-c052569c6764", "photo-1610945265064-0e34e5519bbf"]},
        {"name": "Sony Noise Cancelling Headphones", "p": 349, "c": "Accessories", "ids": ["photo-1505740420928-5e560c06d30e", "photo-1546435770-a3e4265029b6", "photo-1484704849700-f032a568e944"]},
        {"name": "Logitech MX Master Mouse", "p": 99, "c": "Accessories", "ids": ["photo-1615663245857-ac93bb7c39e7", "photo-1527814050087-37a3d713ee01", "photo-1612444533734-47b05d1f795b"]},
        {"name": "Nintendo Switch OLED", "p": 349, "c": "Gaming", "ids": ["photo-1578303512597-81e6cc155b3e", "photo-1595015255184-899b0931380d", "photo-1605901309584-818e25960a8f"]},
        {"name": "Dyson V15 Vacuum", "p": 749, "c": "Home", "ids": ["photo-1558317374-067fb5f30001", "photo-1520170350707-b2da59c70f05", "photo-1555529669-226976147150"]},
        {"name": "KitchenAid Artisan Mixer", "p": 449, "c": "Kitchen", "ids": ["photo-1578643463396-0997cb5328c1", "photo-1594385208974-2e75f9d8a847", "photo-1591011317511-9e4726e643f1"]},
        {"name": "Kindle Scribe Tablet", "p": 339, "c": "Electronics", "ids": ["photo-1544244015-0df4b3ffc6b0", "photo-1592434134753-a70baf7979d7", "photo-1589998059171-988d887df643"]},
        {"name": "GoPro HERO12 Black", "p": 399, "c": "Electronics", "ids": ["photo-1502920917128-1aa500764cbd", "photo-1566650554919-44ee6bcd29a8", "photo-1466154302353-918947608d17"]},
        {"name": "Yeti Rambler Tumbler", "p": 45, "c": "Accessories", "ids": ["photo-1517142089942-ba376ce32a2e", "photo-1602143303410-71995c234658", "photo-1584622650111-993a426fbf0a"]},
        {"name": "AirPods Pro (2nd Gen)", "p": 249, "c": "Accessories", "ids": ["photo-1603351154351-5e2d0600bb77", "photo-1588156979435-379b9d802b0a", "photo-1592381429212-94d5ff9d39c3"]},
        {"name": "Herman Miller Aeron Chair", "p": 1895, "c": "Office", "ids": ["photo-1592078615290-033ee584e267", "photo-1581091226825-a6a2a5aee158", "photo-1567532939604-b6b5b0db2a04"]},
        {"name": "Canon EOS R5 Camera", "p": 3899, "c": "Electronics", "ids": ["photo-1516035069371-29a1b244cc32", "photo-1516724562728-afc824a36e84", "photo-1519741497674-611481863552"]},
        {"name": "DJI Mini 4 Pro Drone", "p": 759, "c": "Gaming", "ids": ["photo-1507582020474-9a35b7d455d9", "photo-1473968512445-3b7c03f423c5", "photo-1506947411487-a56738267384"]},
        {"name": "Philips Hue Starter Kit", "p": 199, "c": "Home", "ids": ["photo-1513506003901-1e6a229e2d15", "photo-1550524514-9636edba3118", "photo-1558002038-1055907df827"]},
        {"name": "Bose Smart Soundbar", "p": 799, "c": "Home", "ids": ["photo-1545454675-3531b543be5d", "photo-1543269865-cbf427effbad", "photo-1511671782779-c97d3d27a1d4"]},
        {"name": "Razer BlackWidow Keyboard", "p": 199, "c": "Gaming", "ids": ["photo-1511467687858-23d96c32e4ae", "photo-1618335829737-2228915674e0", "photo-1587829741301-dc798b83add3"]},
        {"name": "Garmin Fenix Watch", "p": 699, "c": "Wearables", "ids": ["photo-1523275335684-37898b6baf30", "photo-1517502884422-41eaead166d4", "photo-1508685096489-7aac291ba553"]},
        {"name": "Marshall Emberton Speaker", "p": 169, "c": "Accessories", "ids": ["photo-1619983081563-430f63602796", "photo-1545013149-41844b3f8ee2", "photo-1583394838336-acd977736f90"]},
        {"name": "Fujifilm Instax Mini", "p": 79, "c": "Lifestyle", "ids": ["photo-1512499617640-c74ae3a79d37", "photo-1526170315873-3a98ce514ea6", "photo-1516724562728-afc824a36e84"]},

        # CURATED FASHION (6 Items)
        {"name": "Patagonia Nano Puff Jacket", "p": 149, "c": "Fashion", "ids": ["photo-1591047139829-d91aecb6caea", "photo-1544441893-675973e31985", "photo-1445205170230-053b83016050"]},
        {"name": "Nike Air Max Sneakers", "p": 160, "c": "Fashion", "ids": ["photo-1542291026-7eec264c27ff", "photo-1514989940723-e8e51635b782", "photo-1549298916-b41d501d3772"]},
        {"name": "Levi's 501 Original Jeans", "p": 89, "c": "Fashion", "ids": ["photo-1542272604-787c3835535d", "photo-1541099649105-f69ad21f3246", "photo-1582552938357-32b906df40cb"]},
        {"name": "Ray-Ban Aviator Sunglasses", "p": 175, "c": "Fashion", "ids": ["photo-1572635196237-14b3f281503f", "photo-1511499767390-903390e6f647", "photo-1509695507497-903c140c43b0"]},
        {"name": "Fossil Heritage Leather Bag", "p": 225, "c": "Fashion", "ids": ["photo-1548036328-c9fa89d128fa", "photo-1547949003-9792a18a2601", "photo-1590874103328-eac38a683ce7"]},
        {"name": "Ralph Lauren Polo Shirt", "p": 110, "c": "Fashion", "ids": ["photo-1581655353564-df123a1eb820", "photo-1602810318383-e386cc2a3ccf", "photo-1624378439575-d8705ad7ae80"]}
    ]

    for item in seed_data:
        urls = [f"https://images.unsplash.com/{img_id}?auto=format&fit=crop&q=80&w=800&v={ts}" for img_id in item["ids"]]
        p = Product(name=item["name"], description=f"The premium {item['name']} from AMAZON is designed for excellence.", price=item["p"], stock=50, category=item["c"], image_url=urls[0])
        db.session.add(p)
        db.session.flush()
        for url in urls:
            db.session.add(ProductImage(product_id=p.id, url=url))
            
    db.session.commit()
    print(f"AMAZON COLLECTION UPDATED! Brand launched. Version: {ts}")

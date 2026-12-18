from flask import Flask, request, redirect, url_for, render_template_string
from db import init_db
from models import User, Category, Product
from dao import UserDAO, CategoryDAO, ProductDAO, OrderDAO

app = Flask(__name__)
init_db()

user_dao = UserDAO()
cat_dao = CategoryDAO()
prod_dao = ProductDAO()
order_dao = OrderDAO()

HTML = """
<!doctype html>
<html>
<head><meta charset="utf-8"><title>ESHOP Web (DAO)</title></head>
<body style="font-family: Arial, sans-serif; max-width: 960px; margin: 24px auto;">
  <h2>ESHOP - Flask + DAO</h2>

  <h3>Thêm User</h3>
  <form method="post" action="/users">
    <input name="email" type="email" placeholder="email@eshop.vn" required>
    <input name="password" placeholder="password" required>
    <select name="role">
      <option value="user">user</option>
      <option value="admin">admin</option>
    </select>
    <button type="submit">Thêm User</button>
  </form>

  <h3>Thêm Category</h3>
  <form method="post" action="/categories">
    <input name="name" placeholder="Tên danh mục" required>
    <input name="thumbnail" placeholder="thumbnail.png">
    <button type="submit">Thêm Category</button>
  </form>

  <h3>Thêm Product</h3>
  <form method="post" action="/products">
    <input name="name" placeholder="Tên sản phẩm" required>
    <input name="price" type="number" step="1" placeholder="Giá" required>
    <input name="quantity" type="number" value="10" required>
    <select name="category_id">
      <option value="">-- Không chọn --</option>
      {% for c in categories %}
        <option value="{{ c.id }}">{{ c.name }}</option>
      {% endfor %}
    </select>
    <button type="submit">Thêm Product</button>
  </form>

  <h3>Users</h3>
  <table border="1" cellpadding="6" cellspacing="0" width="100%">
    <tr><th>ID</th><th>Email</th><th>Role</th></tr>
    {% for u in users %}
      <tr><td>{{ u.id }}</td><td>{{ u.email }}</td><td>{{ u.role }}</td></tr>
    {% endfor %}
  </table>

  <h3>Categories</h3>
  <table border="1" cellpadding="6" cellspacing="0" width="100%">
    <tr><th>ID</th><th>Name</th><th>Thumbnail</th></tr>
    {% for c in categories %}
      <tr><td>{{ c.id }}</td><td>{{ c.name }}</td><td>{{ c.thumbnail or "" }}</td></tr>
    {% endfor %}
  </table>

  <h3>Products</h3>
  <table border="1" cellpadding="6" cellspacing="0" width="100%">
    <tr><th>ID</th><th>Name</th><th>Price</th><th>Qty</th><th>Category ID</th></tr>
    {% for p in products %}
      <tr><td>{{ p.id }}</td><td>{{ p.name }}</td><td>{{ p.price }}</td><td>{{ p.quantity }}</td><td>{{ p.category_id }}</td></tr>
    {% endfor %}
  </table>

  <p><b>Orders hiện có:</b> {{ orders|length }}</p>
</body>
</html>
"""


@app.get("/")
def index():
    return render_template_string(
        HTML,
        users=user_dao.get_all(),
        categories=cat_dao.get_all(),
        products=prod_dao.get_all(),
        orders=order_dao.get_all(),
    )


@app.post("/users")
def create_user():
    email = request.form["email"].strip()
    password = request.form["password"].strip()
    role = request.form.get("role", "user").strip() or "user"
    if email and password:
        user_dao.create(User(None, email, password, role))
    return redirect(url_for("index"))


@app.post("/categories")
def create_category():
    name = request.form["name"].strip()
    thumb = request.form.get("thumbnail", "").strip() or None
    if name:
        cat_dao.create(Category(None, name, thumb))
    return redirect(url_for("index"))


@app.post("/products")
def create_product():
    name = request.form["name"].strip()
    price = float(request.form["price"])
    qty = int(request.form["quantity"])
    cat_id_raw = request.form.get("category_id", "").strip()
    cat_id = int(cat_id_raw) if cat_id_raw else None
    if name:
        prod_dao.create(Product(None, name, price, qty, 0, None, cat_id))
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)

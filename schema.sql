
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS menu_items;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'customer'
);

CREATE TABLE menu_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price_cents INTEGER NOT NULL CHECK (price_cents >= 0),
    available INTEGER NOT NULL DEFAULT 1
        CHECK (available IN (0, 1))
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    customer_name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    notes TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    menu_item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
);

INSERT INTO menu_items (name, category, price_cents)
VALUES
    ('Cuban Coffee', 'Drinks', 250),
    ('Cafe con Leche', 'Drinks', 350),
    ('Cortadito', 'Drinks', 300),
    ('Cuban Sandwich', 'Food', 950),
    ('Ham Croquette', 'Food', 225),
    ('Guava Pastry', 'Desserts', 325);

INSERT INTO orders (customer_name, status, notes)
VALUES
    ('Carlos', 'pending', 'Extra sugar'),
    ('Maria', 'preparing', 'No onions'),
    ('Ana', 'completed', 'Takeout');

INSERT INTO order_items (order_id, menu_item_id, quantity)
VALUES
    (1, 1, 2),
    (2, 4, 1),
    (3, 6, 2);

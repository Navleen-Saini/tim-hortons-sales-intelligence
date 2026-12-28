
-- =========================================
-- TIM HORTONS SALES INTELLIGENCE
-- Database Schema
-- =========================================

-- 1. Stores
CREATE TABLE stores (
    store_id INT PRIMARY KEY,
    store_name VARCHAR(70) NOT NULL,
    city VARCHAR(50),
    province VARCHAR(50)
);

-- 2. Products
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price NUMERIC(10,2) NOT NULL,
    CHECK (price >= 0)
);

-- 3. Dates
CREATE TABLE dates (
    date_id DATE PRIMARY KEY,
    day_name VARCHAR(20),
    month INT,
    quarter INT,
    year INT
);

-- 4. Orders
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    store_id INT REFERENCES stores(store_id),
    order_date DATE REFERENCES dates(date_id),
    payment_method VARCHAR(30),
    order_time TIME,
    order_status VARCHAR(20) DEFAULT 'Completed',
    CHECK (order_status IN ('Completed', 'Cancelled', 'Refunded'))
);

-- 5. Order Details
CREATE TABLE order_details (
    order_detail_id INT PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    quantity INT NOT NULL CHECK (quantity >= 0),
    unit_price NUMERIC(10,2) NOT NULL CHECK (unit_price >= 0)
);

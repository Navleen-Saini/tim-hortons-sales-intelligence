
-- =========================================
-- TIM HORTONS SALES INTELLIGENCE
-- SQL Views
-- =========================================

-- 1. Completed Sales
CREATE VIEW vw_completed_sales AS
SELECT
    o.order_id,
    o.order_date,
    o.order_time,
    o.payment_method,
    od.product_id,
    od.quantity,
    od.unit_price,
    od.quantity * od.unit_price AS line_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed';


-- 2. Daily Revenue
CREATE VIEW vw_daily_revenue AS
SELECT
    d.date_id,
    COALESCE(SUM(od.quantity * od.unit_price), 0) AS daily_revenue,
    COUNT(DISTINCT o.order_id) AS completed_orders
FROM dates AS d
LEFT JOIN orders AS o
    ON d.date_id = o.order_date
    AND o.order_status = 'Completed'
LEFT JOIN order_details AS od
    ON o.order_id = od.order_id
GROUP BY d.date_id;


-- 3. Product Performance
CREATE VIEW vw_product_performance AS
SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(od.quantity) AS total_quantity_sold,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM order_details AS od
JOIN products AS p
    ON od.product_id = p.product_id
JOIN orders AS o
    ON od.order_id = o.order_id
WHERE o.order_status = 'Completed'
GROUP BY
    p.product_id,
    p.product_name,
    p.category;

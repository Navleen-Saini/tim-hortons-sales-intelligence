
-- =================================================
-- TIM HORTONS SALES INTELLIGENCE
-- Business Analysis Queries
-- =================================================


-- 1. Total Revenue, Completed Orders and AOV

SELECT
    COUNT(DISTINCT o.order_id) AS completed_orders,
    ROUND(SUM(od.quantity * od.unit_price), 2) AS total_revenue,
    ROUND(
        SUM(od.quantity * od.unit_price)
        / COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed';


-- 2. Revenue by Product Category

SELECT
    p.category,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
JOIN products AS p
    ON od.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY p.category
ORDER BY total_revenue DESC;


-- 3. Top 10 Products by Revenue

SELECT
    p.product_name,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
JOIN products AS p
    ON od.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY total_revenue DESC
LIMIT 10;


-- 4. Top 10 Products by Quantity Sold

SELECT
    p.product_name,
    SUM(od.quantity) AS total_quantity_sold
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
JOIN products AS p
    ON od.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity_sold DESC
LIMIT 10;


-- 5. Revenue by Payment Method

SELECT
    o.payment_method,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed'
GROUP BY o.payment_method
ORDER BY total_revenue DESC;


-- 6. Revenue by Hour

SELECT
    EXTRACT(HOUR FROM o.order_time) AS order_hour,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed'
GROUP BY order_hour
ORDER BY order_hour;


-- 7. Revenue by Weekday

SELECT
    d.day_name,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
JOIN dates AS d
    ON o.order_date = d.date_id
WHERE o.order_status = 'Completed'
GROUP BY d.day_name
ORDER BY
    CASE d.day_name
        WHEN 'Monday' THEN 1
        WHEN 'Tuesday' THEN 2
        WHEN 'Wednesday' THEN 3
        WHEN 'Thursday' THEN 4
        WHEN 'Friday' THEN 5
        WHEN 'Saturday' THEN 6
        WHEN 'Sunday' THEN 7
    END;


-- 8. Monthly Revenue

SELECT
    EXTRACT(MONTH FROM o.order_date) AS month_number,
    SUM(od.quantity * od.unit_price) AS monthly_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed'
GROUP BY month_number
ORDER BY month_number;


-- 9. Weekday vs Weekend Revenue

SELECT
    CASE
        WHEN EXTRACT(ISODOW FROM o.order_date) >= 6
            THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    SUM(od.quantity * od.unit_price) AS total_revenue
FROM orders AS o
JOIN order_details AS od
    ON o.order_id = od.order_id
WHERE o.order_status = 'Completed'
GROUP BY day_type;


-- 10. Average Order Value by Payment Method

SELECT
    order_totals.payment_method,
    ROUND(AVG(order_total), 2) AS average_order_value
FROM (
    SELECT
        o.order_id,
        o.payment_method,
        SUM(od.quantity * od.unit_price) AS order_total
    FROM orders AS o
    JOIN order_details AS od
        ON o.order_id = od.order_id
    WHERE o.order_status = 'Completed'
    GROUP BY o.order_id, o.payment_method
) AS order_totals
GROUP BY order_totals.payment_method
ORDER BY average_order_value DESC;


-- 11. Average Daily Revenue Across All 365 Days

SELECT
    ROUND(AVG(daily_revenue), 2) AS average_daily_revenue
FROM (
    SELECT
        d.date_id,
        COALESCE(SUM(od.quantity * od.unit_price), 0) AS daily_revenue
    FROM dates AS d
    LEFT JOIN orders AS o
        ON d.date_id = o.order_date
        AND o.order_status = 'Completed'
    LEFT JOIN order_details AS od
        ON o.order_id = od.order_id
    GROUP BY d.date_id
) AS daily_totals;

SELECT
    SUM(amount) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(amount) / COUNT(DISTINCT order_id) AS avg_order_value
FROM sales;

SELECT ship_state, SUM(amount) AS revenue
FROM sales
GROUP BY
    ship_state
ORDER BY revenue DESC
LIMIT 10;

SELECT category, SUM(amount) AS revenue
FROM sales
GROUP BY
    category
ORDER BY revenue DESC;

SELECT
    fulfilment,
    SUM(amount) AS revenue,
    COUNT(*) AS total_orders
FROM sales
GROUP BY
    fulfilment;

SELECT month, SUM(amount) AS revenue
FROM sales
WHERE
    month != 3
GROUP BY
    month
ORDER BY month;

SELECT size, SUM(amount) AS revenue
FROM sales
GROUP BY
    size
ORDER BY revenue DESC;
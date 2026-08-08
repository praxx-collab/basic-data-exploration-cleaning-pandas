-- ===================================================
-- Query 4 : Customers Who Never Had Any Item Delivered
-- ===================================================

SELECT DISTINCT

    c.customer_id,
    c.customer_name

FROM customers c

JOIN orders o
ON c.customer_id = o.customer_id

WHERE NOT EXISTS (

    SELECT 1

    FROM orders o2

    WHERE o2.customer_id = c.customer_id
      AND o2.order_status = 'Delivered'

)

ORDER BY c.customer_id;

-- ===================================================
-- Query 5 : Products with More Returns than Purchases
-- ===================================================

SELECT

    p.product_id,
    p.product_name,

    SUM(
        CASE
            WHEN o.order_status = 'Returned'
            THEN oi.quantity
            ELSE 0
        END
    ) AS returned_quantity,

    SUM(
        CASE
            WHEN o.order_status <> 'Returned'
            THEN oi.quantity
            ELSE 0
        END
    ) AS purchased_quantity

FROM products p

JOIN order_items oi
ON p.product_id = oi.product_id

JOIN orders o
ON oi.order_id = o.order_id

GROUP BY

    p.product_id,
    p.product_name

HAVING

    returned_quantity > purchased_quantity

ORDER BY

    returned_quantity DESC;

-- ===================================================
-- Query 6 : Return Rate Per Category
-- ===================================================

SELECT

    p.category,

    SUM(
        CASE
            WHEN o.order_status = 'Returned'
            THEN oi.quantity
            ELSE 0
        END
    ) AS returned_items,

    SUM(oi.quantity) AS total_items,

    ROUND(

        (
            SUM(
                CASE
                    WHEN o.order_status = 'Returned'
                    THEN oi.quantity
                    ELSE 0
                END
            ) * 100.0
        ) / SUM(oi.quantity),

        2

    ) AS return_rate_percent

FROM products p

JOIN order_items oi
ON p.product_id = oi.product_id

JOIN orders o
ON oi.order_id = o.order_id

GROUP BY

    p.category

ORDER BY

    return_rate_percent DESC;    
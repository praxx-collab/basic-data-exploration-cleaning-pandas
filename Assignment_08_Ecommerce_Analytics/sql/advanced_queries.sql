-- ===================================================
-- Query 7 : Running Total of Revenue per Region
-- ===================================================

SELECT

    o.region_code,

    o.order_date,

    ROUND(SUM(oi.total_price), 2) AS daily_revenue,

    ROUND(
        SUM(SUM(oi.total_price))
        OVER (
            PARTITION BY o.region_code
            ORDER BY o.order_date
        ),
        2
    ) AS running_total

FROM orders o

JOIN order_items oi
ON o.order_id = oi.order_id

GROUP BY

    o.region_code,
    o.order_date

ORDER BY

    o.region_code,
    o.order_date;

-- ===================================================
-- Query 8 : Ranking Products by Revenue (DENSE_RANK)
-- ===================================================

SELECT

    p.category,

    p.product_name,

    ROUND(SUM(oi.total_price), 2) AS total_revenue,

    DENSE_RANK() OVER (

        PARTITION BY p.category

        ORDER BY SUM(oi.total_price) DESC

    ) AS rank_in_category

FROM products p

JOIN order_items oi
ON p.product_id = oi.product_id

GROUP BY

    p.product_id,
    p.product_name,
    p.category

ORDER BY

    p.category,
    rank_in_category;    


-- ===================================================
-- Query 9 : LAG / LEAD Analysis
-- ===================================================

WITH customer_orders AS (

    SELECT

        customer_id,

        order_date,

        LAG(order_date) OVER (

            PARTITION BY customer_id
            ORDER BY order_date

        ) AS previous_order_date

   FROM orders

    WHERE customer_id <> -1

),

order_gaps AS (

    SELECT

        customer_id,

        order_date,

        previous_order_date,

        julianday(order_date) - julianday(previous_order_date) AS days_gap

    FROM customer_orders

),

customer_average AS (

    SELECT

        customer_id,

        AVG(days_gap) AS average_gap

    FROM order_gaps

    GROUP BY customer_id

)

SELECT

    o.customer_id,

    o.order_date,

    o.previous_order_date,

    ROUND(o.days_gap,2) AS days_gap,

   CASE
    WHEN c.average_gap IS NULL THEN 'New Customer'
    WHEN c.average_gap > 30 THEN 'At Risk'
    ELSE 'Regular'
END AS customer_status

FROM order_gaps o

JOIN customer_average c

ON o.customer_id = c.customer_id

ORDER BY

    o.customer_id,
    o.order_date;

-- ===================================================
-- Query 10 : Multiple CTEs
-- ===================================================

WITH monthly_revenue AS (

    SELECT

        o.customer_id,

        strftime('%Y-%m', o.order_date) AS order_month,

        ROUND(SUM(oi.total_price),2) AS monthly_revenue

    FROM orders o

    JOIN order_items oi
    ON o.order_id = oi.order_id

    WHERE o.customer_id <> -1

    GROUP BY

        o.customer_id,
        strftime('%Y-%m', o.order_date)

),

customer_category AS (

    SELECT

        customer_id,

        order_month,

        monthly_revenue,

        CASE

            WHEN monthly_revenue > 10000 THEN 'High'

            WHEN monthly_revenue >= 5000 THEN 'Medium'

            ELSE 'Low'

        END AS customer_category

    FROM monthly_revenue

),

category_count AS (

    SELECT

        order_month,

        customer_category,

        COUNT(*) AS customer_count

    FROM customer_category

    GROUP BY

        order_month,
        customer_category

)

SELECT *

FROM category_count

ORDER BY

    order_month,
    customer_category;


-- ===================================================
-- Query 11 : NTILE for Customer Segmentation
-- ===================================================

WITH customer_value AS (

    SELECT

        o.customer_id,

        ROUND(SUM(oi.total_price), 2) AS total_value

    FROM orders o

    JOIN order_items oi
    ON o.order_id = oi.order_id

    WHERE o.customer_id <> -1

    GROUP BY o.customer_id

),

customer_quartile AS (

    SELECT

        customer_id,

        total_value,

        NTILE(4) OVER (

            ORDER BY total_value DESC

        ) AS quartile

    FROM customer_value

)

SELECT

    customer_id,

    total_value,

    quartile,

    CASE

        WHEN quartile = 1 THEN 'Platinum'
        WHEN quartile = 2 THEN 'Gold'
        WHEN quartile = 3 THEN 'Silver'
        ELSE 'Bronze'

    END AS quartile_label

FROM customer_quartile

ORDER BY

    total_value DESC;

-- ===================================================
-- Query 12 : Year-over-Year Comparison
-- ===================================================

WITH monthly_revenue AS (

    SELECT

        CAST(strftime('%Y', o.order_date) AS INTEGER) AS year,

        CAST(strftime('%m', o.order_date) AS INTEGER) AS month,

        ROUND(SUM(oi.total_price), 2) AS revenue

    FROM orders o

    JOIN order_items oi
    ON o.order_id = oi.order_id

    GROUP BY

        year,
        month

),

yoy_data AS (

    SELECT

        year,

        month,

        revenue,

        LAG(revenue) OVER (

            PARTITION BY month
            ORDER BY year

        ) AS prev_year_revenue

    FROM monthly_revenue

)

SELECT

    year,

    month,

    revenue,

    prev_year_revenue,

    CASE

        WHEN prev_year_revenue IS NULL THEN NULL

        ELSE ROUND(

            ((revenue - prev_year_revenue) * 100.0)
            / prev_year_revenue,

            2

        )

    END AS yoy_growth_percent

FROM yoy_data

ORDER BY

    year,
    month;    

-- ===================================================
-- Query 13 : First / Last Purchased Category
-- ===================================================

WITH customer_categories AS (

    SELECT

        o.customer_id,

        o.order_date,

        p.category,

        FIRST_VALUE(p.category) OVER (

            PARTITION BY o.customer_id
            ORDER BY o.order_date

        ) AS first_category,

        LAST_VALUE(p.category) OVER (

            PARTITION BY o.customer_id
            ORDER BY o.order_date
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND UNBOUNDED FOLLOWING

        ) AS last_category

    FROM orders o

    JOIN order_items oi
    ON o.order_id = oi.order_id

    JOIN products p
    ON oi.product_id = p.product_id

    WHERE o.customer_id <> -1

)

SELECT DISTINCT

    customer_id,

    first_category,

    last_category,

    CASE

        WHEN first_category = last_category
        THEN 'No'

        ELSE 'Yes'

    END AS category_shift

FROM customer_categories

ORDER BY customer_id;    

-- ===================================================
-- Query 14 : Cumulative Distribution
-- ===================================================

WITH customer_revenue AS (

    SELECT

        o.customer_id,

        ROUND(SUM(oi.total_price), 2) AS revenue

    FROM orders o

    JOIN order_items oi
    ON o.order_id = oi.order_id

    WHERE o.customer_id <> -1

    GROUP BY
        o.customer_id

),

running_revenue AS (

    SELECT

        customer_id,

        revenue,

        SUM(revenue) OVER (
            ORDER BY revenue DESC
        ) AS cumulative_revenue,

        SUM(revenue) OVER () AS total_revenue

    FROM customer_revenue

)

SELECT

    customer_id,

    revenue,

    ROUND(cumulative_revenue, 2) AS cumulative_revenue,

    ROUND(
        (cumulative_revenue * 100.0) / total_revenue,
        2
    ) AS cumulative_percent

FROM running_revenue

ORDER BY revenue DESC;

-- ===================================================
-- Query 15 : Cohort Analysis
-- ===================================================

WITH customer_cohort AS (

    SELECT

        customer_id,

        registration_date,

        strftime('%Y-%m', registration_date) AS cohort_month

    FROM customers

),

customer_orders AS (

    SELECT

        cc.customer_id,

        cc.cohort_month,

        o.order_date,

        (
            (CAST(strftime('%Y', o.order_date) AS INTEGER)
            - CAST(strftime('%Y', cc.registration_date) AS INTEGER)) * 12

            +

            (CAST(strftime('%m', o.order_date) AS INTEGER)
            - CAST(strftime('%m', cc.registration_date) AS INTEGER))

        ) AS month_number

    FROM customer_cohort cc

    JOIN orders o

    ON cc.customer_id = o.customer_id

    WHERE o.customer_id <> -1

),

cohort_counts AS (

    SELECT

        cohort_month,

        month_number,

        COUNT(DISTINCT customer_id) AS customers

    FROM customer_orders

    WHERE month_number BETWEEN 0 AND 3

    GROUP BY

        cohort_month,
        month_number

),

cohort_size AS (

    SELECT

        cohort_month,

        COUNT(DISTINCT customer_id) AS cohort_size

    FROM customer_cohort

    GROUP BY cohort_month

)

SELECT

    c.cohort_month,

    c.month_number,

    c.customers,

    ROUND(

        c.customers * 100.0
        / s.cohort_size,

        2

    ) AS retention_rate

FROM cohort_counts c

JOIN cohort_size s

ON c.cohort_month = s.cohort_month

ORDER BY

    c.cohort_month,
    c.month_number;


-- ===================================================
-- Query 16 : Products Frequently Bought Together
-- ===================================================

SELECT

    p1.product_name AS product_a,

    p2.product_name AS product_b,

    COUNT(*) AS times_bought_together

FROM order_items oi1

JOIN order_items oi2
ON oi1.order_id = oi2.order_id

JOIN products p1
ON oi1.product_id = p1.product_id

JOIN products p2
ON oi2.product_id = p2.product_id

WHERE

    oi1.product_id < oi2.product_id
    AND p1.product_name <> p2.product_name

GROUP BY

    p1.product_name,
    p2.product_name

ORDER BY

    times_bought_together DESC,
    product_a,
    product_b;
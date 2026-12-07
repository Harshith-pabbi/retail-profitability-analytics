-- QUERY 1: Overall KPIs
SELECT
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    SUM(quantity) AS units_sold,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2) AS margin_pct
FROM retail_sales;

-- QUERY 2: Category profitability
SELECT
    category,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2) AS margin_pct
FROM retail_sales
GROUP BY category
ORDER BY revenue DESC;

-- QUERY 3: Rank subcategories by profit
SELECT
    sub_category,
    ROUND(SUM(profit), 2) AS profit,
    RANK() OVER (ORDER BY SUM(profit) DESC) AS profit_rank
FROM retail_sales
GROUP BY sub_category
ORDER BY profit_rank;

-- QUERY 4: Loss-making states
SELECT
    state,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM retail_sales
GROUP BY state
HAVING SUM(profit) < 0
ORDER BY profit;

-- QUERY 5: Regional performance
SELECT
    region,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2) AS margin_pct
FROM retail_sales
GROUP BY region
ORDER BY profit DESC;

-- QUERY 6: Discount performance
SELECT
    discount,
    COUNT(*) AS line_items,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(AVG(profit), 2) AS avg_line_profit
FROM retail_sales
GROUP BY discount
ORDER BY discount;

-- QUERY 7: Category profit contribution using CTE and window function
WITH category_profit AS (
    SELECT category, SUM(profit) AS profit
    FROM retail_sales
    GROUP BY category
)
SELECT
    category,
    ROUND(profit, 2) AS profit,
    ROUND(profit / SUM(profit) OVER () * 100, 2) AS contribution_pct
FROM category_profit
ORDER BY profit DESC;

-- QUERY 8: Segment performance
SELECT
    segment,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(AVG(discount), 3) AS avg_discount
FROM retail_sales
GROUP BY segment
ORDER BY profit DESC;

-- QUERY 9: Loss-making subcategories
SELECT
    sub_category,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM retail_sales
GROUP BY sub_category
HAVING SUM(profit) < 0
ORDER BY profit;

-- QUERY 10: Discount bands
WITH discount_analysis AS (
    SELECT
        CASE
            WHEN discount = 0 THEN 'No Discount'
            WHEN discount <= 0.2 THEN 'Low Discount'
            WHEN discount <= 0.4 THEN 'Moderate Discount'
            ELSE 'High Discount'
        END AS discount_band,
        sales,
        profit
    FROM retail_sales
)
SELECT
    discount_band,
    COUNT(*) AS line_items,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(AVG(profit), 2) AS avg_profit
FROM discount_analysis
GROUP BY discount_band
ORDER BY profit DESC;

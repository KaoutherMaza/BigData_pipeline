-- Query 1: Global Statistics
SELECT 
    COUNT(*) as total_transactions,
    SUM(revenue) as total_revenue,
    AVG(revenue) as avg_transaction_value,
    AVG(customer_rating) as avg_rating,
    AVG(discount_percentage) as avg_discount
FROM processed_sales;

-- Query 2: Top 10 Categories by Revenue
SELECT 
    category,
    COUNT(*) as transaction_count,
    SUM(revenue) as total_revenue,
    AVG(revenue) as avg_revenue
FROM processed_sales
GROUP BY category
ORDER BY total_revenue DESC
LIMIT 10;

-- Query 3: Monthly Revenue Trends
SELECT 
    year,
    month,
    SUM(revenue) as monthly_revenue,
    COUNT(*) as transaction_count,
    AVG(revenue) as avg_transaction_value
FROM processed_sales
GROUP BY year, month
ORDER BY year, month;

-- Query 4: Regional Performance Analysis
SELECT 
    region,
    category,
    COUNT(*) as transactions,
    SUM(revenue) as total_revenue,
    AVG(customer_rating) as avg_rating
FROM processed_sales
GROUP BY region, category
ORDER BY total_revenue DESC;

-- Query 5: Payment Method Distribution
SELECT 
    payment_method,
    COUNT(*) as usage_count,
    SUM(revenue) as total_revenue,
    AVG(revenue) as avg_transaction_value,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) as percentage
FROM processed_sales
GROUP BY payment_method
ORDER BY usage_count DESC;
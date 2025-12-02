-- 1. Top 10 countries by revenue
SELECT
    Country,
    SUM(TotalPrice) AS revenue
FROM retail_clean
GROUP BY Country
ORDER BY revenue DESC
LIMIT 10;

-- 2. Monthly revenue trend
SELECT
    DATE_TRUNC('month', InvoiceDate) AS month,
    SUM(TotalPrice) AS revenue
FROM retail_clean
GROUP BY DATE_TRUNC('month', InvoiceDate)
ORDER BY month;

-- 3. Average ticket size per country
SELECT
    Country,
    SUM(TotalPrice) / COUNT(DISTINCT Invoice) AS avg_ticket
FROM retail_clean
GROUP BY Country
ORDER BY avg_ticket DESC;

-- 4. Customer lifetime value (simplified: total revenue per customer)
SELECT
    CustomerID,
    SUM(TotalPrice) AS customer_ltv
FROM retail_clean
GROUP BY CustomerID
ORDER BY customer_ltv DESC
LIMIT 20;

-- 5. RFM segment volume
SELECT
    Segment,
    COUNT(*) AS customer_count
FROM customers_rfm
GROUP BY Segment
ORDER BY customer_count DESC;

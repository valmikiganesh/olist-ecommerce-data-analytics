USE Olist_Analytics;
GO

CREATE VIEW vw_Sales_Summary AS
SELECT
    COUNT(DISTINCT order_id) AS Total_Orders,
    SUM(price) AS Total_Product_Revenue,
    SUM(freight_value) AS Total_Freight,
    COUNT(*) AS Total_Items,
    AVG(price) AS Average_Item_Price
FROM olist_order_items_dataset;

USE Olist_Analytics;
GO

CREATE VIEW vw_Monthly_Revenue AS
SELECT
    FORMAT(o.order_purchase_timestamp, 'yyyy-MM') AS Purchase_Month,
    SUM(i.price) AS Monthly_Revenue,
    COUNT(DISTINCT o.order_id) AS Total_Orders
FROM olist_orders_dataset AS o
INNER JOIN olist_order_items_dataset AS i
    ON o.order_id = i.order_id
GROUP BY FORMAT(o.order_purchase_timestamp, 'yyyy-MM');


USE Olist_Analytics;
GO
CREATE VIEW vw_Delivery_Performance AS
SELECT
    CASE
        WHEN order_delivered_customer_date <= order_estimated_delivery_date
            THEN 'On Time or Early'
        ELSE 'Late'
    END AS Delivery_Performance,
    COUNT(*) AS Total_Orders
FROM olist_orders_dataset
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL
GROUP BY
    CASE
        WHEN order_delivered_customer_date <= order_estimated_delivery_date
            THEN 'On Time or Early'
        ELSE 'Late'
    END;


    USE Olist_Analytics;
GO
CREATE VIEW vw_Payment_Summary AS
SELECT
    payment_type,
    COUNT(*) AS Total_Transactions,
    SUM(payment_value) AS Total_Payment_Value,
    AVG(payment_value) AS Average_Payment
FROM olist_order_payments_dataset
GROUP BY payment_type;


SELECT * FROM vw_Sales_Summary;

SELECT * FROM vw_Monthly_Revenue
ORDER BY Purchase_Month;

SELECT * FROM vw_Delivery_Performance;

SELECT * FROM vw_Payment_Summary


USE Olist_Analytics;
GO

SELECT
    COUNT(DISTINCT order_id) AS Total_Orders,
    SUM(price) AS Total_Product_Revenue,
    SUM(freight_value) AS Total_Freight,
    COUNT(*) AS Total_Items,
    AVG(price) AS Average_Item_Price
FROM olist_order_items_dataset;

USE Olist_Analytics;
GO

SELECT
    order_status,
    COUNT(*) AS Total_Orders
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY Total_Orders DESC;


USE Olist_Analytics;
GO

SELECT
    COUNT(*) AS Total_Orders,
    SUM(CASE
        WHEN order_status = 'delivered' THEN 1
        ELSE 0
    END) AS Delivered_Orders,
    CAST(
        SUM(CASE
            WHEN order_status = 'delivered' THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*) AS DECIMAL(5,2)
    ) AS Delivery_Rate_Percentage
FROM olist_orders_dataset;



USE Olist_Analytics;
GO

SELECT
    FORMAT(o.order_purchase_timestamp, 'yyyy-MM') AS Purchase_Month,
    SUM(i.price) AS Monthly_Revenue
FROM olist_orders_dataset AS o
INNER JOIN olist_order_items_dataset AS i
    ON o.order_id = i.order_id
GROUP BY FORMAT(o.order_purchase_timestamp, 'yyyy-MM')
ORDER BY Purchase_Month;


USE Olist_Analytics;
GO

SELECT TOP 1
    FORMAT(o.order_purchase_timestamp, 'yyyy-MM') AS Purchase_Month,
    SUM(i.price) AS Monthly_Revenue
FROM olist_orders_dataset AS o
INNER JOIN olist_order_items_dataset AS i
    ON o.order_id = i.order_id
GROUP BY FORMAT(o.order_purchase_timestamp, 'yyyy-MM')
ORDER BY Monthly_Revenue DESC;


USE Olist_Analytics;
GO

SELECT
    payment_type,
    COUNT(*) AS Payment_Transactions,
    SUM(payment_value) AS Total_Payment,
    AVG(payment_value) AS Average_Payment
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY Total_Payment DESC;


USE Olist_Analytics;
GO

SELECT
    review_score,
    COUNT(*) AS Total_Reviews,
    CAST(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER () AS DECIMAL(5,2)
    ) AS Review_Percentage
FROM olist_order_reviews_dataset
GROUP BY review_score
ORDER BY review_score;


SELECT TOP 10
    i.product_id,
    i.price,
    p.product_category_name
FROM olist_order_items_dataset AS i
INNER JOIN olist_products_dataset AS p
    ON i.product_id = p.product_id;


    SELECT TOP 10
    p.product_category_name,
    t.product_category_name_english
FROM olist_products_dataset AS p
LEFT JOIN product_category_name_translation AS t
    ON p.product_category_name = t.product_category_name;


USE Olist_Analytics;
GO

SELECT 'Orders' AS Table_Name, COUNT(*) AS Total_Rows FROM olist_orders_dataset
UNION ALL
SELECT 'Customers', COUNT(*) FROM olist_customers_dataset
UNION ALL
SELECT 'Order Items', COUNT(*) FROM olist_order_items_dataset
UNION ALL
SELECT 'Payments', COUNT(*) FROM olist_order_payments_dataset
UNION ALL
SELECT 'Reviews', COUNT(*) FROM olist_order_reviews_dataset
UNION ALL
SELECT 'Products', COUNT(*) FROM olist_products_dataset
UNION ALL
SELECT 'Sellers', COUNT(*) FROM olist_sellers_dataset
UNION ALL
SELECT 'Geolocation', COUNT(*) FROM olist_geolocation_dataset
UNION ALL
SELECT 'Category Translation', COUNT(*) FROM product_category_name_translation;

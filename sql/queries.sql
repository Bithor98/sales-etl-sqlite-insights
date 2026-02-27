-- 1) KPIs globales
SELECT
  ROUND(SUM(net_revenue), 2) AS total_net_revenue,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND(100.0 * SUM(profit) / NULLIF(SUM(net_revenue), 0), 2) AS profit_margin_pct,
  COUNT(*) AS total_orders,
  ROUND(AVG(net_revenue), 2) AS avg_order_value
FROM fact_sales;

-- 2) Top 10 productos por revenue
SELECT
  p.product_name,
  p.category,
  ROUND(SUM(s.net_revenue), 2) AS net_revenue
FROM fact_sales s
JOIN dim_product p ON p.product_id = s.product_id
GROUP BY p.product_name, p.category
ORDER BY net_revenue DESC
LIMIT 10;

-- 3) Revenue por canal
SELECT
  channel,
  ROUND(SUM(net_revenue), 2) AS net_revenue,
  ROUND(100.0 * SUM(net_revenue) / NULLIF((SELECT SUM(net_revenue) FROM fact_sales), 0), 2) AS share_pct
FROM fact_sales
GROUP BY channel
ORDER BY net_revenue DESC;

-- 4) Evolución diaria (últimos 14 días)
SELECT
  date,
  ROUND(SUM(net_revenue), 2) AS net_revenue,
  ROUND(SUM(profit), 2) AS profit
FROM fact_sales
GROUP BY date
ORDER BY date DESC
LIMIT 14;

-- 5) Top regiones por profit
SELECT
  c.region,
  ROUND(SUM(s.profit), 2) AS profit
FROM fact_sales s
JOIN dim_customer c ON c.customer_id = s.customer_id
GROUP BY c.region
ORDER BY profit DESC
LIMIT 10;
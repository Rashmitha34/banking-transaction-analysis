SELECT substr(date, 1, 7) AS month,
       SUM(MAX(cents, 0)) AS income,
       SUM(MAX(-cents, 0)) AS spending,
       SUM(cents) AS net
FROM transactions
GROUP BY month
ORDER BY month;

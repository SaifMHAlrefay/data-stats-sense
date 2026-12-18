# Common patterns

## Group and summarise
```sql
SELECT region, COUNT(*) AS n, AVG(amount) AS mean_amount
FROM orders WHERE order_date >= '2026-01-01'
GROUP BY region ORDER BY n DESC;
```
```python
df[df.order_date >= "2026-01-01"].groupby("region")["amount"].agg(["count", "mean", "median"])
```

## Conversion rate by variant
```sql
SELECT variant, SUM(converted)*1.0/COUNT(*) AS rate, COUNT(*) AS n FROM visits GROUP BY variant;
```
```python
df.groupby("variant")["converted"].agg(rate="mean", n="size")
```

## Month-over-month change
```python
m = df.set_index("date").resample("MS")["amount"].sum()
m.pct_change() * 100
```

## Find duplicates and missing values
```python
df[df.duplicated(subset=["order_id"], keep=False)]
df.isna().mean().sort_values(ascending=False)
```

## Join safely
```python
merged = a.merge(b, on="id", how="left", validate="one_to_one", indicator=True)
merged["_merge"].value_counts()   # check unmatched rows
```

## Window function (running total)
```sql
SELECT date, amount, SUM(amount) OVER (ORDER BY date) AS running_total FROM sales;
```

# IQR vs Standard Deviation — Outlier Detection

**Post 3** of the *Introduction to Statistics with Python* series.  
Based on DataCamp's [Introduction to Statistics in Python](https://www.datacamp.com/courses/introduction-to-statistics-in-python).

---

## What this shows

Most people default to standard deviation without thinking twice.  
But when your data has outliers — and it probably does — **std is lying to you**.

The IQR (Interquartile Range) only looks at the middle 50% of your data.  
That makes it **robust to extremes by design**.

This visualization puts both approaches side by side on the same dataset,  
so you can see exactly what happens when outliers are present.

---

## The math

```
Q1  = 25th percentile
Q3  = 75th percentile
IQR = Q3 - Q1

Lower fence = Q1 - 1.5 * IQR
Upper fence = Q3 + 1.5 * IQR

→ Any value outside the fences is flagged as an outlier
```

Standard deviation fences (`mean ± 2sd`) shift outward when outliers inflate `sd`,  
causing the method to miss the very points it's supposed to catch.

---

## Visual

![IQR vs Standard Deviation](iqr_outlier_detection.png)

---

## Run it yourself

```bash
git clone https://github.com/mateomur/iqr-outlier-detection
cd iqr-outlier-detection

pip install matplotlib numpy

# Add Montserrat fonts to a /fonts folder (see info.txt)
python iqr_outlier_detection.py
```

Output: `iqr_outlier_detection.png`

---

## Series

| # | Topic | Repo |
|---|-------|------|
| 1 | LLN vs CLT | [lln-vs-clt-simulation](https://github.com/mateomur/lln-vs-clt-simulation) |
| 2 | Sampling with/without replacement | [sampling-replacement](https://github.com/mateomur/sampling-replacement) |
| 3 | IQR & Outlier Detection | **this repo** |

---

## Author

**Mateo Murcia** — Data Scientist & Statistician based in Medellín, Colombia.  
[LinkedIn](https://www.linkedin.com/in/mateomurcia) · [GitHub](https://github.com/mateomur)

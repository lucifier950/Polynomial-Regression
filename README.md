# Polynomial Regression (Position Salaries)

This project demonstrates **Polynomial Regression** using the **Position_Salaries.csv** dataset.  
The goal is to predict **Salary** based on **Level**, and compare Linear Regression vs Polynomial Regression.

---

## 📌 Problem Statement
In many real-world cases, the relationship between input and output is **not linear**.

Example: salary can increase slowly at early levels and much faster at higher levels.  
Polynomial Regression helps model this non-linear relationship.

---

## 📂 Dataset
File: `Position_Salaries.csv`

Columns:
- `Position` (job role)
- `Level` (numeric input feature)
- `Salary` (target)

We use:
- **X = Level**
- **y = Salary**

---

## 🛠️ Project Files
- `Polynomialregression.ipynb` → notebook walkthrough
- `polynomial_regression.py` → runnable Python script with CLI options
- `Position_Salaries.csv` → dataset

---

## 🚀 Run the Script

### 1) Install dependencies
```bash
pip install numpy pandas matplotlib scikit-learn
```

### 2) Run with defaults
```bash
python polynomial_regression.py
```

### 3) Try different model settings
```bash
python polynomial_regression.py --degree 5 --level 7.2
```

### 4) Show visualization
```bash
python polynomial_regression.py --degree 4 --plot
```

---

## 🔧 How to modify this project further
If you're asking "how can we modify this more?", here are practical upgrades:

1. **Tune polynomial degree**
   - Use `--degree` and compare metrics (R², RMSE).
   - Start from degree 2–6 and avoid overfitting.

2. **Add train/test split validation**
   - Use `train_test_split` to evaluate true generalization instead of only training fit.

3. **Compare more models**
   - Add `Ridge`/`Lasso` on polynomial features for regularization.

4. **Save plots automatically**
   - Replace `plt.show()` with `plt.savefig("output/model_curve.png")` for reports.

5. **Turn this into an API**
   - Wrap prediction into a small Flask/FastAPI endpoint that accepts `level` and returns salary.

6. **Try a different dataset**
   - Keep the same pipeline and only swap the CSV file + selected columns.

---

## ✅ Example output
When you run the script, it prints:
- linear model metrics
- polynomial model metrics
- predicted salary for the requested level

This makes it easy to iterate and modify quickly while seeing immediate impact.

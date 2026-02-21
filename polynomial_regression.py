"""Train and use polynomial regression on Position_Salaries.csv.

Example:
    python polynomial_regression.py --degree 4 --level 6.5 --plot
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import PolynomialFeatures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Polynomial regression demo")
    parser.add_argument(
        "--data",
        default="Position_Salaries.csv",
        help="Path to the CSV dataset (default: Position_Salaries.csv)",
    )
    parser.add_argument(
        "--degree",
        type=int,
        default=4,
        help="Polynomial degree to use (default: 4)",
    )
    parser.add_argument(
        "--level",
        type=float,
        default=6.5,
        help="Position level to predict salary for (default: 6.5)",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="Show linear vs polynomial regression plot",
    )
    return parser.parse_args()


def load_dataset(csv_path: str) -> tuple[np.ndarray, np.ndarray, pd.DataFrame]:
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    dataset = pd.read_csv(path)
    x = dataset.iloc[:, 1:2].values
    y = dataset.iloc[:, 2].values
    return x, y, dataset


def train_models(x: np.ndarray, y: np.ndarray, degree: int):
    if degree < 1:
        raise ValueError("degree must be >= 1")

    linear_model = LinearRegression()
    linear_model.fit(x, y)

    poly_features = PolynomialFeatures(degree=degree)
    x_poly = poly_features.fit_transform(x)

    poly_model = LinearRegression()
    poly_model.fit(x_poly, y)

    return linear_model, poly_features, poly_model


def print_metrics(
    x: np.ndarray,
    y: np.ndarray,
    linear_model: LinearRegression,
    poly_features: PolynomialFeatures,
    poly_model: LinearRegression,
) -> None:
    linear_pred = linear_model.predict(x)
    poly_pred = poly_model.predict(poly_features.transform(x))

    print("Linear Regression")
    print(f"  R^2:  {r2_score(y, linear_pred):.4f}")
    print(f"  RMSE: {mean_squared_error(y, linear_pred, squared=False):.2f}")

    print("Polynomial Regression")
    print(f"  R^2:  {r2_score(y, poly_pred):.4f}")
    print(f"  RMSE: {mean_squared_error(y, poly_pred, squared=False):.2f}")


def plot_models(
    x: np.ndarray,
    y: np.ndarray,
    linear_model: LinearRegression,
    poly_features: PolynomialFeatures,
    poly_model: LinearRegression,
) -> None:
    import matplotlib.pyplot as plt

    x_grid = np.arange(x.min(), x.max(), 0.1).reshape(-1, 1)

    plt.scatter(x, y, color="red", label="Actual")
    plt.plot(x, linear_model.predict(x), color="blue", label="Linear")
    plt.plot(
        x_grid,
        poly_model.predict(poly_features.transform(x_grid)),
        color="green",
        label="Polynomial",
    )
    plt.title("Position Level vs Salary")
    plt.xlabel("Position Level")
    plt.ylabel("Salary")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main() -> None:
    args = parse_args()
    x, y, _ = load_dataset(args.data)

    linear_model, poly_features, poly_model = train_models(x, y, args.degree)
    print_metrics(x, y, linear_model, poly_features, poly_model)

    prediction = poly_model.predict(poly_features.transform([[args.level]]))[0]
    print(f"\nPredicted salary at level {args.level:.2f}: {prediction:.2f}")

    if args.plot:
        plot_models(x, y, linear_model, poly_features, poly_model)


if __name__ == "__main__":
    main()

"""Choose a next-point forecast by holdout error."""
from __future__ import annotations

def linear_next(series: list[float]) -> float:
    count = len(series)
    if count < 2:
        raise ValueError("trend needs two points")
    xs = list(range(count))
    mean_x = sum(xs) / count
    mean_y = sum(series) / count
    denominator = sum((x - mean_x) ** 2 for x in xs)
    slope = 0.0 if denominator == 0 else sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, series)) / denominator
    intercept = mean_y - slope * mean_x
    return intercept + slope * count

def holdout(series: list[float]) -> dict:
    if len(series) < 4:
        raise ValueError("need at least four points")
    train = series[:-1]
    actual = series[-1]
    predictions = {
        "naive": train[-1],
        "moving_average": sum(train[-3:]) / 3,
        "trend": linear_next(train),
    }
    errors = {name: abs(value - actual) for name, value in predictions.items()}
    choice = min(errors, key=lambda name: (errors[name], name))
    return {"choice": choice, "forecast": predictions[choice], "errors": errors}

def main() -> None:
    print(holdout([1, 2, 3, 4, 5])["choice"])

if __name__ == "__main__":
    main()

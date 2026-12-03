# Demand Forecasting

A small forecaster for a history of bookings, orders, or enquiries. It holds out the last point, scores three methods, and returns the one that missed by the least.

Forecast the next point with a naive value, a moving average, and a linear trend, then keep the lowest holdout error.

## Features

- The series needs at least four numbers.
- Naive uses the last training point.
- Moving average uses the last three training points.
- Linear trend is least squares, and the chosen method is the lowest absolute error.

## Quick start

```bash
python demand_forecasting.py
python test_demand_forecasting.py
```

## Example

```python
from demand_forecasting import holdout
print(holdout([1, 2, 3, 4, 5])['choice'])
```

## How it fits together

The holdout error is the absolute difference on the final observed point. The forecast is that method applied to the training prefix. A flat series makes the trend slope zero.

## Limits

This is a short-history baseline, not a seasonal model. Do not treat the choice as a guarantee of next month's bookings.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT

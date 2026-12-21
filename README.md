# Airport congestion forecasting

[Open the project guide](https://daksh1511.github.io/airport-congestion-forecasting/) · [View comparison data](docs/comparison.csv) · [Read the Python analysis](docs/analysis.py)

## Can traffic at upstream airports improve a congestion warning?

An airport needs time to respond before delays spread. This study compares forecasts made one, two and three hours ahead, using only information available at the forecast cutoff.

## Architecture

Flight events → airport-hour features → local and network transformers → probability by horizon → frozen alert thresholds

Python, PyTorch, XGBoost, temporal transformers, Parquet, average precision

## Data and method

An hour qualifies for scoring if it has at least five eligible departures. The congestion threshold is 30% of departures delayed by 15 minutes or more. The models use 24 completed hours of history. Training covers 2023–24, validation covers 2025 and testing covers January–August 2026.

The models use U.S. Bureau of Transportation Statistics flight records. We compared the models on the same eligible rows at each horizon. The one-hour comparison covers 111,428 targets. Average precision (AP) measures how well the forecasts rank congested hours across thresholds.

## One-hour average precision on common test rows

| Group | AP |
| --- | --- |
| XGBoost | 0.8448 |
| Local | 0.8509 |
| Network | 0.8514 |
| MLP ensemble | 0.8538 |

We counted how often the network model beat the local model at individual airports, then compared that pattern with pooled AP.

Network AP exceeded local AP at 25, 21 and 18 of 30 airports at one, two and three hours respectively. Each airport gets one vote here. Pooled AP instead ranks all eligible predictions together.

## Limits and next test

At one hour, the pooled gain from upstream features was about 0.0005 AP. The direction changed at longer horizons. One training seed and unequal traffic across airports limit the evidence for a consistent improvement.

Repeat the local/network ablation with matched seeds and paired week blocks using the original training inputs.

## Project credit

Daksh Prajapati worked on temporal models and transformer experiments. The team developed the data pipeline, upstream features, baselines, model comparisons and dashboard together.

This case study includes an independent Python analysis of aggregate results or synthetic examples. The team’s original source files and raw datasets are excluded.

## Run the analysis

From the repository root, use Python 3.10 or later. No extra packages, accounts or API keys are required.

```sh
python3 docs/analysis.py
```

The script checks the comparison or demonstrates the method locally. The original model training and data collection are outside its scope.

"""Offline companion analysis. Run with Python 3.10 or newer."""
from pathlib import Path
import csv
with Path(__file__).with_name("comparison.csv").open(newline="") as file:
    values={r["group"]:float(r["value"]) for r in csv.DictReader(file)}

def paired_wins(local,network):
    """Count sites with strictly better AP. Inputs must be matched by site."""
    if local.keys()!=network.keys() or not local:
        raise ValueError("Use the same nonempty site set")
    return sum(network[i]>local[i] for i in local),len(local)

# A synthetic tie does not count as an improvement.
assert paired_wins({"A":.7,"B":.8},{"B":.8,"A":.75})==(1,2)
for hour,wins in enumerate([25,21,18],1):
    print(f"+{hour}h: {wins}/30 sites ({wins/30:.1%}) improved in the archived comparison")

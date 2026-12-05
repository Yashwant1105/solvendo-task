"""Load the trained scorer: model weights plus the match threshold."""
import json

from .features import FEATURES
from .model import LogisticModel


def save_scorer(path, model, threshold):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"threshold": threshold, "model": json.loads(model.to_json())},
                  f, indent=1)
        f.write("\n")


def load_scorer(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    model = LogisticModel.from_json(json.dumps(data["model"]))
    if tuple(model.names) != FEATURES:
        raise ValueError(f"{path} was trained on different features; retrain it")
    return model, data["threshold"]

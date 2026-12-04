import numpy as np


def log_returns(prices):
    return np.diff(np.log(np.asarray(prices)))
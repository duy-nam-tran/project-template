import numpy as np
import math
from project_template.returns import log_returns

def test_returns_hardcoded():     
    x = [100, 101, 99, 102]
    result = log_returns(x)
    expected = np.array([math.log(x[1]/x[0]), math.log(x[2]/x[1]),  math.log(x[3]/x[2])])
    np.testing.assert_allclose(result, expected, atol=1e-12)

def test_returns_five():
    rng = np.random.default_rng(42)        
    x = rng.integers(1, 200, size=5)
    result = log_returns(x)
    expected = np.array([math.log(x[1]/x[0]), math.log(x[2]/x[1]),  math.log(x[3]/x[2]),  math.log(x[4]/x[3])])
    np.testing.assert_allclose(result, expected, atol=1e-12)

def test_returns_telescope():
    rng = np.random.default_rng(67)        
    x = rng.integers(1, 200, size=300)
    result = log_returns(x).sum()
    expected = math.log(x[-1]) - math.log(x[0])
    np.testing.assert_allclose(result, expected, atol=1e-12)
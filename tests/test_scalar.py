import pytest
import math

from fieldcheck.core import ndvi_value


@pytest.mark.parametrize("red, nir, quality, expected", [
    (0.2, 0.6, 0,  0.5),  
    (0.6, 0.2, 0, -0.5),   
    (0.3, 0.3, 0,  0.0),  
    (0.0, 0.8, 0,  1.0),   
    (0.0, 0.0, 0,  None),  
    (0.4, float("nan"), 0, None), 
    (0.2, 0.8, 1,  None),  
    (1.2, 0.4, 0,  None),  
])
def test_ndvi_value(red, nir, quality, expected):
    value = ndvi_value(red, nir, quality)       
    if expected is None:                        
        assert math.isnan(value)
    else:                                         
        assert value == pytest.approx(expected)
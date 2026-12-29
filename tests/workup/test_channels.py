import numpy as np
import pytest
import WrightTools as wt

import attune


@pytest.mark.parametrize(
    "workup, kwargs",
    [
        (attune.intensity, dict(channel="signal", tune="x")),
        (attune.setpoint, dict(channel=0, tune="x")),
        (attune.tune_test, dict(channel="signal")),
        (attune.holistic, dict(channels=0, tunes=["x", "y"])),
        (attune.holistic, dict(channels=("other", "signal"), tunes=["x", "y"])),
        (attune.holistic, dict(channels=("signal", "other"), tunes=["x", "y"])),
    ],
)
@pytest.mark.parametrize("values", [[0, 0, 0], [np.nan] * 3, [4, 4, 4]])
def test_constant_channel(workup, kwargs, values):
    with wt.Data() as data:
        data.create_channel("signal", values=np.array(values, dtype=float))
        data.create_channel("other", values=np.array([0, np.nan, 1]))
        with pytest.raises(ValueError, match="signal.*constant"):
            workup(data=data, arrangement="sig", instrument=None, autosave=False, **kwargs)

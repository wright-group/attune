import pathlib

import numpy as np
import WrightTools as wt


def validate_channel(data, channel):
    """Reject channels with no variation before workup changes their values."""
    if isinstance(channel, (int, str)):
        channel = data.channels[wt.kit.get_index(data.channel_names, channel)]
    values = channel[:]
    if not values.size or np.isnan(values).all() or np.all(values == values.flat[0]):
        raise ValueError(f"Channel {channel.natural_name!r} is constant, empty or all NaN.")


def save(instrument, fig, image_name, save_directory=None):
    if save_directory is None:
        save_directory = "."
    save_directory = pathlib.Path(save_directory)
    with open(save_directory / "instrument.json", "w") as f:
        instrument.save(f)
    # Should we timestamp the image?
    p = (save_directory / image_name).with_suffix(".png")
    wt.artists.savefig(p, fig=fig)

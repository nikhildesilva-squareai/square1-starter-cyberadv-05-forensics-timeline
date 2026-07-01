"""Timeline correlator — merge all sources and tag correlated events."""

import pandas as pd


def build_timeline(
    normalized: dict[str, pd.DataFrame],
) -> pd.DataFrame:
    """Merge all normalised evidence sources into a single timeline.

    Steps:

    1. Add a ``source`` column to each DataFrame identifying its origin
       (e.g. ``"filesystem_events"``).
    2. Concatenate all DataFrames into a single timeline.
    3. Sort by the unified timestamp column.
    4. Tag events that are temporally and contextually correlated — for
       example, a process start on the same host within a short window of a
       network connection from that host.

    Parameters
    ----------
    normalized : dict[str, pd.DataFrame]
        Output of :func:`normalize_timestamps`.

    Returns
    -------
    pd.DataFrame
        A single, chronologically sorted DataFrame with all events and a
        ``source`` column.

    Raises
    ------
    NotImplementedError
        This is a stub — implement the merge and correlation logic.
    """
    raise NotImplementedError(
        "build_timeline is not yet implemented. "
        "Merge sources, sort by timestamp, and tag correlated event clusters."
    )

"""Timestamp normaliser — parse and unify all timestamps to UTC."""

import pandas as pd


def normalize_timestamps(
    artifacts: dict[str, pd.DataFrame],
) -> dict[str, pd.DataFrame]:
    """Parse every timestamp column and convert to UTC datetime.

    Each source may use slightly different timestamp formats.  This function
    should:

    1. Identify the timestamp column in each DataFrame.
    2. Parse it into ``pd.Timestamp`` (timezone-aware, UTC).
    3. Return the same dict structure with the timestamp column replaced by
       proper datetime objects.

    Parameters
    ----------
    artifacts : dict[str, pd.DataFrame]
        Output of :func:`load_artifacts`.

    Returns
    -------
    dict[str, pd.DataFrame]
        Same structure, with timestamp columns converted to UTC datetimes.

    Raises
    ------
    NotImplementedError
        This is a stub — implement the normalisation logic.
    """
    raise NotImplementedError(
        "normalize_timestamps is not yet implemented. "
        "Parse timestamp strings into pd.Timestamp (UTC) for every source."
    )

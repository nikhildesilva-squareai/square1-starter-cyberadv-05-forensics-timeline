"""Evidence loader — ingest all CSV evidence files from the evidence directory."""

import pandas as pd


def load_artifacts(evidence_dir: str) -> dict[str, pd.DataFrame]:
    """Load all four CSV evidence files from *evidence_dir*.

    Expected files:
        - filesystem_events.csv
        - network_connections.csv
        - process_events.csv
        - auth_events.csv

    Parameters
    ----------
    evidence_dir : str
        Path to the directory containing the evidence CSV files.

    Returns
    -------
    dict[str, pd.DataFrame]
        Mapping from source name (e.g. ``"filesystem_events"``) to its
        DataFrame.  Keys must match the file stems above (without ``.csv``).

    Raises
    ------
    NotImplementedError
        This is a stub — implement the loading logic.
    """
    raise NotImplementedError(
        "load_artifacts is not yet implemented. "
        "Read each CSV into a DataFrame and return a dict keyed by source name."
    )

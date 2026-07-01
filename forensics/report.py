"""Report generator — produce a forensic report with attack phases identified."""

import pandas as pd


def generate_report(timeline: pd.DataFrame, output_path: str) -> str:
    """Analyse the correlated timeline and produce a forensic incident report.

    The report should:

    1. Identify distinct attack phases (initial access, discovery/lateral
       movement, persistence, exfiltration).
    2. Map each phase to relevant MITRE ATT&CK tactics and techniques.
    3. Cite specific event IDs, timestamps, hostnames, and users as evidence.
    4. Write a structured text or Markdown report to *output_path*.
    5. Return the report contents as a string.

    Parameters
    ----------
    timeline : pd.DataFrame
        Output of :func:`build_timeline`.
    output_path : str
        File path to write the report to.

    Returns
    -------
    str
        The full report text.

    Raises
    ------
    NotImplementedError
        This is a stub — implement the report generation logic.
    """
    raise NotImplementedError(
        "generate_report is not yet implemented. "
        "Walk the timeline, identify attack phases, and write a forensic report."
    )

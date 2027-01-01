"""Offline evaluation only. Never pass an archived track as a nomination source."""
from paper_scout.batch_population import TRACKS
from paper_scout.config import ACTIVE_TRACKS


def selection_inputs(configs):
    """Split the two selector arguments before ranking, alias grouping or sampling."""
    if set(configs) != set(TRACKS) or not set(ACTIVE_TRACKS) <= set(configs):
        raise ValueError("Supply the complete set of assessment sources")
    for name, config in configs.items():
        if config.track_id != name:
            raise ValueError("Track configuration mismatch")
    return {
        "configs": {name: configs[name] for name in ACTIVE_TRACKS},
        "assessment_sources": {name: configs[name].sqlite_path for name in TRACKS},
    }


def check_rows(rows):
    """Reject an invalid export as a whole. Filtering it would not restore the order."""
    if any(row.get("track") not in ACTIVE_TRACKS for row in rows):
        raise ValueError("Invalid nomination scope. Rebuild before sampling")

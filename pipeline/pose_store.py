import numpy as np


class PoseStore:
    """Loads corrected SE(3) poses from NPZ and provides nearest-timestamp lookup."""

    def __init__(self, npz_path, max_gap=0.2):
        data               = np.load(npz_path)
        self.timestamps    = data["timestamps"]
        self.T_matrices    = data["T_matrices"]
        self.pos_corrected = data.get("pos_corrected", None)
        self.gps_enu       = data.get("gps_enu",       None)
        self.gps_t         = data.get("gps_t",         None)
        self.max_gap       = max_gap

    def lookup(self, t):
        """Return T_matrix closest to t, or None if nearest gap > max_gap seconds."""
        idx = np.searchsorted(self.timestamps, t)
        idx = np.clip(idx, 0, len(self.timestamps) - 1)
        if idx > 0 and abs(self.timestamps[idx-1]-t) < abs(self.timestamps[idx]-t):
            idx -= 1
        if abs(self.timestamps[idx] - t) > self.max_gap:
            return None
        return self.T_matrices[idx]

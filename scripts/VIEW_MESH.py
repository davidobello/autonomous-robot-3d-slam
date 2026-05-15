"""VIEW_MESH.py — Dataset 05: Tarmac Drive
Loads the generated tsdf_mesh.obj and overlays the GPS-corrected trajectory.
Run GPS_FUSION.py and TSDF.py first to generate the required files.
"""

import sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
DATA_DIR = Path(__file__).parent.parent

import open3d as o3d
from pipeline import PoseStore

mesh = o3d.io.read_triangle_mesh(str(DATA_DIR / "tsdf_mesh.obj"))
mesh.compute_vertex_normals()

poses = PoseStore(str(DATA_DIR / "poses_corrected.npz"))
traj  = poses.pos_corrected
lines = [[i, i + 1] for i in range(len(traj) - 1)]
ls = o3d.geometry.LineSet(
    points=o3d.utility.Vector3dVector(traj),
    lines =o3d.utility.Vector2iVector(lines))
ls.colors = o3d.utility.Vector3dVector([[0., 0.8, 0.]] * len(lines))

o3d.visualization.draw_geometries(
    [mesh, ls],
    window_name="TSDF Mesh — Tarmac Drive",
    width=1440, height=900)

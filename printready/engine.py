"""Independent STL geometry inspection; no printability guarantee."""
from pathlib import Path
import numpy as np
import trimesh
from .settings import inspection_limits

def inspect(path, build_mm, *, units, orientation=(0,0,0), max_bytes=None, max_faces=None):
    limits = inspection_limits()
    max_bytes = limits["max_bytes"] if max_bytes is None else max_bytes
    max_faces = limits["max_faces"] if max_faces is None else max_faces
    path = Path(path)
    if units not in ("mm", "cm", "in"):
        raise ValueError("Confirm model units: mm, cm or in")
    build = np.asarray(build_mm, dtype=float)
    angles = np.asarray(orientation, dtype=float)
    if build.shape != (3,) or not np.isfinite(build).all() or (build <= 0).any():
        raise ValueError("Invalid printer dimensions")
    if angles.shape != (3,) or not np.isfinite(angles).all():
        raise ValueError("Invalid orientation")
    if path.suffix.lower() != ".stl" or not 0 < path.stat().st_size <= max_bytes:
        raise ValueError("Invalid STL file or upload size")
    try:
        mesh = trimesh.load_mesh(path, file_type="stl", process=False)
    except Exception as exc:
        raise ValueError("Malformed STL") from exc
    if not isinstance(mesh, trimesh.Trimesh) or not 0 < len(mesh.faces) <= max_faces:
        raise ValueError("Empty model or face limit exceeded")
    if not np.isfinite(mesh.vertices).all():
        raise ValueError("Non-finite geometry")
    mesh.merge_vertices()
    mesh.apply_scale({"mm":1,"cm":10,"in":25.4}[units])
    mesh.apply_transform(trimesh.transformations.euler_matrix(*np.radians(angles)))
    edges = np.bincount(mesh.edges_unique_inverse)
    degenerate = int((~mesh.nondegenerate_faces()).sum())
    solid = bool(mesh.is_volume and degenerate == 0 and not (edges > 2).any())
    return {
        "filename":path.name, "source_units":units, "orientation_deg":angles.tolist(),
        "dimensions_mm":mesh.extents.tolist(), "bounds_mm":mesh.bounds.tolist(),
        "vertices":len(mesh.vertices), "triangles":len(mesh.faces),
        "watertight":bool(mesh.is_watertight), "winding_consistent":bool(mesh.is_winding_consistent),
        "components":int(mesh.body_count), "boundary_edges":int((edges==1).sum()),
        "nonmanifold_edges":int((edges>2).sum()), "degenerate_faces":degenerate,
        "volume_mm3":float(mesh.volume) if solid else None,
        "build_mm":build.tolist(), "fits":bool((mesh.extents <= build + 1e-8).all()),
        "limitation":"Geometry and bounding-box screening only; human review and slicing required."
    }, mesh

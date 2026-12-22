from pathlib import Path
import json, html
import numpy as np
import trimesh
from .engine import inspect
from .settings import inspection_limits

def fixtures(folder):
    folder.mkdir(parents=True, exist_ok=True)
    cube=trimesh.creation.box(extents=[20,20,20])
    models={"valid":cube,"open":trimesh.Trimesh(cube.vertices,cube.faces[:-1],process=False),
            "nonmanifold":trimesh.Trimesh(cube.vertices,np.vstack([cube.faces,cube.faces[0]]),process=False),
            "oversized":trimesh.creation.box(extents=[300,20,20])}
    for name,mesh in models.items():
        mesh.export(folder/(name+".stl"))
    return models

def render(mesh, path):
    import pyvista as pv
    faces=np.column_stack([np.full(len(mesh.faces),3),mesh.faces]).ravel()
    surface=pv.PolyData(mesh.vertices,faces)
    plot=pv.Plotter(off_screen=True,window_size=(900,600))
    try:
        plot.set_background("white")
        plot.add_mesh(surface,color="#8099a8",show_edges=True)
        plot.show_bounds(grid="back",location="outer")
        plot.view_isometric()
        plot.show(screenshot=str(path),auto_close=False)
    finally:
        plot.close()

def main():
    limits = inspection_limits()
    print(f"Using inspection limits: {limits['max_bytes']} bytes, {limits['max_faces']} faces")
    folder=Path("output")
    models=fixtures(folder/"models")
    sections=[]
    for name in models:
        result,mesh=inspect(folder/"models"/(name+".stl"),[220,220,250],units="mm")
        (folder/(name+".json")).write_text(json.dumps(result,indent=2))
        render(mesh,folder/(name+".png"))
        rows="".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(str(v))}</td></tr>" for k,v in result.items())
        sections.append(f'<section><h2>{name}</h2><img src="{name}.png" alt="Model preview"><table>{rows}</table></section>')
    (folder/"report.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>PrintReady inspection</title><style>body{font:16px system-ui;max-width:950px;margin:30px auto;color:#18252d}img{max-width:100%}th,td{text-align:left;padding:6px;border-bottom:1px solid #ddd}section{break-before:page}section:first-of-type{break-before:auto}</style><h1>PrintReady | Demonstration inspection</h1>'+''.join(sections)+'<footer>Developed by Mad Mallard Solutions</footer></html>')
if __name__=="__main__":
    main()

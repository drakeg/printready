import hashlib
import pytest
from printready.demo import fixtures
from printready.engine import inspect
from printready.settings import inspection_limits

@pytest.fixture
def models(tmp_path):
    fixtures(tmp_path)
    return tmp_path

def test_valid(models):
    p=models/"valid.stl"
    before=hashlib.sha256(p.read_bytes()).digest()
    r,_=inspect(p,[220,220,250],units="mm")
    assert r["dimensions_mm"]==pytest.approx([20]*3)
    assert r["watertight"] and r["winding_consistent"] and r["fits"]
    assert r["volume_mm3"]==pytest.approx(8000)
    assert r["boundary_edges"]==r["nonmanifold_edges"]==0
    assert hashlib.sha256(p.read_bytes()).digest()==before

def test_open(models):
    r,_=inspect(models/"open.stl",[220]*3,units="mm")
    assert not r["watertight"] and r["boundary_edges"]==3 and r["volume_mm3"] is None

def test_nonmanifold(models):
    r,_=inspect(models/"nonmanifold.stl",[220]*3,units="mm")
    assert r["nonmanifold_edges"]==3 and r["volume_mm3"] is None

def test_oversize_orientation(models):
    p=models/"oversized.stl"
    assert not inspect(p,[220,320,250],units="mm")[0]["fits"]
    assert inspect(p,[220,320,250],units="mm",orientation=(0,0,90))[0]["fits"]

def test_limits(models):
    p=models/"valid.stl"
    for kwargs in ({"units":None},{"units":"mm","max_faces":1},{"units":"mm","max_bytes":1}):
        with pytest.raises(ValueError): inspect(p,[220]*3,**kwargs)

def test_configurable_limits(models, monkeypatch):
    monkeypatch.setenv("PRINTREADY_MAX_BYTES", "1")
    with pytest.raises(ValueError, match="Invalid STL"):
        inspect(models / "valid.stl", [220] * 3, units="mm")
    monkeypatch.setenv("PRINTREADY_MAX_BYTES", "50000000")
    monkeypatch.setenv("PRINTREADY_MAX_FACES", "1")
    with pytest.raises(ValueError, match="face limit"):
        inspect(models / "valid.stl", [220] * 3, units="mm")

def test_invalid_configurable_limits(monkeypatch):
    monkeypatch.setenv("PRINTREADY_MAX_FACES", "0")
    with pytest.raises(ValueError, match="positive integer"):
        inspection_limits()

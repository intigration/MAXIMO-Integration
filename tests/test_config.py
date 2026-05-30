import os
from pathlib import Path
import pytest

from maximo_integration import MaximoConfig


def test_load_project(tmp_path, monkeypatch):
    # create a minimal project file
    xml = tmp_path / "proj.xml"
    xml.write_text("""<?xml version='1.0'?>
<projDef>
  <comDef>
    <sourcePoints>
      <sourcePoint pointName="Test" hostName="H" appName="A" instanceID="1">
        <serviceURL>http://example.com</serviceURL>
      </sourcePoint>
    </sourcePoints>
    <destination-ws pointName="Dest" hostName="H" appName="A" instanceID="1">
      <serviceURL>http://example.com/dest</serviceURL>
    </destination-ws>
  </comDef>
</projDef>
""")
    cfg = MaximoConfig(xml)
    src = list(cfg.get_source_points())
    assert len(src) == 1
    assert src[0].name == "Test"
    dst = list(cfg.get_destination_points())
    assert len(dst) == 1
    assert dst[0].name == "Dest"

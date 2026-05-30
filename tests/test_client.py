import pytest
from maximo_integration import MaximoConfig, MaximoClient, SourcePoint, DestinationPoint
import tempfile
from pathlib import Path


def test_client_post(monkeypatch, tmp_path):
    # create a fake config
    xml = tmp_path / "proj.xml"
    xml.write_text("""<?xml version='1.0'?>
<projDef>
  <comDef>
    <sourcePoints>
      <sourcePoint pointName="Test" hostName="H" appName="A" instanceID="1">
        <serviceURL>http://example.com</serviceURL>
      </sourcePoint>
    </sourcePoints>
  </comDef>
</projDef>
""")
    cfg = MaximoConfig(xml)
    sp = next(cfg.get_source_points())

    class DummyResp:
        status_code = 200
        text = '<ok/>'
        def raise_for_status(self):
            pass

    def fake_post(url, data, headers):
        assert url == 'http://example.com'
        assert b'<root/>' in data or b'<root/>' in data
        return DummyResp()

    import requests
    monkeypatch.setattr(requests, 'post', fake_post)

    client = MaximoClient(cfg)
    out = client.call_source(sp, '<root/>')
    assert out == '<ok/>'


def test_client_with_relative_xslt(monkeypatch, tmp_path):
    # configuration file and xslt in same directory
    xslt = tmp_path / "convert.xsl"
    xslt.write_text("""<?xml version='1.0'?>
<xsl:stylesheet xmlns:xsl='http://www.w3.org/1999/XSL/Transform' version='1.0'>
  <xsl:template match="/">
    <root><xsl:value-of select="/foo"/></root>
  </xsl:template>
</xsl:stylesheet>
""")
    xml = tmp_path / "proj.xml"
    xml.write_text(f"""<?xml version='1.0'?>
<projDef>
  <comDef>
    <sourcePoints>
      <sourcePoint pointName="Test" hostName="H" appName="A" instanceID="1">
        <serviceURL>http://example.com</serviceURL>
        <transformer-xslt>convert.xsl</transformer-xslt>
      </sourcePoint>
    </sourcePoints>
  </comDef>
</projDef>
""")
    cfg = MaximoConfig(xml)
    sp = next(cfg.get_source_points())

    class DummyResp:
        status_code = 200
        text = '<ok/>'
        def raise_for_status(self):
            pass

    def fake_post(url, data, headers):
        # transformer should have run, so payload contains <root>...
        assert b'<root>bar</root>' in data
        return DummyResp()

    import requests
    monkeypatch.setattr(requests, 'post', fake_post)

    client = MaximoClient(cfg)
    out = client.call_source(sp, '<foo>bar</foo>')
    assert out == '<ok/>'


def test_client_with_nested_xslt(monkeypatch, tmp_path):
    # configuration points to xsl\WO7.XSL but file stored under a subdirectory
    subdir = tmp_path / "xsl" / "iMax01"
    subdir.mkdir(parents=True)
    xslt_file = subdir / "WO7.XSL"
    xslt_file.write_text("""<?xml version='1.0'?>
<xsl:stylesheet xmlns:xsl='http://www.w3.org/1999/XSL/Transform' version='1.0'>
  <xsl:template match="/">
    <changed/>
  </xsl:template>
</xsl:stylesheet>
""")
    xml = tmp_path / "proj.xml"
    xml.write_text("""<?xml version='1.0'?>
<projDef>
  <comDef>
    <sourcePoints>
      <sourcePoint pointName="Test" hostName="H" appName="A" instanceID="1">
        <serviceURL>http://example.com</serviceURL>
        <transformer-xslt>xsl\\WO7.XSL</transformer-xslt>
      </sourcePoint>
    </sourcePoints>
  </comDef>
</projDef>
""")
    cfg = MaximoConfig(xml)
    sp = next(cfg.get_source_points())

    class DummyResp:
        status_code = 200
        text = '<ok/>'
        def raise_for_status(self):
            pass

    def fake_post(url, data, headers):
        assert b'<changed/>' in data
        return DummyResp()

    import requests
    monkeypatch.setattr(requests, 'post', fake_post)

    client = MaximoClient(cfg)
    out = client.call_source(sp, '<foo/>')
    assert out == '<ok/>'

from lxml import etree
import tempfile

def test_xslt_transform(tmp_path):
    xslt = tmp_path / "t.xsl"
    xslt.write_text("""<?xml version='1.0'?>
<xsl:stylesheet xmlns:xsl='http://www.w3.org/1999/XSL/Transform' version='1.0'>
  <xsl:template match="/">
    <out><xsl:value-of select="/root/child"/></out>
  </xsl:template>
</xsl:stylesheet>
""")
    from maximo_integration.transformer import XSLTTransformer
    tr = XSLTTransformer(xslt)
    out = tr.apply("<root><child>hello</child></root>")
    assert '<out>hello</out>' in out

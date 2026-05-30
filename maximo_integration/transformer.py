from lxml import etree
from pathlib import Path


class XSLTTransformer:
    """Simple wrapper around lxml XSLT processor."""

    def __init__(self, xslt_path):
        self.xslt_path = Path(xslt_path)
        if not self.xslt_path.exists():
            raise FileNotFoundError(f"XSLT stylesheet not found: {self.xslt_path}")
        self._xslt = etree.XSLT(etree.parse(str(self.xslt_path)))

    def apply(self, xml_input: str) -> str:
        """Apply the stylesheet to an XML string and return the transformed XML string."""
        doc = etree.fromstring(xml_input.encode('utf-8'))
        result = self._xslt(doc)
        return str(result)

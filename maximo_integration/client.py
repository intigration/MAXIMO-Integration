import requests
from .transformer import XSLTTransformer
from .config import SourcePoint, DestinationPoint


class MaximoClient:
    """HTTP/SOAP client that sends documents to Maximo endpoints defined in config."""

    def __init__(self, config):
        self.config = config

    def _prepare_payload(self, payload: str, xslt_path: str) -> str:
        if xslt_path:
            # resolve relative path against configuration file directory if needed
            if not xslt_path.startswith('/') and not xslt_path.startswith('\\') and not ':' in xslt_path:
                cfg_dir = getattr(self.config, 'base_dir', None)
                if cfg_dir:
                    candidate = cfg_dir / xslt_path
                    if not candidate.exists():
                        # if direct path missing, search recursively for filename
                        # name = Path(xslt_path).name
                        name = xslt_path.split('/')[-1]

                        for p in cfg_dir.rglob(name):
                            candidate = p
                            break
                    xslt_path = str(candidate)
            transformer = XSLTTransformer(xslt_path)
            return transformer.apply(payload)
        return payload

    def call_source(self, point: SourcePoint, payload: str) -> str:
        prepared = self._prepare_payload(payload, point.xslt)
        headers = {'Content-Type': 'text/xml'}
        resp = requests.post(point.service_url, data=prepared.encode('utf-8'), headers=headers)
        resp.raise_for_status()
        return resp.text

    def call_destination(self, point: DestinationPoint, payload: str) -> str:
        prepared = self._prepare_payload(payload, point.xslt)
        headers = {'Content-Type': 'text/xml'}
        if point.soap_action:
            headers['SOAPAction'] = point.soap_action
        resp = requests.post(point.service_url, data=prepared.encode('utf-8'), headers=headers)
        resp.raise_for_status()
        return resp.text

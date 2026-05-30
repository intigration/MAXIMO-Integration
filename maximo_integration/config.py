import xml.etree.ElementTree as ET
from pathlib import Path


class SourcePoint:
    def __init__(self, name, host, app, instance, service_url,
                 comm_type=None, xslt=None, description=None, **kwargs):
        self.name = name
        self.host = host
        self.app = app
        self.instance = instance
        self.service_url = service_url
        self.comm_type = comm_type
        self.xslt = xslt
        self.description = description
        # leftover attributes may be kept for future use
        self.extra = kwargs

    @classmethod
    def from_element(cls, element: ET.Element):
        name = element.get('pointName')
        host = element.get('hostName')
        app = element.get('appName')
        instance = element.get('instanceID')
        service_url = element.findtext('serviceURL')
        comm_type = element.findtext('commType')
        xslt = element.findtext('transformer-xslt')
        description = element.findtext('description')
        return cls(name, host, app, instance, service_url,
                   comm_type=comm_type, xslt=xslt, description=description)


class DestinationPoint:
    def __init__(self, name, host, app, instance, service_url,
                 comm_type=None, xslt=None, description=None, soap_action=None,
                 port=None, **kwargs):
        self.name = name
        self.host = host
        self.app = app
        self.instance = instance
        self.service_url = service_url
        self.comm_type = comm_type
        self.xslt = xslt
        self.description = description
        self.soap_action = soap_action
        self.port = port
        self.extra = kwargs

    @classmethod
    def from_element(cls, element: ET.Element):
        name = element.get('pointName')
        host = element.get('hostName')
        app = element.get('appName')
        instance = element.get('instanceID')
        # serviceURL node may be missing or empty
        service_url = element.findtext('serviceURL') or ''
        comm_type = element.findtext('commType')
        xslt = element.findtext('transformer-xslt')
        description = element.findtext('description')
        soap_action = element.findtext('SOAP-Action')
        port = element.findtext('port')
        return cls(name, host, app, instance, service_url,
                   comm_type=comm_type, xslt=xslt, description=description,
                   soap_action=soap_action, port=port)


class MaximoConfig:
    def __init__(self, xml_path):
        self.xml_path = Path(xml_path)
        if not self.xml_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.xml_path}")
        self.tree = ET.parse(self.xml_path)
        self.root = self.tree.getroot()
        # base directory for resolving relative resources (xslt files etc.)
        self.base_dir = self.xml_path.parent

    def get_source_points(self):
        for sp in self.root.findall('.//sourcePoint'):
            yield SourcePoint.from_element(sp)

    def get_destination_points(self):
        # the project file uses both <destination-SensysDA> and <destination-ws>
        for dp in self.root.findall('.//*'):
            if dp.tag.startswith('destination-'):
                yield DestinationPoint.from_element(dp)

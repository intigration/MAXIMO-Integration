from maximo_integration import MaximoConfig, MaximoClient

cfg = MaximoConfig(r"..\Maximo Integration Configuration 1.042\MAXIMOPRJ.xml")
sp = next(cfg.get_source_points())
print('xslt raw:', sp.xslt)
client = MaximoClient(cfg)
try:
    out = client._prepare_payload('<root></root>', sp.xslt)
    print('transformed output length:', len(out))
except Exception as e:
    print('error during transform', repr(e))

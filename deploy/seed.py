import json
import demo_setup
import importer

importer.SOURCES = {k: v for k, v in importer.SOURCES.items() if v["tenant"] == "meridian"}
if len(importer.SOURCES) != 2:
    raise SystemExit("Expected both Meridian sources")
print(json.dumps(demo_setup.provision()))

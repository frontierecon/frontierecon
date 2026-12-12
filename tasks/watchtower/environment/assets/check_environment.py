"""Input integrity and readability only; never estimate research results."""
import hashlib
import importlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(root=ROOT):
    import geopandas as gpd
    import pandas as pd
    import rasterio

    report = {'kind': 'environment_check', 'scientific_score': None, 'files': [], 'libraries': {}}
    for name in ['numpy', 'pandas', 'scipy', 'statsmodels', 'pyreadstat', 'rasterio',
                 'geopandas', 'shapely', 'pyproj', 'pyogrio']:
        report['libraries'][name] = getattr(importlib.import_module(name), '__version__', 'unknown')
    tree = json.loads((root/'blank_tree.json').read_text())
    assert len(tree['nodes']) == 39 and len(tree['edges']) == 38
    for entry in json.loads((root/'data_inventory.json').read_text())['files']:
        path = root/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], str(path)
        item = {'file': entry['path'], 'sha256_ok': True}
        if path.suffix == '.dta':
            with pd.io.stata.StataReader(path, convert_categoricals=False) as reader:
                item.update(rows=len(reader.read()), columns=len(reader.variable_labels()))
            assert (item['rows'], item['columns']) == (entry['rows'], entry['columns'])
        elif path.suffix == '.tif':
            with rasterio.open(path) as raster:
                item.update(width=raster.width, height=raster.height, crs=str(raster.crs))
                raster.read(1, window=((0, 1), (0, 1)))
        elif path.suffix == '.shp':
            frame = gpd.read_file(path)
            item.update(features=len(frame), crs=str(frame.crs), geometry_types=list(frame.geom_type.unique()))
            assert len(frame) == 1 and set(frame.geom_type) == {'Point'}
        report['files'].append(item)
    report['ok'] = True
    return report


if __name__ == '__main__':
    print(json.dumps(check(), ensure_ascii=False, indent=2))

import json
import sys
from collections import defaultdict
from io import BytesIO
from zipfile import ZipFile

import contourpy
import numpy as np
import shapefile
from shapely.geometry import LineString, box, shape
from shapely.ops import linemerge, unary_union


west, south, east, north = 425400, 383100, 440400, 393100
frame = box(west, south, east, north)
metres_per_unit = 25
main_rivers = ('River Rivelin', 'River Loxley', 'River Don', 'Porter Brook', 'River Sheaf')


def lines(geometry):
    if geometry.is_empty:
        return
    if geometry.geom_type == 'LineString':
        yield geometry
    elif hasattr(geometry, 'geoms'):
        for part in geometry.geoms:
            yield from lines(part)


def svg_path(line, tolerance):
    points = line.simplify(tolerance).coords
    return 'M' + ' '.join(
        f'{(easting - west) / metres_per_unit:.1f},{(north - northing) / metres_per_unit:.1f}'
        for easting, northing in points
    )


def rivers(filename):
    groups = defaultdict(list)
    with ZipFile(filename) as archive:
        reader = shapefile.Reader(**{ext: BytesIO(archive.read('data/WatercourseLink.' + ext)) for ext in ('shp', 'shx', 'dbf')})
        for item in reader.iterShapeRecords(bbox=frame.bounds):
            name = item.record.name1
            if name in main_rivers:
                groups[name].extend(lines(shape(item.shape.__geo_interface__).intersection(frame)))
    result = {}
    for name in main_rivers:
        joined = unary_union(groups[name])
        if joined.geom_type == 'MultiLineString':
            joined = linemerge(joined)
        result[name] = ''.join(svg_path(line, 16) for line in lines(joined))
    return result


def relief(filename):
    grid = np.full((400, 600), np.nan)
    with ZipFile(filename) as archive:
        for tile in ('sk28', 'sk29', 'sk38', 'sk39', 'sk48', 'sk49'):
            path = next(entry for entry in archive.namelist() if entry.startswith(f'data/sk/{tile}_'))
            with ZipFile(BytesIO(archive.read(path))) as tile_zip:
                with tile_zip.open(tile.upper() + '.asc') as data:
                    header = dict(data.readline().decode().lower().split() for row in range(5))
                    heights = np.flipud(np.loadtxt(data))
                    left = (int(header['xllcorner']) - 420000) // 50
                    bottom = (int(header['yllcorner']) - 380000) // 50
                    grid[bottom:bottom+200, left:left+200] = heights
    contour = contourpy.contour_generator(x=420025 + np.arange(600)*50, y=380025 + np.arange(400)*50, z=grid)
    result = {'minor': [], 'major': []}
    for height in range(25, 551, 25):
        for coords in contour.lines(height):
            for line in lines(LineString(coords).intersection(frame)):
                if line.length > 260:
                    result['minor' if height % 100 else 'major'].append(svg_path(line, 40))
    return {key: ''.join(paths) for key, paths in result.items()}


if __name__ == '__main__':
    json.dump({'relief': relief(sys.argv[2]), 'rivers': rivers(sys.argv[1])}, sys.stdout, indent=2)
    print()

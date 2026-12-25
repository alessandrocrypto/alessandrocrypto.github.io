"""Build a small standalone SVG globe from Natural Earth public domain land data."""
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parents[1]
features = json.loads((root / "tools/land.geojson").read_text(encoding="utf-8"))["features"]
polygons = []
for feature in features:
    geom = feature["geometry"]
    chunks = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for chunk in chunks:
        ring = chunk[0]
        lons = [p[0] for p in ring]
        lats = [p[1] for p in ring]
        polygons.append((ring, min(lons), max(lons), min(lats), max(lats)))


def land(lon, lat):
    for ring, west, east, south, north in polygons:
        if not (west <= lon <= east and south <= lat <= north):
            continue
        inside = False
        j = len(ring) - 1
        for i, (x1, y1) in enumerate(ring):
            x2, y2 = ring[j]
            if (y1 > lat) != (y2 > lat) and lon < (x2-x1)*(lat-y1)/(y2-y1)+x1:
                inside = not inside
            j = i
        if inside:
            return True
    return False


cx, cy, radius = 350, 260, 216
center_lon, center_lat = 22, 14
phi0 = math.radians(center_lat)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 540" fill="none">',
         '<defs><radialGradient id="o"><stop stop-color="#1a4a55" stop-opacity=".23"/><stop offset=".8" stop-color="#123440" stop-opacity=".18"/><stop offset="1" stop-color="#65cbd2" stop-opacity=".1"/></radialGradient><radialGradient id="v"><stop stop-color="#a9f1f0" stop-opacity=".8"/><stop offset="1" stop-color="#79d0d5" stop-opacity=".45"/></radialGradient><clipPath id="c"><circle cx="350" cy="260" r="216"/></clipPath></defs>',
         '<circle cx="350" cy="260" r="216" fill="url(#o)" stroke="#90dce2" stroke-opacity=".36"/>',
         '<g clip-path="url(#c)" stroke="#76cbd3" stroke-opacity=".12" stroke-width=".8">']
for dx in range(-180, 181, 30):
    xx = cx + radius * math.sin(math.radians(dx))
    rx = max(1, radius * abs(math.cos(math.radians(dx))))
    parts.append(f'<ellipse cx="{xx:.1f}" cy="{cy}" rx="{rx:.1f}" ry="{radius}"/>')
for dy in range(-75, 76, 15):
    yy = cy - radius * math.sin(math.radians(dy))
    rr = radius * math.cos(math.radians(dy))
    parts.append(f'<ellipse cx="{cx}" cy="{yy:.1f}" rx="{rr:.1f}" ry="{max(1,rr*.16):.1f}"/>')
parts.append('</g><g clip-path="url(#c)" fill="url(#v)">')
for lat in range(-76, 81, 3):
    step = 3.2 / max(.45, math.cos(math.radians(lat)))
    lon = -180.0 + (lat % 2)*.7
    while lon < 180:
        phi = math.radians(lat)
        dl = math.radians(lon-center_lon)
        visible = math.sin(phi)*math.sin(phi0)+math.cos(phi)*math.cos(phi0)*math.cos(dl)
        if visible > .04 and land(lon, lat):
            x = cx + radius*math.cos(phi)*math.sin(dl)
            y = cy - radius*(math.sin(phi)*math.cos(phi0)-math.cos(phi)*math.cos(dl)*math.sin(phi0))
            size = .78 + .45*visible
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size:.2f}" opacity="{.3+.55*visible:.2f}"/>')
        lon += step
parts.append('</g><circle cx="350" cy="260" r="216" stroke="#b2ebed" stroke-opacity=".15" stroke-width="7"/>')
parts.append('<path d="M123 268a228 228 0 0 1 437-86" stroke="#9ce4e8" stroke-opacity=".55" stroke-width="1.3"/><circle cx="161" cy="146" r="3" fill="#d5ffff"/><circle cx="161" cy="146" r="8" fill="#9de3e5" opacity=".1"/>')
parts.append('</svg>')
(root / "assets/globe.svg").write_text(''.join(parts), encoding="utf-8")

# The same land sample points, including the hidden hemisphere, drive the
# lightweight orthographic canvas rotation. Keep the SVG as the no-JS and
# reduced-motion fallback.
points = []
for lat in range(-76, 81, 3):
    step = 3.2 / max(.45, math.cos(math.radians(lat)))
    lon = -180.0 + (lat % 2)*.7
    while lon < 180:
        if land(lon, lat):
            points.append([round(lon, 1), lat])
        lon += step
(root / "assets/globe-points.json").write_text(
    json.dumps(points, separators=(",", ":")), encoding="utf-8"
)

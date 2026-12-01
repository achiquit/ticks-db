### Script to update the elevations of all climbs in the United States. Shouldn't need this anymore because I updated add_data.py so that it accurately adds elevation data, but might as well keep this script if I need it because I just spent an hour recreating it since the last time I did this.

from pyhigh import get_elevation, clear_cache
import sqlite3
from sqlite3 import Cursor
import re

con = sqlite3.connect("ticks")
cur = con.cursor()
climbs_w_locs = []

res = cur.execute(f"""
    SELECT
        climbs.id, gps
    FROM
        climbs
    INNER JOIN areas ON areas.id = climbs.area
    WHERE areas.country = 'United States';
""")

for item in res:
    lat_lon = re.split(", ", item[1])
    lat = float(lat_lon[0])
    lon = float(lat_lon[1])
    elev = get_elevation(lat=lat, lon=lon)
    elev_ft = int(elev * 3.28)
    climbs_w_locs.append([item[0], elev_ft])
    print(f"ID: {item[0]}, lat/lon: {lat_lon}, elevation: {elev_ft}")



for climb in climbs_w_locs:
    new = cur.execute(f"""
        UPDATE
            climbs
        SET
            elevation = {climb[1]}
        WHERE
            id = {climb[0]}
    """)

con.commit()
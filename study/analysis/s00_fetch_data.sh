#!/usr/bin/env bash
# Download every raw input used by the study into study/data/raw/.
# All sources are public. INEGI rejects requests without a browser User-Agent.
# Requires: curl, unzip, osmium-tool (brew install osmium-tool / apt install osmium-tool).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
RAW="$HERE/../data/raw"
mkdir -p "$RAW"/{inegi,dem,naturalearth}
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
get() { [ -s "$2" ] || curl -fL -C - -A "$UA" --retry 5 -o "$2" "$1"; }

cd "$RAW/inegi"
# Census 2020: block/AGEB tabulation, Baja California
get https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/ageb_manzana/ageb_mza_urbana_02_cpv2020_csv.zip ageb_mza_02.zip
unzip -n -q ageb_mza_02.zip -d ageb_mza
# Marco Geoestadístico 2020, Baja California
get https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/espanol/bvinegi/productos/geografia/marcogeo/889463807469/02_bajacalifornia.zip mg_02.zip
unzip -n -q mg_02.zip 'conjunto_de_datos/*' -d mg
# DENUE (business directory), Baja California
get https://www.inegi.org.mx/contenidos/masiva/denue/denue_02_csv.zip denue_02_csv.zip
unzip -n -q denue_02_csv.zip 'conjunto_de_datos/*' -d denue
# Census 2020 long-form (cuestionario ampliado) microdata, all 32 states (for H1)
for s in ags bc bcs cam coa col chs chh cdmx dgo gto gro hgo jal mex mich mor nay nl oax pue qro qroo slp sin son tab tam tla ver yuc zac; do
  get "https://www.inegi.org.mx/contenidos/programas/ccpv/2020/microdatos/Censo2020_CA_${s}_csv.zip" "censo_ca_${s}.zip"
done
unzip -n -q -j censo_ca_bc.zip '*Personas*' -d censo_ca
# CONAPO urban marginalization index 2020 (AGEB)
get http://www.conapo.gob.mx/work/models/CONAPO/Marginacion/Datos_Abiertos/IMU_2020.zip IMU_2020.zip
unzip -n -q -j IMU_2020.zip '*.xlsx' -d . && mv -n ./*IMU*2020*.xlsx IMU_2020.xlsx 2>/dev/null || true

cd "$RAW/dem"
for t in N32_00_W117_00 N32_00_W118_00; do
  get "https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_${t}_DEM/Copernicus_DSM_COG_10_${t}_DEM.tif" "cop30_${t}.tif"
done

cd "$RAW/naturalearth"
get https://naciscdn.org/naturalearth/10m/physical/ne_10m_land.zip ne_10m_land.zip
get https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip ne_10m_admin0.zip
unzip -n -q ne_10m_land.zip; unzip -n -q ne_10m_admin0.zip

cd "$RAW"
get https://download.geofabrik.de/north-america/mexico-latest.osm.pbf mexico-latest.osm.pbf
[ -s tj_metro.osm.pbf ] || osmium extract -b -117.16,32.05,-116.40,32.72 -s smart mexico-latest.osm.pbf -o tj_metro.osm.pbf
echo "Raw data ready in $RAW"

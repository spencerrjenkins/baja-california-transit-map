#!/usr/bin/env python3
"""Render static maps of delivered features, with no external basemap requests."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon

from build import COLORS, category, home, uncertain

ROOT=Path(__file__).resolve().parents[1]


def lineparts(geometry):
    if not geometry:return
    if geometry["type"]=="LineString":yield geometry["coordinates"]
    elif geometry["type"]=="MultiLineString":yield from geometry["coordinates"]


def rings(geometry):
    if geometry["type"]=="Polygon":yield geometry["coordinates"][0]
    elif geometry["type"]=="MultiPolygon":
        for p in geometry["coordinates"]:yield p[0]


def draw(ax,data,reference,bounds,title,air=False):
    ax.set_facecolor("#eef0f1")
    for f in reference["features"]:
        for ring in rings(f["geometry"]):
            ax.add_patch(Polygon(ring,facecolor="#faf9f4",edgecolor="#9ba998",linewidth=0.7,zorder=1))
    routeindex={r["id"]:r for r in data["routes"]}
    for p in data["route_patterns"]:
        r=routeindex[p["route_id"]]
        if p.get('quality_flag'):continue
        schematic=p.get("geometry_class")=="schematic_connection"
        if schematic and (not air or not r["id"].startswith("core_asg")):continue
        _,style=home(r)
        if uncertain(p):style='uncertain'
        for line in lineparts(p.get("geometry")):
            xs,ys=zip(*[coord[:2] for coord in line])
            ax.plot(xs,ys,color="#"+COLORS[style],linewidth=0.65 if not schematic else 1.5,alpha=0.65 if not schematic else 0.9,zorder=3,linestyle="--" if schematic else "-")
    points=[s for s in data["stops"] if s.get("lon") is not None and s.get("lat") is not None]
    ax.scatter([s["lon"] for s in points],[s["lat"] for s in points],s=2,c="#343a3e",alpha=0.22,zorder=2,rasterized=True)
    ax.set_xlim(bounds[0],bounds[1]);ax.set_ylim(bounds[2],bounds[3]);ax.set_aspect(1.16)
    ax.set_title(title,loc="left",fontsize=11,fontweight="bold",pad=8)
    ax.grid(color="#b7c7c9",linewidth=0.4,alpha=0.45)
    ax.tick_params(labelsize=7,colors="#516067")
    ax.set_xlabel("Longitude (WGS84)",fontsize=7);ax.set_ylabel("Latitude (WGS84)",fontsize=7)
    for spine in ax.spines.values():spine.set_color("#b7c7c9")


def main():
    data=json.loads((ROOT/"data/canonical.json").read_text())
    ref=json.loads((ROOT/"output/reference_geography.geojson").read_text())
    out=ROOT/"output/previews";out.mkdir(exist_ok=True)
    fig,axs=plt.subplots(2,3,figsize=(17,11),constrained_layout=True)
    fig.get_layout_engine().set(rect=(0,0.09,1,0.91))
    panels=[((-117.4,-113.4,27.8,33.1),"Statewide · uneven coverage remains visible",False),
            ((-117.17,-116.65,32.32,32.65),"Tijuana / Tecate / Rosarito corridors",False),
            ((-115.65,-114.72,32.05,32.78),"Mexicali city and valley",False),
            ((-116.85,-116.35,31.55,32.05),"Ensenada and surrounding communities",False),
            ((-116.3,-114.4,29.4,31.6),"San Quintín / San Felipe · research gaps",False),
            ((-116.85,-113.8,27.8,32.0),"Island access · ASG links are schematic",True)]
    for ax,(bounds,title,air) in zip(axs.flat,panels):draw(ax,data,ref,bounds,title,air)
    fig.suptitle("Baja California passenger transport · evidence inventory",fontsize=20,fontweight="bold",x=0.02,ha="left")
    handles=[Line2D([0],[0],color="#"+COLORS[k],lw=2,label=label) for k,label in [("bus","Local/trunk"),("taxi","Shared taxi/calafia"),("rural","Rural/regional"),("through","Interstate/through"),("eligible","Eligibility service"),("external","External feeder"),("uncertain","Uncertain/historical"),("air","Schematic air")]]
    fig.legend(handles=handles,loc="outside lower center",ncol=8,frameon=False,fontsize=8.5)
    fig.text(0.02,0.025,f"Research updated: {data['metadata']['cutoff']}. Evidence overview includes optional historical/eligibility layers; flagged geometry is omitted. No observed operation.\nReference: INEGI Marco Geoestadístico, December 2025; statistical boundaries transformed to WGS84. No external basemap used.",fontsize=8,color="#516067")
    fig.savefig(out/"coverage_preview.png",dpi=180,bbox_inches="tight");fig.savefig(out/"coverage_preview.pdf",bbox_inches="tight");plt.close(fig)
    (out/"README.md").write_text("# Rendered previews\n\n`coverage_preview.png` and `.pdf` are rendered from delivered canonical geometry and INEGI statistical boundaries, without an external basemap. They include optional historical and eligibility layers, omit source-conflicting geometry, and show the geographic distribution of evidence rather than the default Google Earth layer state. They are not independent confirmation of vehicle operation.\n\nGoogle Earth screenshots in `google_earth/` are actual viewer captures described in `../audits/GOOGLE_EARTH_REVIEW.md`; basemap attribution remains embedded by the application.\n",encoding="utf-8")


if __name__=="__main__":main()

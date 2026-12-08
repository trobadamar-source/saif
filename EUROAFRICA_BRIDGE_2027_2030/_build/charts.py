# -*- coding: utf-8 -*-
import os, datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.dates as mdates
import data

NAVY = "#0E2A47"; BLUE = "#2B63C6"; GREEN = "#6FAE3B"; SAND = "#E9E2D0"; GREY = "#5B6770"; LIGHT = "#F4F1EA"; GOLD = "#C8A24A"
AXCOL = {"Transversal": GREY, "Cyber": NAVY, "Venture": BLUE, "Talent": GREEN}
OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "Carlito", "font.size": 11, "axes.edgecolor": "#BBBBBB",
                     "axes.spines.top": False, "axes.spines.right": False})

def fmt_k(x): return f"{x/1000:,.0f} k€".replace(",", ".")

def budget_axis():
    at = data.axis_totals(); tt = data.budget_totals()
    sc = ["P", "S", "I"]; labels = ["Piloto", "Estratégico", "Internacional"]
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
    bottom = [0, 0, 0]
    for axis in ["Talent", "Venture", "Cyber", "Transversal"]:
        vals = [at[axis][s] for s in sc]
        ax.bar(labels, vals, bottom=bottom, color=AXCOL[axis], width=0.55, label=axis if axis != "Transversal" else "Dirección y transversal")
        bottom = [b + v for b, v in zip(bottom, vals)]
    over = [tt[s]["indirect"] + tt[s]["contingency"] for s in sc]
    ax.bar(labels, over, bottom=bottom, color=SAND, width=0.55, label="Indirectos 7 % + contingencia 5 %")
    for i, s in enumerate(sc):
        ax.text(i, tt[s]["total"] * 1.02, fmt_k(tt[s]["total"]), ha="center", fontsize=12, color=NAVY, fontweight="bold")
    ax.set_ylabel("EUR"); ax.yaxis.set_major_formatter(lambda x, p: fmt_k(x))
    ax.legend(frameon=False, fontsize=9, loc="upper left"); ax.set_ylim(0, tt["I"]["total"] * 1.15)
    ax.set_title("Presupuesto 2027 por escenario y eje", loc="left", color=NAVY, fontsize=13, fontweight="bold")
    fig.tight_layout(); p = os.path.join(OUT, "budget_axis.png"); fig.savefig(p); plt.close(fig); return p

def gantt():
    tasks = data.TASKS
    fig, ax = plt.subplots(figsize=(11, 7.5), dpi=200)
    for i, t in enumerate(reversed(tasks)):
        s = dt.date.fromisoformat(t[3]); e = dt.date.fromisoformat(t[4])
        col = AXCOL.get(t[2], GREY)
        if "Go/No-Go" in t[1]:
            ax.scatter(mdates.date2num(s), i, marker="D", s=70, color=GOLD, zorder=3)
        else:
            ax.barh(i, max((e - s).days, 2), left=mdates.date2num(s), color=col, height=0.6)
        ax.text(mdates.date2num(dt.date(2026, 12, 1)), i, f"{t[0]}  {t[6][:58]}", va="center", ha="right", fontsize=7.5, color="#222")
    ax.set_yticks([]); ax.xaxis_date(); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.set_xlim(mdates.date2num(dt.date(2026, 12, 1)), mdates.date2num(dt.date(2028, 1, 31)))
    ax.grid(axis="x", color="#E5E5E5"); ax.spines["left"].set_visible(False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=AXCOL[k], label=k) for k in ["Transversal", "Talent", "Venture", "Cyber"]] +
              [plt.Line2D([], [], marker="D", color=GOLD, ls="", label="Go/No-Go")], frameon=False, fontsize=8, loc="upper right", ncol=5)
    ax.set_title("Cronograma 2027 (diagrama de Gantt)", loc="left", color=NAVY, fontsize=13, fontweight="bold")
    fig.subplots_adjust(left=0.36, right=0.98, top=0.94, bottom=0.07)
    p = os.path.join(OUT, "gantt.png"); fig.savefig(p); plt.close(fig); return p

def box(ax, x, y, w, h, txt, fc, tc="white", fs=10, bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03", fc=fc, ec="none"))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", color=tc, fontsize=fs, fontweight="bold" if bold else "normal", wrap=True)

def arrow(ax, a, b, col=GREY):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, color=col, lw=1.3))

def governance():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=200); ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    box(ax, 3, 5.0, 4, 0.75, "Comité Estratégico Bilateral\n(socios fundadores ES–MA · 2 reuniones/año)", NAVY)
    box(ax, 0.2, 3.7, 2.6, 0.7, "Comité Financiero y de Auditoría\n(incl. miembro independiente)", GREY, fs=9)
    box(ax, 7.2, 3.7, 2.6, 0.7, "Consejo Asesor\n(empresas, universidades)", GREY, fs=9)
    box(ax, 3.2, 3.6, 3.6, 0.85, "Dirección Ejecutiva\nFundación EuroÁfrica", BLUE)
    for i, (n, c) in enumerate([("Comité técnico\nCYBER", NAVY), ("Comité técnico\nVENTURE", BLUE), ("Comité técnico\nTALENT", GREEN)]):
        box(ax, 0.6 + i * 3.1, 1.9, 2.6, 0.8, n, c)
    box(ax, 0.6, 0.4, 8.8, 0.8, "Secretaría técnica · Coordinación Tánger-Tetuán · Gestión financiera · Protección de datos · Comunicación", LIGHT, tc=NAVY, fs=9)
    arrow(ax, (5, 5.0), (5, 4.45)); arrow(ax, (3.2, 4.0), (2.8, 4.05)); arrow(ax, (6.8, 4.0), (7.2, 4.05))
    for i in range(3): arrow(ax, (5, 3.6), (1.9 + i * 3.1, 2.7))
    for i in range(3): arrow(ax, (1.9 + i * 3.1, 1.9), (1.9 + i * 3.1, 1.2))
    p = os.path.join(OUT, "governance.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def integration():
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200); ax.set_xlim(0, 10); ax.set_ylim(0, 5.8); ax.axis("off")
    box(ax, 0.3, 3.6, 2.8, 1.2, "CYBER BRIDGE\nBootcamp 48 h · retos reales\nen entorno aislado", NAVY, fs=9.5)
    box(ax, 3.6, 3.6, 2.8, 1.2, "VENTURE BRIDGE\n16 semanas · Passport to Market\nSoft Landing bidireccional", BLUE, fs=9.5)
    box(ax, 6.9, 3.6, 2.8, 1.2, "TALENT BRIDGE\n80–120 h · mentoría · prácticas\nWomen in Tomorrow's Industries", GREEN, fs=9.5)
    box(ax, 2.0, 1.8, 6.0, 0.9, "EuroAfrica Bridge Passport\nID único · competencias · proyectos · movilidad · oportunidades", GOLD, fs=10)
    box(ax, 0.3, 0.3, 4.4, 0.9, "Empresas: retos, mentores, financiación, prácticas", LIGHT, tc=NAVY, fs=9)
    box(ax, 5.3, 0.3, 4.4, 0.9, "Universidades y centros: rigor, evaluación, certificación", LIGHT, tc=NAVY, fs=9)
    arrow(ax, (3.1, 4.2), (3.6, 4.2), NAVY); ax.text(3.35, 3.85, "prototipos", ha="center", fontsize=8, color=GREY)
    arrow(ax, (6.4, 4.2), (6.9, 4.2), BLUE); ax.text(6.65, 3.85, "empleo", ha="center", fontsize=8, color=GREY)
    arrow(ax, (8.3, 3.6), (8.3, 2.8)); arrow(ax, (1.7, 3.6), (2.6, 2.7)); arrow(ax, (5, 3.6), (5, 2.7))
    ax.annotate("", xy=(1.7, 4.8), xytext=(8.3, 4.8), arrowprops=dict(arrowstyle="-|>", color=GREEN, connectionstyle="arc3,rad=0.25", lw=1.2))
    ax.text(5, 5.5, "talento formado alimenta equipos del bootcamp y de las startups", ha="center", fontsize=8, color=GREY)
    arrow(ax, (2.5, 1.2), (3.5, 1.8)); arrow(ax, (7.5, 1.2), (6.5, 1.8))
    p = os.path.join(OUT, "integration.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def corridor():
    fig, ax = plt.subplots(figsize=(10, 3.4), dpi=200); ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 2.1), 10, 1.2, boxstyle="square,pad=0", fc="#EEF3FB", ec="none"))
    ax.add_patch(FancyBboxPatch((0, 0), 10, 1.2, boxstyle="square,pad=0", fc="#F1F7EC", ec="none"))
    ax.text(0.2, 2.95, "EUROPA · España · Illes Balears", color=BLUE, fontsize=10, fontweight="bold")
    ax.text(0.2, 0.15, "ÁFRICA · Marruecos · Tánger-Tetuán-Alhucemas", color=GREEN, fontsize=10, fontweight="bold")
    ax.text(5, 1.65, "ESTRECHO DE GIBRALTAR · 14 km", ha="center", color=GREY, fontsize=9)
    for x, t in [(1.6, "TALENTO"), (4.0, "CONOCIMIENTO"), (6.4, "INNOVACIÓN"), (8.6, "PROSPERIDAD")]:
        ax.annotate("", xy=(x, 2.1), xytext=(x, 1.2), arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.6))
        ax.text(x + 0.12, 1.65, t, fontsize=9, color=NAVY, fontweight="bold", va="center")
    ax.text(5, 2.55, "Palma · Madrid · Barcelona · Algeciras · Valencia", ha="center", fontsize=8.5, color=GREY)
    ax.text(5, 0.7, "Tánger · Tanger Med · Tetuán · Martil · Fahs Anjra", ha="center", fontsize=8.5, color=GREY)
    p = os.path.join(OUT, "corridor.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def toc():
    fig, ax = plt.subplots(figsize=(11, 3.4), dpi=200); ax.set_xlim(0, 11); ax.set_ylim(0, 3.4); ax.axis("off")
    cols = [("RECURSOS", "Equipo, socios,\nfinanciación,\nespacios, mentores", GREY),
            ("ACTIVIDADES", "Bootcamp, aceleración,\nitinerarios, movilidad,\nSummit", NAVY),
            ("RESULTADOS\nINMEDIATOS", "Personas formadas,\nprototipos, startups\naceleradas", BLUE),
            ("RESULTADOS\nINTERMEDIOS", "Prácticas, pilotos,\ncontratos, inserción", GREEN),
            ("IMPACTO\n2030", "Corredor estable de\ntalento e innovación\nES–MA", GOLD)]
    for i, (h, b, c) in enumerate(cols):
        x = 0.2 + i * 2.18
        box(ax, x, 2.3, 1.9, 0.9, h, c, fs=9.5)
        box(ax, x, 0.3, 1.9, 1.75, b, LIGHT, tc=NAVY, fs=9, bold=False)
        if i < 4: arrow(ax, (x + 1.9, 2.75), (x + 2.18, 2.75))
    p = os.path.join(OUT, "toc.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def funding_mix():
    sc = 1  # strategic
    items = [(f[0].split("·")[0].strip(), f[3 + sc]) for f in data.FUNDING if f[1] != "En especie" and f[3 + sc] > 0]
    tot = data.budget_totals()["S"]["total"]; gap = tot - sum(v for _, v in items)
    items.append(("Déficit a cubrir", gap))
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
    colors = [GREY, GREEN, BLUE, NAVY, "#7FA7E8", GOLD, "#D9534F"]
    ax.pie([v for _, v in items], labels=[f"{n}\n{fmt_k(v)}" for n, v in items], colors=colors[:len(items)],
           startangle=90, wedgeprops=dict(width=0.38, edgecolor="white"), textprops=dict(fontsize=8.5))
    ax.text(0, 0, f"Estratégico\n{fmt_k(tot)}\n0 € confirmado", ha="center", va="center", fontsize=10, color=NAVY, fontweight="bold")
    ax.set_title("Plan de financiación – escenario estratégico (todo potencial)", loc="left", color=NAVY, fontsize=12, fontweight="bold")
    p = os.path.join(OUT, "funding_mix.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def risk_heat():
    fig, ax = plt.subplots(figsize=(6.5, 5), dpi=200)
    import numpy as np
    z = np.array([[p * i for p in range(1, 6)] for i in range(1, 6)])
    ax.imshow(z, origin="lower", cmap="RdYlGn_r", alpha=0.35, extent=(0.5, 5.5, 0.5, 5.5))
    for r in data.RISKS:
        ax.text(r[3] + (hash(r[0]) % 5 - 2) * 0.12, r[4] + (hash(r[0][::-1]) % 5 - 2) * 0.1, r[0], fontsize=8, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=NAVY, lw=0.6))
    ax.set_xlabel("Probabilidad (1–5)"); ax.set_ylabel("Impacto (1–5)"); ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
    ax.set_title("Mapa de calor de riesgos", loc="left", color=NAVY, fontweight="bold")
    p = os.path.join(OUT, "risk_heat.png"); fig.savefig(p, bbox_inches="tight"); plt.close(fig); return p

def all_charts():
    return dict(budget=budget_axis(), gantt=gantt(), gov=governance(), integ=integration(), corridor=corridor(),
                toc=toc(), funding=funding_mix(), risk=risk_heat())

if __name__ == "__main__":
    print(all_charts())

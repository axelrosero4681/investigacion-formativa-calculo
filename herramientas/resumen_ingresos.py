"""Resumen de ingresos por mes y por vía.

Uso: python herramientas/resumen_ingresos.py plantillas/ingresos.csv
Columnas: fecha (AAAA-MM-DD), via, detalle, ingreso, costo, horas
"""
import csv
import sys
from collections import defaultdict

REPARTO = [("Necesidades", 0.50), ("Ahorro", 0.20), ("Reinversión", 0.20), ("Gustos", 0.10)]


def leer(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if not fila.get("fecha"):
                continue
            yield {
                "mes": fila["fecha"][:7],
                "via": fila.get("via") or "Otro",
                "ingreso": float(fila.get("ingreso") or 0),
                "costo": float(fila.get("costo") or 0),
                "horas": float(fila.get("horas") or 0),
            }


def main(ruta):
    meses = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0]))
    for r in leer(ruta):
        t = meses[r["mes"]][r["via"]]
        t[0] += r["ingreso"]; t[1] += r["costo"]; t[2] += r["horas"]
    if not meses:
        print("Aún no hay movimientos. Registra tu primer ingreso.")
        return
    for mes in sorted(meses):
        vias = meses[mes]
        ing = sum(v[0] for v in vias.values())
        gan = ing - sum(v[1] for v in vias.values())
        horas = sum(v[2] for v in vias.values())
        print(f"\n== {mes} ==  ingreso ${ing:.2f} · ganancia ${gan:.2f} · {horas:.1f} h"
              + (f" · ${gan / horas:.2f}/h" if horas else ""))
        for via, (i, c, h) in sorted(vias.items(), key=lambda kv: kv[1][1] - kv[1][0]):
            print(f"  {via:<20} ganancia ${i - c:8.2f}  {h:5.1f} h" + (f"  ${(i - c) / h:.2f}/h" if h else ""))
        print("  Reparto: " + " · ".join(f"{n} ${max(gan, 0) * p:.2f}" for n, p in REPARTO))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "plantillas/ingresos.csv")

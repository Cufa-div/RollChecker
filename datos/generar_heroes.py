"""Genera ../datos-heroes.js a partir de heroes_epic7db.txt (datos leídos de epic7db.com, copia del Fribbels Hero Library).

Uso:  python generar_heroes.py
- Nunca inventa datos: solo convierte lo leído (nombres de sets al formato de la app, fecha ISO, tiers de la lista de epic7db).
- Si un dato parece mal leído (por ejemplo HP y DEF base invertidos), lo deja en null y lo anota en «notas».
"""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))

# Nombres de sets de epic7db (inglés) -> clave de SETS en index.html
SETS = {"Speed": "velocidad", "Attack": "ataque", "Destruction": "destruccion", "Critical": "critico", "Health": "vida", "Defense": "defensa",
        "Hit": "impacto", "Resist": "resistencia", "Counter": "contraataque", "Lifesteal": "robovida", "Unity": "unidad", "Immunity": "inmunidad",
        "Rage": "ira", "Penetration": "penetracion", "Revenge": "venganza", "Injury": "lesion", "Protection": "proteccion", "Torrent": "torrente",
        "Riposte": "represalia", "Reversal": "inversion", "Warfare": "guerra", "Weakening": "debilitamiento", "Pursuit": "persecucion", "Fervor": "fervor"}

# Tiers SS y S (y A, desde los .txt) de https://epic7db.com/tier-list (PvP: «Last Updated: Mar 28, 2026»; PvE: «Last Updated: Aug 28, 2025»)
PVP = {"SS": "boss-arunka empyrean-ilynav lady-of-the-scales new-moon-luna rinak ruele-of-light school-nurse-yulha",
       "S": "ambitious-tywin belian blood-moon-haste conqueror-lilias death-dealer-ray dragon-bride-senya eternal-wanderer-ludwig fallen-cecilia frieren genesis-ras harsetti hecate last-rider-krau lone-wolf-peira notos sea-phantom-politis setsuka shepherd-of-the-dark-diene urban-shadow-choux witch-of-the-mere-tenebria"}
PVE = {"SS": "afternoon-soak-flan angelic-montmorancy brieg fenne robin sea-phantom-politis specter-tenebria tamarinne",
       "S": "ainos-20 arbiter-vildred blood-blade-karin challenger-dominiel cidd commander-lorina conqueror-lilias diene free-spirit-tieria iseria laia landy lone-crescent-bellona mascot-hazel roana young-senya"}
tier = lambda d: {s: t for t, lista in d.items() for s in lista.split()}
T_PVP, T_PVE = tier(PVP), tier(PVE)
# Tier A (tierA_pvp.txt / tierA_pve.txt, mismas listas de epic7db): solo si el héroe no está ya en SS o S de esa lista
for _arch, _mapa in (("tierA_pvp.txt", T_PVP), ("tierA_pve.txt", T_PVE)):
    for _s in open(__file__.rsplit("generar_heroes.py", 1)[0] + _arch, encoding="utf-8").read().split():
        _mapa.setdefault(_s, "A")

MESES = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}


def fecha_iso(t):
    m = re.match(r"(\w+) (\d+)\w*, (\d{4})", t or "")
    return "%s-%02d-%02d" % (m.group(3), MESES[m.group(1)], int(m.group(2))) if m else None


def a_json(linea):
    # Las claves vienen sin comillas ({slug:"..."}): se las pone y se valida con json.loads (no se ejecuta nada).
    return json.loads(re.sub(r'([{,])([a-z]+):', r'\1"\2":', linea))


heroes, avisos = [], []
for linea in open(os.path.join(AQUI, "heroes_epic7db.txt"), encoding="utf-8"):
    if not linea.strip():
        continue
    h = a_json(linea.strip())
    notas = []
    b = h["base"]
    if b and b["hp"] < b["def"] * 3 and b["hp"] < 2000:    # HP base < 2000 con DEF base > 3x: casi seguro invertidos al leer
        notas.append("HP y DEF base leídos invertidos (HP %d, DEF %d): se descartan los stats base." % (b["hp"], b["def"]))
        h["base"] = None
    combos = [tuple(s["sets"]) for s in h["sets"]]
    if len(set(combos)) != len(combos):
        notas.append("La página muestra dos combinaciones de sets iguales %s: sin confirmar." % (list(combos[0]),))
    sets = []
    for s in sorted(h["sets"], key=lambda x: -x["uso"]):
        claves = []
        for n in s["sets"]:
            if n not in SETS:
                raise SystemExit("Set desconocido: " + n)
            claves.append(SETS[n])
        sets.append({"sets": claves, "uso": s["uso"]})
    heroes.append({"nombre": h["nombre"], "slug": h["slug"], "clase": h["clase"], "elemento": h["elemento"],
                   "tier": {"pvp": T_PVP.get(h["slug"]), "pve": T_PVE.get(h["slug"])},
                   "base": h["base"], "stats": h["stats"], "sets": sets, "actualizado": fecha_iso(h["fecha"]), "notas": notas})
    avisos += [h["nombre"] + ": " + n for n in notas]

fechas = sorted({x["actualizado"] for x in heroes if x["actualizado"]})
datos = {
    "fuente": "epic7db.com (copia del Hero Library de Fribbels)",
    "fecha": fechas[-1] if fechas else None,
    "aviso": "Promedios de las builds reales de los jugadores. Fribbels modifica al azar hasta un 2 % el ATK, DEF y HP para mantener el anonimato. Los tiers vienen de epic7db.com/tier-list (PvP 2026-03-28, PvE 2025-08-28).",
    "heroes": heroes,
}
salida = os.path.join(AQUI, "..", "datos-heroes.js")
with open(salida, "w", encoding="utf-8", newline="\n") as f:
    f.write("// GENERADO por datos/generar_heroes.py a partir de datos/heroes_epic7db.txt: no editar a mano.\n")
    f.write("window.DATOS_HEROES = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n")
print(len(heroes), "héroes ->", os.path.normpath(salida))
for a in avisos:
    print("AVISO:", a)

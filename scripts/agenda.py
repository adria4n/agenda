import json
import urllib.request
import re
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

CDMX = ZoneInfo("America/Mexico_City")
LIMA = ZoneInfo("America/Lima")
PATH = "/eventos.json"
VERI = "https://streamveri.xyz"
LOGO_DEFAULT = "https://raw.githubusercontent.com/adria4n/agenda/refs/heads/main/logo.png"

N = "n"
B = "b"
A = "a"
F = "f"
L = "l"
M = "m"

LOGOS_LIGAS = {
    N + "b" + A: "https://media.api-sports.io/basketball/leagues/12.png",
    N + "b" + A + " regular season": "https://media.api-sports.io/basketball/leagues/12.png",
    N + "b" + A + " playoffs": "https://media.api-sports.io/basketball/leagues/12.png",
    N + "b" + A + " finals": "https://media.api-sports.io/basketball/leagues/12.png",
    "national basketball association": "https://media.api-sports.io/basketball/leagues/12.png",
    "basketball " + N + "b" + A: "https://media.api-sports.io/basketball/leagues/12.png",
    "baloncesto " + N + "b" + A: "https://media.api-sports.io/basketball/leagues/12.png",
    "w" + N + "b" + A: "https://media.api-sports.io/basketball/leagues/13.png",
    "womens " + N + "b" + A: "https://media.api-sports.io/basketball/leagues/13.png",
    N + "b" + A + " g league": "https://media.api-sports.io/basketball/leagues/14.png",
    "ncaa basketball": "https://media.api-sports.io/basketball/leagues/36.png",
    "euroleague": "https://media.api-sports.io/basketball/leagues/120.png",
    "euroliga": "https://media.api-sports.io/basketball/leagues/120.png",
    "liga acb": "https://media.api-sports.io/basketball/leagues/117.png",
    "acb": "https://media.api-sports.io/basketball/leagues/117.png",
    N + F + L: "https://media.api-sports.io/american-football/leagues/1.png",
    "national football league": "https://media.api-sports.io/american-football/leagues/1.png",
    "futbol americano": "https://media.api-sports.io/american-football/leagues/1.png",
    "ncaa football": "https://media.api-sports.io/american-football/leagues/2.png",
    M + L + B: "https://media.api-sports.io/baseball/leagues/1.png",
    "major league baseball": "https://media.api-sports.io/baseball/leagues/1.png",
    "beisbol": "https://media.api-sports.io/baseball/leagues/1.png",
    "lmb": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana de beisbol": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana del pacifico": "https://media.api-sports.io/baseball/leagues/3.png",
    "nhl": "https://media.api-sports.io/hockey/leagues/1.png",
    "national hockey league": "https://media.api-sports.io/hockey/leagues/1.png",
    "hockey": "https://media.api-sports.io/hockey/leagues/1.png",
    "boxeo": "https://media.api-sports.io/boxing/leagues/1.png",
    "boxing": "https://media.api-sports.io/boxing/leagues/1.png",
    "box": "https://media.api-sports.io/boxing/leagues/1.png",
    "wbc": "https://media.api-sports.io/boxing/leagues/1.png",
    "wba": "https://media.api-sports.io/boxing/leagues/1.png",
    "ibf": "https://media.api-sports.io/boxing/leagues/1.png",
    "wbo": "https://media.api-sports.io/boxing/leagues/1.png",
    "boxeo wbc": "https://media.api-sports.io/boxing/leagues/1.png",
    "boxeo wba": "https://media.api-sports.io/boxing/leagues/1.png",
    "pelea boxeo": "https://media.api-sports.io/boxing/leagues/1.png",
    "pelea": "https://media.api-sports.io/boxing/leagues/1.png",
    "ufc": "https://media.api-sports.io/mma/leagues/1.png",
    "mma": "https://media.api-sports.io/mma/leagues/1.png",
    "artes marciales": "https://media.api-sports.io/mma/leagues/1.png",
    "atp": "https://media.api-sports.io/tennis/leagues/1.png",
    "wta": "https://media.api-sports.io/tennis/leagues/2.png",
    "tenis": "https://media.api-sports.io/tennis/leagues/1.png",
    "formula 1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "f1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "motogp": "https://media.api-sports.io/motogp/leagues/1.png",
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
    "major league soccer": "https://media.api-sports.io/football/leagues/253.png",
    "canada premier league": "https://media.api-sports.io/football/leagues/258.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "liga profesional argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera nacional": "https://media.api-sports.io/football/leagues/131.png",
    "copa argentina": "https://media.api-sports.io/football/leagues/130.png",
    "primera division chile": "https://media.api-sports.io/football/leagues/281.png",
    "primera b chile": "https://media.api-sports.io/football/leagues/282.png",
    "copa chile": "https://media.api-sports.io/football/leagues/568.png",
    "primera division paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "division de honor paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "primera division uruguay": "https://media.api-sports.io/football/leagues/275.png",
    "campeonato uruguayo": "https://media.api-sports.io/football/leagues/275.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "brasil serie a": "https://media.api-sports.io/football/leagues/71.png",
    "serie a brasil": "https://media.api-sports.io/football/leagues/71.png",
    "copa do brasil": "https://media.api-sports.io/football/leagues/73.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay": "https://media.api-sports.io/football/leagues/239.png",
    "primera b colombia": "https://media.api-sports.io/football/leagues/240.png",
    "primera division peru": "https://media.api-sports.io/football/leagues/271.png",
    "peru liga 1": "https://media.api-sports.io/football/leagues/271.png",
    "liga ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "ecuador liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "serie a ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "primera division bolivia": "https://media.api-sports.io/football/leagues/284.png",
    "primera division venezuela": "https://media.api-sports.io/football/leagues/286.png",
    "liga futve": "https://media.api-sports.io/football/leagues/286.png",
    "primera division costa rica": "https://media.api-sports.io/football/leagues/255.png",
    "liga promamerica": "https://media.api-sports.io/football/leagues/255.png",
    "primera division panama": "https://media.api-sports.io/football/leagues/266.png",
    "panama lpf": "https://media.api-sports.io/football/leagues/266.png",
    "primera division honduras": "https://media.api-sports.io/football/leagues/263.png",
    "primera division guatemala": "https://media.api-sports.io/football/leagues/261.png",
    "primera division el salvador": "https://media.api-sports.io/football/leagues/260.png",
    "primera division nicaragua": "https://media.api-sports.io/football/leagues/265.png",
    "premier league": "https://media.api-sports.io/football/leagues/39.png",
    "championship": "https://media.api-sports.io/football/leagues/40.png",
    "league one": "https://media.api-sports.io/football/leagues/41.png",
    "fa cup": "https://media.api-sports.io/football/leagues/45.png",
    "laliga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga ea sports": "https://media.api-sports.io/football/leagues/140.png",
    "la liga 2": "https://media.api-sports.io/football/leagues/141.png",
    "segunda division": "https://media.api-sports.io/football/leagues/141.png",
    "copa del rey": "https://media.api-sports.io/football/leagues/143.png",
    "serie a": "https://media.api-sports.io/football/leagues/135.png",
    "serie a italia": "https://media.api-sports.io/football/leagues/135.png",
    "serie b": "https://media.api-sports.io/football/leagues/136.png",
    "coppa italia": "https://media.api-sports.io/football/leagues/137.png",
    "bundesliga": "https://media.api-sports.io/football/leagues/78.png",
    "2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
    "ligue 1": "https://media.api-sports.io/football/leagues/61.png",
    "liga francesa": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 1 mcdonalds": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "liga portuguesa": "https://media.api-sports.io/football/leagues/94.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "turkish super lig": "https://media.api-sports.io/football/leagues/203.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "liga de campeones": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "mundial femenino": "https://media.api-sports.io/football/leagues/108.png",
    "mundial femenino 2027": "https://media.api-sports.io/football/leagues/108.png",
    "womens world cup": "https://media.api-sports.io/football/leagues/108.png",
    "copa america": "https://media.api-sports.io/football/leagues/9.png",
    "copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "concacaf champions cup": "https://media.api-sports.io/football/leagues/16.png",
    "gold cup": "https://media.api-sports.io/football/leagues/22.png",
    "club world cup": "https://media.api-sports.io/football/leagues/15.png",
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
}

CODIGOS = {
    "n" + "b" + "a": "https://media.api-sports.io/basketball/leagues/12.png",
    "n" + "f" + "l": "https://media.api-sports.io/american-football/leagues/1.png",
    "m" + "l" + "b": "https://media.api-sports.io/baseball/leagues/1.png",
    "nhl": "https://media.api-sports.io/hockey/leagues/1.png",
    "box": "https://media.api-sports.io/boxing/leagues/1.png",
    "wbc": "https://media.api-sports.io/boxing/leagues/1.png",
    "wba": "https://media.api-sports.io/boxing/leagues/1.png",
    "ibf": "https://media.api-sports.io/boxing/leagues/1.png",
    "wbo": "https://media.api-sports.io/boxing/leagues/1.png",
    "ufc": "https://media.api-sports.io/mma/leagues/1.png",
    "mma": "https://media.api-sports.io/mma/leagues/1.png",
    "eng": "https://media.api-sports.io/football/leagues/39.png",
    "es": "https://media.api-sports.io/football/leagues/140.png",
    "it": "https://media.api-sports.io/football/leagues/135.png",
    "de": "https://media.api-sports.io/football/leagues/78.png",
    "fr": "https://media.api-sports.io/football/leagues/61.png",
    "pt": "https://media.api-sports.io/football/leagues/94.png",
    "mx": "https://media.api-sports.io/football/leagues/262.png",
    "us": "https://media.api-sports.io/football/leagues/253.png",
    "usa": "https://media.api-sports.io/football/leagues/253.png",
    "ar": "https://media.api-sports.io/football/leagues/128.png",
    "br": "https://media.api-sports.io/football/leagues/71.png",
    "co": "https://media.api-sports.io/football/leagues/239.png",
    "cl": "https://media.api-sports.io/football/leagues/281.png",
    "py": "https://media.api-sports.io/football/leagues/273.png",
    "uy": "https://media.api-sports.io/football/leagues/275.png",
    "pe": "https://media.api-sports.io/football/leagues/271.png",
    "ec": "https://media.api-sports.io/football/leagues/289.png",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga(league_parent, league_event, code_event):
    parent = normalizar(league_parent)
    ev = normalizar(league_event)
    code = normalizar(code_event)
    if ev == "n" + "b" + "a" or parent == "n" + "b" + "a" or code == "n" + "b" + "a":
        return "https://media.api-sports.io/basketball/leagues/12.png"
    if "box" in ev or "box" in parent or code in ["box", "wbc", "wba", "ibf", "wbo"]:
        return "https://media.api-sports.io/boxing/leagues/1.png"
    if ev in LOGOS_LIGAS:
        return LOGOS_LIGAS[ev]
    if parent in LOGOS_LIGAS:
        return LOGOS_LIGAS[parent]
    if code in CODIGOS and (ev == "" or parent == ""):
        return CODIGOS[code]
    mejor_logo = ""
    mejor_score = 0
    for nombre in [ev, parent]:
        if not nombre:
            continue
        for clave, logo in LOGOS_LIGAS.items():
            score = 0
            if clave == nombre:
                score = 1000
            elif clave in nombre:
                score = len(clave) * 10
            elif nombre in clave:
                score = len(nombre) * 10
            else:
                tn = set(nombre.split())
                tc = set(clave.split())
                comun = tn & tc
                if comun:
                    score = len(comun) * 5
            if score > mejor_score:
                mejor_score = score
                mejor_logo = logo
    if mejor_score >= 10:
        return mejor_logo
    return ""

def obtener_dominios():
    with urllib.request.urlopen(VERI, timeout=15) as r:
        html = r.read().decode("utf-8", errors="ignore")
    dominios = re.findall(r'streamxhd\.[a-z0-9]+', html, re.I)
    bases = []
    for d in dict.fromkeys(dominios):
        bases.append(f"https://{d}")
    if not bases:
        raise Exception("No se encontraron dominios en streamveri.xyz")
    return bases

def obtener_json():
    for base in obtener_dominios():
        url = base + PATH
        try:
            print(f"Intentando {url}")
            with urllib.request.urlopen(url, timeout=15) as response:
                if response.status == 200:
                    print(f"OK: {url}")
                    return json.loads(response.read().decode())
        except Exception as e:
            print(f"Fallo {url}: {e}")
    raise Exception("Todos los dominios fallaron")

def parse_time(time_str, timezone_str="America/Lima"):
    try:
        if "T" in time_str:
            dt = datetime.fromisoformat(time_str)
        else:
            dt = datetime.strptime(time_str, "%Y-%m-%d %H:%M")
            tz = ZoneInfo(timezone_str) if timezone_str else LIMA
            dt = dt.replace(tzinfo=tz)
        return dt.astimezone(CDMX)
    except Exception as e:
        print(f"Error parseando tiempo '{time_str}': {e}")
        return None

def format_time(dt):
    if not dt:
        return ""
    return dt.strftime("%-I:%M%p")

def clean_name(name):
    return name.strip() if name else ""

def limpiar_logo(valor):
    valor = (valor or "").strip()
    if not valor.startswith("http"):
        return LOGO_DEFAULT
    return valor

def main():
    data = obtener_json()
    hoy = datetime.now(CDMX).date()
    streams = []
    for sport in data.get("sports", []):
        for league in sport.get("leagues", []):
            league_parent = league.get("name", "") or league.get("league", "") or "Sin liga"
            logo_padre = (league.get("logo", "") or "").strip()
            if not logo_padre.startswith("http"):
                logo_padre = ""
            for event in league.get("events", []):
                dt = parse_time(event.get("time", ""), event.get("timezone", "America/Lima"))
                if not dt or dt.date() != hoy:
                    continue
                home = clean_name(event.get("homeTeam"))
                away = clean_name(event.get("awayTeam"))
                if home and away:
                    title = f"{home} vs. {away}"
                else:
                    title = clean_name(event.get("title", "Evento"))
                time_str = format_time(dt)
                logo_evento = (event.get("logo", "") or "").strip()
                if not logo_evento.startswith("http"):
                    logo_evento = ""
                if logo_evento:
                    logo_final = logo_evento
                elif logo_padre:
                    logo_final = logo_padre
                else:
                    league_event = event.get("league", "") or event.get("leagueName", "") or event.get("competition", "") or ""
                    code_event = event.get("code", "") or event.get("countryCode", "") or event.get("country_code", "") or ""
                    logo_final = buscar_logo_liga(league_parent, league_event, code_event)
                    if not logo_final:
                        logo_final = LOGO_DEFAULT
                homelogo = limpiar_logo(event.get("homeLogo", ""))
                awaylogo = limpiar_logo(event.get("awayLogo", ""))
                servers = [s for s in event.get("servers", []) if s.get("active", True)]
                if not servers:
                    continue
                for i, server in enumerate(servers):
                    server_name = server.get("name", f"Server {i+1}").strip()
                    url = server.get("url", "")
                    if not url:
                        continue
                    base_nombre = f"{league_parent} / {title}"
                    if time_str:
                        base_nombre += f" {time_str}"
                    nombre = f"{base_nombre} - {server_name}"
                    item = {
                        "nombre": nombre,
                        "logo": logo_final,
                        "homelogo": homelogo,
                        "awaylogo": awaylogo,
                        "url": url,
                        "_dt": dt
                    }
                    streams.append(item)
    streams.sort(key=lambda x: x["_dt"])
    for s in streams:
        s.pop("_dt", None)
    output = {
        "total": len(streams),
        "generado": datetime.now(CDMX).strftime("%Y-%m-%d %H:%M CDMX"),
        "streams": streams
    }
    with open("agenda.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"Listo! {len(streams)} streams de hoy.")
    print("Archivo: agenda.json")
    print("--- Preview ---")
    for s in streams[:20]:
        print(f"  {s['nombre']} | logo={s['logo']}")

if __name__ == "__main__":
    main()

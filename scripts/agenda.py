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

LOGO_NBA = "https://a.espncdn.com/i/leagues/sport/basketball/【entity-nba¦canonical_name=NBA】.png"
LOGO_BOX = "https://a.espncdn.com/i/leagues/sport/boxing/boxing.png"
LOGO_NFL = "https://a.espncdn.com/i/leagues/sport/football/nfl.png"
LOGO_MLB = "https://a.espncdn.com/i/leagues/sport/baseball/mlb.png"
LOGO_NHL = "https://a.espncdn.com/i/leagues/sport/hockey/nhl.png"
LOGO_UFC = "https://a.espncdn.com/i/leagues/sport/mma/mma.png"

CODE_TO_LOGO = {
    "【entity-NBA¦canonical_name=NBA】": LOGO_NBA,
    "WNBA": "https://a.espncdn.com/i/leagues/sport/basketball/wnba.png",
    "【entity-NFL¦canonical_name=NFL】": LOGO_NFL,
    "【entity-MLB¦canonical_name=MLB】": LOGO_MLB,
    "【entity-NHL¦canonical_name=NHL】": LOGO_NHL,
    "BOX": LOGO_BOX,
    "BOXEO": LOGO_BOX,
    "BOXING": LOGO_BOX,
    "WBC": LOGO_BOX,
    "WBA": LOGO_BOX,
    "IBF": LOGO_BOX,
    "【entity-WBO¦canonical_name=WBO】": LOGO_BOX,
    "【entity-UFC¦canonical_name=UFC】": LOGO_UFC,
    "MMA": LOGO_UFC,
    "【entity-F1¦canonical_name=F1】": "https://media.api-sports.io/formula-1/leagues/1.png",
    "【entity-ATP¦canonical_name=ATP】": "https://media.api-sports.io/tennis/leagues/1.png",
    "【entity-WTA¦canonical_name=WTA】": "https://media.api-sports.io/tennis/leagues/2.png",
}

LOGOS_POR_LIGA_CODIGO = {
    ("championship", "ENG"): "https://media.api-sports.io/football/leagues/40.png",
    ("championship", "SCO"): "https://media.api-sports.io/football/leagues/180.png",
    ("premier league", "ENG"): "https://media.api-sports.io/football/leagues/39.png",
    ("premier league", "SCO"): "https://media.api-sports.io/football/leagues/179.png",
    ("laliga", "ES"): "https://media.api-sports.io/football/leagues/140.png",
    ("la liga", "ES"): "https://media.api-sports.io/football/leagues/140.png",
    ("la liga 2", "ES"): "https://media.api-sports.io/football/leagues/141.png",
    ("segunda division", "ES"): "https://media.api-sports.io/football/leagues/141.png",
    ("serie a", "IT"): "https://media.api-sports.io/football/leagues/135.png",
    ("serie a", "BR"): "https://media.api-sports.io/football/leagues/71.png",
    ("serie b", "IT"): "https://media.api-sports.io/football/leagues/136.png",
    ("serie b", "BR"): "https://media.api-sports.io/football/leagues/72.png",
    ("bundesliga", "DE"): "https://media.api-sports.io/football/leagues/78.png",
    ("bundesliga", "AT"): "https://media.api-sports.io/football/leagues/169.png",
    ("2 bundesliga", "DE"): "https://media.api-sports.io/football/leagues/79.png",
    ("ligue 1", "FR"): "https://media.api-sports.io/football/leagues/61.png",
    ("ligue 2", "FR"): "https://media.api-sports.io/football/leagues/62.png",
    ("primeira liga", "PT"): "https://media.api-sports.io/football/leagues/94.png",
    ("eredivisie", "NL"): "https://media.api-sports.io/football/leagues/88.png",
    ("super lig", "TR"): "https://media.api-sports.io/football/leagues/203.png",
    ("liga mx", "MX"): "https://media.api-sports.io/football/leagues/262.png",
    ("liga expansion mx", "MX"): "https://media.api-sports.io/football/leagues/263.png",
    ("mls", "US"): "https://media.api-sports.io/football/leagues/253.png",
    ("mls", "USA"): "https://media.api-sports.io/football/leagues/253.png",
    ("primera division", "AR"): "https://media.api-sports.io/football/leagues/128.png",
    ("primera division", "CL"): "https://media.api-sports.io/football/leagues/281.png",
    ("primera division", "PE"): "https://media.api-sports.io/football/leagues/271.png",
    ("primera division", "PY"): "https://media.api-sports.io/football/leagues/273.png",
    ("primera division", "UY"): "https://media.api-sports.io/football/leagues/275.png",
    ("primera division", "VE"): "https://media.api-sports.io/football/leagues/286.png",
    ("primera division", "BO"): "https://media.api-sports.io/football/leagues/284.png",
    ("primera division", "CR"): "https://media.api-sports.io/football/leagues/255.png",
    ("primera division", "GT"): "https://media.api-sports.io/football/leagues/261.png",
    ("primera division", "HN"): "https://media.api-sports.io/football/leagues/263.png",
    ("primera a", "CO"): "https://media.api-sports.io/football/leagues/239.png",
    ("liga pro", "EC"): "https://media.api-sports.io/football/leagues/289.png",
    ("liga pro", "BE"): "https://media.api-sports.io/football/leagues/144.png",
    ("nba", "US"): LOGO_NBA,
    ("nba", "USA"): LOGO_NBA,
    ("nba", "NBA"): LOGO_NBA,
    ("boxeo", "BOX"): LOGO_BOX,
    ("boxing", "BOX"): LOGO_BOX,
    ("box", "BOX"): LOGO_BOX,
    ("boxeo", "WBC"): LOGO_BOX,
    ("boxeo", "WBA"): LOGO_BOX,
    ("nfl", "US"): LOGO_NFL,
    ("nfl", "USA"): LOGO_NFL,
    ("mlb", "US"): LOGO_MLB,
    ("nhl", "US"): LOGO_NHL,
    ("champions league", "UEFA"): "https://media.api-sports.io/football/leagues/2.png",
    ("europa league", "UEFA"): "https://media.api-sports.io/football/leagues/3.png",
    ("conference league", "UEFA"): "https://media.api-sports.io/football/leagues/848.png",
    ("copa libertadores", "CONMEBOL"): "https://media.api-sports.io/football/leagues/13.png",
    ("copa sudamericana", "CONMEBOL"): "https://media.api-sports.io/football/leagues/11.png",
    ("copa america", "CONMEBOL"): "https://media.api-sports.io/football/leagues/9.png",
    ("gold cup", "CONCACAF"): "https://media.api-sports.io/football/leagues/22.png",
    ("concacaf champions cup", "CONCACAF"): "https://media.api-sports.io/football/leagues/16.png",
    ("world cup", "FIFA"): "https://media.api-sports.io/football/leagues/1.png",
    ("mundial femenino", "FIFA"): "https://media.api-sports.io/football/leagues/108.png",
    ("mundial femenino 2027", "FIFA"): "https://media.api-sports.io/football/leagues/108.png",
    ("saudi pro league", "SA"): "https://media.api-sports.io/football/leagues/307.png",
    ("liga arabia saudita", "SA"): "https://media.api-sports.io/football/leagues/307.png",
}

LOGOS_LIGAS = {
    "nba": LOGO_NBA,
    "national basketball association": LOGO_NBA,
    "baloncesto nba": LOGO_NBA,
    "basketball nba": LOGO_NBA,
    "nba regular season": LOGO_NBA,
    "nba playoffs": LOGO_NBA,
    "nba finals": LOGO_NBA,
    "wnba": "https://a.espncdn.com/i/leagues/sport/basketball/wnba.png",
    "nfl": LOGO_NFL,
    "national football league": LOGO_NFL,
    "futbol americano": LOGO_NFL,
    "【entity-mlb¦canonical_name=MLB】": LOGO_MLB,
    "【entity-major league baseball¦canonical_name=Major League Baseball】": LOGO_MLB,
    "beisbol": LOGO_MLB,
    "【entity-nhl¦canonical_name=NHL】": LOGO_NHL,
    "national hockey league": LOGO_NHL,
    "boxeo": LOGO_BOX,
    "boxing": LOGO_BOX,
    "box": LOGO_BOX,
    "wbc": LOGO_BOX,
    "wba": LOGO_BOX,
    "ibf": LOGO_BOX,
    "【entity-wbo¦canonical_name=WBO】": LOGO_BOX,
    "pelea boxeo": LOGO_BOX,
    "pelea": LOGO_BOX,
    "【entity-ufc¦canonical_name=UFC】": LOGO_UFC,
    "mma": LOGO_UFC,
    "artes marciales": LOGO_UFC,
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
    "major league soccer": "https://media.api-sports.io/football/leagues/253.png",
    "premier league": "https://media.api-sports.io/football/leagues/39.png",
    "championship": "https://media.api-sports.io/football/leagues/40.png",
    "laliga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga 2": "https://media.api-sports.io/football/leagues/141.png",
    "segunda division": "https://media.api-sports.io/football/leagues/141.png",
    "serie a": "https://media.api-sports.io/football/leagues/135.png",
    "serie b": "https://media.api-sports.io/football/leagues/136.png",
    "bundesliga": "https://media.api-sports.io/football/leagues/78.png",
    "2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "ligue 1": "https://media.api-sports.io/football/leagues/61.png",
    "liga francesa": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "mundial femenino": "https://media.api-sports.io/football/leagues/108.png",
    "mundial femenino 2027": "https://media.api-sports.io/football/leagues/108.png",
    "womens world cup": "https://media.api-sports.io/football/leagues/108.png",
    "copa america": "https://media.api-sports.io/football/leagues/9.png",
    "copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
    "liga ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "【entity-atp¦canonical_name=ATP】": "https://media.api-sports.io/tennis/leagues/1.png",
    "【entity-wta¦canonical_name=WTA】": "https://media.api-sports.io/tennis/leagues/2.png",
    "tenis": "https://media.api-sports.io/tennis/leagues/1.png",
    "formula 1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "【entity-f1¦canonical_name=F1】": "https://media.api-sports.io/formula-1/leagues/1.png",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga(league_parent, league_event, code_event):
    parent_norm = normalizar(league_parent)
    event_norm = normalizar(league_event)
    code_norm = (code_event or "").strip().upper()
    code_norm_limpio = re.sub(r"[^A-Z0-9]", "", code_norm)
    texto_completo = f"{parent_norm} {event_norm} {code_norm_limpio.lower()}"
    if "【entity-nba¦canonical_name=NBA】" in texto_completo or "national basketball association" in texto_completo:
        return LOGO_NBA
    if "boxeo" in texto_completo or "boxing" in texto_completo or code_norm_limpio in ["BOX", "BOXEO", "WBC", "WBA", "IBF", "【entity-WBO¦canonical_name=WBO】"] or " wbc " in f" {texto_completo} " or " wba " in f" {texto_completo} ":
        return LOGO_BOX
    if "【entity-nfl¦canonical_name=NFL】" in texto_completo or "national football league" in texto_completo:
        return LOGO_NFL
    if "【entity-mlb¦canonical_name=MLB】" in texto_completo or "【entity-major league baseball¦canonical_name=Major League Baseball】" in texto_completo:
        return LOGO_MLB
    if "【entity-nhl¦canonical_name=NHL】" in texto_completo or "national hockey league" in texto_completo:
        return LOGO_NHL
    if "ufc" in texto_completo or "mma" in texto_completo:
        return LOGO_UFC
    if code_norm_limpio and code_norm_limpio in CODE_TO_LOGO:
        return CODE_TO_LOGO[code_norm_limpio]
    for nombre, codigo in [(event_norm, code_norm_limpio), (parent_norm, code_norm_limpio)]:
        if nombre and codigo and (nombre, codigo) in LOGOS_POR_LIGA_CODIGO:
            return LOGOS_POR_LIGA_CODIGO[(nombre, codigo)]
    for nombre in [event_norm, parent_norm]:
        if nombre and nombre in LOGOS_LIGAS:
            return LOGOS_LIGAS[nombre]
    mejor_logo = ""
    mejor_score = 0
    for nombre in [event_norm, parent_norm]:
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
                comun = set(nombre.split()) & set(clave.split())
                if comun:
                    score = len(comun) * 5
            if score > mejor_score:
                mejor_score = score
                mejor_logo = logo
    if mejor_score >= 10:
        return mejor_logo
    for (clave_nombre, clave_codigo), logo in LOGOS_POR_LIGA_CODIGO.items():
        if clave_nombre in [event_norm, parent_norm]:
            return logo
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
            league_parent = league.get("name", "Sin liga")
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
                    league_event = event.get("league", "") or event.get("leagueName", "") or event.get("competition", "") or event.get("tournament", "") or ""
                    code_event = event.get("code", "") or event.get("countryCode", "") or event.get("country_code", "") or event.get("leagueCode", "") or event.get("league_code", "") or ""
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

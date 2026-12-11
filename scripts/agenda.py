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

LOGOS_POR_LIGA_CODIGO = {
    ("championship", "ENG"): "https://media.api-sports.io/football/leagues/40.png",
    ("championship", "SCO"): "https://media.api-sports.io/football/leagues/180.png",
    ("championship", "USA"): "https://media.api-sports.io/football/leagues/254.png",
    ("premier league", "ENG"): "https://media.api-sports.io/football/leagues/39.png",
    ("premier league", "SCO"): "https://media.api-sports.io/football/leagues/179.png",
    ("premier league", "ISR"): "https://media.api-sports.io/football/leagues/367.png",
    ("premier league", "EGY"): "https://media.api-sports.io/football/leagues/344.png",
    ("premier league", "KEN"): "https://media.api-sports.io/football/leagues/347.png",
    ("premier league", "GHA"): "https://media.api-sports.io/football/leagues/346.png",
    ("premier league", "WAL"): "https://media.api-sports.io/football/leagues/229.png",
    ("laliga", "ES"): "https://media.api-sports.io/football/leagues/140.png",
    ("la liga", "ES"): "https://media.api-sports.io/football/leagues/140.png",
    ("la liga 2", "ES"): "https://media.api-sports.io/football/leagues/141.png",
    ("segunda division", "ES"): "https://media.api-sports.io/football/leagues/141.png",
    ("serie a", "IT"): "https://media.api-sports.io/football/leagues/135.png",
    ("serie a", "BR"): "https://media.api-sports.io/football/leagues/71.png",
    ("serie b", "IT"): "https://media.api-sports.io/football/leagues/136.png",
    ("serie b", "BR"): "https://media.api-sports.io/football/leagues/72.png",
    ("serie c", "IT"): "https://media.api-sports.io/football/leagues/137.png",
    ("bundesliga", "DE"): "https://media.api-sports.io/football/leagues/78.png",
    ("bundesliga", "AT"): "https://media.api-sports.io/football/leagues/169.png",
    ("2 bundesliga", "DE"): "https://media.api-sports.io/football/leagues/79.png",
    ("ligue 1", "FR"): "https://media.api-sports.io/football/leagues/61.png",
    ("ligue 2", "FR"): "https://media.api-sports.io/football/leagues/62.png",
    ("primeira liga", "PT"): "https://media.api-sports.io/football/leagues/94.png",
    ("segunda liga", "PT"): "https://media.api-sports.io/football/leagues/95.png",
    ("eredivisie", "NL"): "https://media.api-sports.io/football/leagues/88.png",
    ("eerste divisie", "NL"): "https://media.api-sports.io/football/leagues/89.png",
    ("super lig", "TR"): "https://media.api-sports.io/football/leagues/203.png",
    ("liga mx", "MX"): "https://media.api-sports.io/football/leagues/262.png",
    ("liga expansion mx", "MX"): "https://media.api-sports.io/football/leagues/263.png",
    ("liga mx femenil", "MX"): "https://media.api-sports.io/football/leagues/265.png",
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
    ("primera division", "SV"): "https://media.api-sports.io/football/leagues/260.png",
    ("primera division", "GT"): "https://media.api-sports.io/football/leagues/261.png",
    ("primera division", "HN"): "https://media.api-sports.io/football/leagues/263.png",
    ("primera division", "NI"): "https://media.api-sports.io/football/leagues/265.png",
    ("primera division", "PA"): "https://media.api-sports.io/football/leagues/266.png",
    ("primera a", "CO"): "https://media.api-sports.io/football/leagues/239.png",
    ("liga pro", "EC"): "https://media.api-sports.io/football/leagues/289.png",
    ("liga pro", "BE"): "https://media.api-sports.io/football/leagues/144.png",
    ("brasileirao", "BR"): "https://media.api-sports.io/football/leagues/71.png",
    ("copa libertadores", "CONMEBOL"): "https://media.api-sports.io/football/leagues/13.png",
    ("copa sudamericana", "CONMEBOL"): "https://media.api-sports.io/football/leagues/11.png",
    ("champions league", "UEFA"): "https://media.api-sports.io/football/leagues/2.png",
    ("europa league", "UEFA"): "https://media.api-sports.io/football/leagues/3.png",
    ("conference league", "UEFA"): "https://media.api-sports.io/football/leagues/848.png",
    ("euro championship", "UEFA"): "https://media.api-sports.io/football/leagues/4.png",
    ("copa america", "CONMEBOL"): "https://media.api-sports.io/football/leagues/9.png",
    ("gold cup", "CONCACAF"): "https://media.api-sports.io/football/leagues/22.png",
    ("concacaf champions cup", "CONCACAF"): "https://media.api-sports.io/football/leagues/16.png",
    ("world cup", "FIFA"): "https://media.api-sports.io/football/leagues/1.png",
    ("club world cup", "FIFA"): "https://media.api-sports.io/football/leagues/15.png",
    ("saudi pro league", "SA"): "https://media.api-sports.io/football/leagues/307.png",
    ("liga arabia saudita", "SA"): "https://media.api-sports.io/football/leagues/307.png",
    ("liga arabia saudita", "KSA"): "https://media.api-sports.io/football/leagues/307.png",
    ("qatar stars league", "QA"): "https://media.api-sports.io/football/leagues/310.png",
    ("uae pro league", "AE"): "https://media.api-sports.io/football/leagues/311.png",
    ("j1 league", "JP"): "https://media.api-sports.io/football/leagues/313.png",
    ("k league 1", "KR"): "https://media.api-sports.io/football/leagues/314.png",
    ("indian super league", "IN"): "https://media.api-sports.io/football/leagues/315.png",
    ("a league", "AU"): "https://media.api-sports.io/football/leagues/188.png",
    ("a league men", "AU"): "https://media.api-sports.io/football/leagues/188.png",
    ("allsvenskan", "SE"): "https://media.api-sports.io/football/leagues/185.png",
    ("eliteserien", "NO"): "https://media.api-sports.io/football/leagues/188.png",
    ("superliga", "DK"): "https://media.api-sports.io/football/leagues/189.png",
    ("superliga", "GR"): "https://media.api-sports.io/football/leagues/192.png",
    ("superliga", "RS"): "https://media.api-sports.io/football/leagues/224.png",
    ("superliga", "SK"): "https://media.api-sports.io/football/leagues/225.png",
    ("ekstraklasa", "PL"): "https://media.api-sports.io/football/leagues/218.png",
    ("veikkausliiga", "FI"): "https://media.api-sports.io/football/leagues/190.png",
    ("nb i", "HU"): "https://media.api-sports.io/football/leagues/195.png",
    ("urvalsdeild", "IS"): "https://media.api-sports.io/football/leagues/197.png",
    ("hnl", "HR"): "https://media.api-sports.io/football/leagues/171.png",
    ("first league", "BG"): "https://media.api-sports.io/football/leagues/172.png",
    ("first league", "MK"): "https://media.api-sports.io/football/leagues/383.png",
    ("first division", "CY"): "https://media.api-sports.io/football/leagues/173.png",
    ("first division", "IE"): "https://media.api-sports.io/football/leagues/180.png",
    ("first league", "RU"): "https://media.api-sports.io/football/leagues/223.png",
    ("premier league", "RU"): "https://media.api-sports.io/football/leagues/222.png",
    ("premier league", "UA"): "https://media.api-sports.io/football/leagues/227.png",
    ("premier league", "KZ"): "https://media.api-sports.io/football/leagues/369.png",
    ("premier league", "AZ"): "https://media.api-sports.io/football/leagues/354.png",
    ("premier league", "GE"): "https://media.api-sports.io/football/leagues/357.png",
    ("premier league", "AM"): "https://media.api-sports.io/football/leagues/351.png",
    ("premier league", "BY"): "https://media.api-sports.io/football/leagues/352.png",
    ("premier league", "BA"): "https://media.api-sports.io/football/leagues/353.png",
    ("nba", "US"): "https://img.sofascore.com/api/v1/unique-tournament/132/image",
    ("nba", "USA"): "https://img.sofascore.com/api/v1/unique-tournament/132/image",
    ("nfl", "US"): "https://img.sofascore.com/api/v1/unique-tournament/133/image",
    ("nfl", "USA"): "https://img.sofascore.com/api/v1/unique-tournament/133/image",
    ("mlb", "US"): "https://img.sofascore.com/api/v1/unique-tournament/135/image",
    ("nhl", "US"): "https://img.sofascore.com/api/v1/unique-tournament/136/image",
    ("euroleague", "EU"): "https://img.sofascore.com/api/v1/unique-tournament/139/image",
    ("liga acb", "ES"): "https://img.sofascore.com/api/v1/unique-tournament/138/image",
    ("atp", "INT"): "https://img.sofascore.com/api/v1/unique-tournament/1/image",
    ("wta", "INT"): "https://img.sofascore.com/api/v1/unique-tournament/2/image",
}

LOGOS_LIGAS = {
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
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
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "copa america": "https://media.api-sports.io/football/leagues/9.png",
    "copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "concacaf champions cup": "https://media.api-sports.io/football/leagues/16.png",
    "gold cup": "https://media.api-sports.io/football/leagues/22.png",
    "club world cup": "https://media.api-sports.io/football/leagues/15.png",
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
    "qatar stars league": "https://media.api-sports.io/football/leagues/310.png",
    "uae pro league": "https://media.api-sports.io/football/leagues/311.png",
    "j1 league": "https://media.api-sports.io/football/leagues/313.png",
    "k league 1": "https://media.api-sports.io/football/leagues/314.png",
    "indian super league": "https://media.api-sports.io/football/leagues/315.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "nba": "https://img.sofascore.com/api/v1/unique-tournament/132/image",
    "nfl": "https://img.sofascore.com/api/v1/unique-tournament/133/image",
    "mlb": "https://img.sofascore.com/api/v1/unique-tournament/135/image",
    "nhl": "https://img.sofascore.com/api/v1/unique-tournament/136/image",
    "euroleague": "https://img.sofascore.com/api/v1/unique-tournament/139/image",
    "liga acb": "https://img.sofascore.com/api/v1/unique-tournament/138/image",
    "atp": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
    "wta": "https://img.sofascore.com/api/v1/unique-tournament/2/image",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga(league_event, code_event, league_parent):
    candidatos = []
    if league_event:
        candidatos.append((league_event, code_event))
    if league_parent and league_parent != league_event:
        candidatos.append((league_parent, code_event))
    if league_parent:
        candidatos.append((league_parent, ""))
    if league_event:
        candidatos.append((league_event, ""))
    for nombre_raw, codigo_raw in candidatos:
        nombre = normalizar(nombre_raw)
        codigo = (codigo_raw or "").strip().upper()
        if not nombre:
            continue
        if codigo and (nombre, codigo) in LOGOS_POR_LIGA_CODIGO:
            return LOGOS_POR_LIGA_CODIGO[(nombre, codigo)]
        if nombre in LOGOS_LIGAS:
            return LOGOS_LIGAS[nombre]
        for clave, logo in LOGOS_LIGAS.items():
            if clave in nombre or nombre in clave:
                return logo
        for (clave_nombre, clave_codigo), logo in LOGOS_POR_LIGA_CODIGO.items():
            if clave_nombre == nombre:
                return logo
    for nombre_raw, codigo_raw in candidatos:
        nombre = normalizar(nombre_raw)
        tokens = set([t for t in nombre.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup", "super"]])
        for clave, logo in LOGOS_LIGAS.items():
            tokens_clave = set([t for t in clave.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup", "super"]])
            if tokens and tokens_clave and len(tokens & tokens_clave) >= 1:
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
                    league_event = event.get("league", "") or event.get("leagueName", "") or event.get("competition", "") or ""
                    code_event = event.get("code", "") or event.get("countryCode", "") or event.get("country_code", "") or event.get("country", "") or ""
                    if len(code_event) > 4:
                        code_event = ""
                    logo_final = buscar_logo_liga(league_event, code_event, league_parent)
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

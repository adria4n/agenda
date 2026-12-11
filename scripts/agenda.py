#!/usr/bin/env python3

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

# --- LOGOS CHIDOS MANUALES, SIN API ---
# Todos son PNG limpios, fondo transparente, se ven bien en modo oscuro
# Fuente 1: media.api-sports.io - los más limpios
# Fuente 2: img.sofascore.com - los que usan las apps top
# Fuente 3: crests.football-data.org - los oficiales de football-data.org
LOGOS_LIGAS = {
    # México / USA / Latam - api-sports
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
    "major league soccer": "https://media.api-sports.io/football/leagues/253.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "liga profesional argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera nacional": "https://media.api-sports.io/football/leagues/131.png",
    "copa argentina": "https://media.api-sports.io/football/leagues/130.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "serie a brasil": "https://media.api-sports.io/football/leagues/71.png",
    "serie b brasil": "https://media.api-sports.io/football/leagues/72.png",
    "copa do brasil": "https://media.api-sports.io/football/leagues/73.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay": "https://media.api-sports.io/football/leagues/239.png",
    "primera division peru": "https://media.api-sports.io/football/leagues/271.png",
    "liga 1 peru": "https://media.api-sports.io/football/leagues/271.png",
    "primera division chile": "https://media.api-sports.io/football/leagues/281.png",
    "primera division paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "primera division uruguay": "https://media.api-sports.io/football/leagues/275.png",
    "liga pro ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "primera division bolivia": "https://media.api-sports.io/football/leagues/284.png",
    "primera division venezuela": "https://media.api-sports.io/football/leagues/286.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",

    # Europa Top - api-sports + football-data (los más bonitos)
    "premier league": "https://media.api-sports.io/football/leagues/39.png",
    "liga inglesa": "https://media.api-sports.io/football/leagues/39.png",
    "championship": "https://media.api-sports.io/football/leagues/40.png",
    "league one": "https://media.api-sports.io/football/leagues/41.png",
    "fa cup": "https://media.api-sports.io/football/leagues/45.png",
    "efl cup": "https://media.api-sports.io/football/leagues/48.png",
    "carabao cup": "https://media.api-sports.io/football/leagues/48.png",
    "la liga": "https://media.api-sports.io/football/leagues/140.png",
    "liga espanola": "https://media.api-sports.io/football/leagues/140.png",
    "liga española": "https://media.api-sports.io/football/leagues/140.png",
    "segunda division": "https://media.api-sports.io/football/leagues/141.png",
    "la liga 2": "https://media.api-sports.io/football/leagues/141.png",
    "copa del rey": "https://media.api-sports.io/football/leagues/143.png",
    "serie a": "https://media.api-sports.io/football/leagues/135.png",
    "liga italiana": "https://media.api-sports.io/football/leagues/135.png",
    "serie b": "https://media.api-sports.io/football/leagues/136.png",
    "coppa italia": "https://media.api-sports.io/football/leagues/137.png",
    "bundesliga": "https://media.api-sports.io/football/leagues/78.png",
    "liga alemana": "https://media.api-sports.io/football/leagues/78.png",
    "2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
    "ligue 1": "https://media.api-sports.io/football/leagues/61.png",
    "liga francesa": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "coupe de france": "https://media.api-sports.io/football/leagues/66.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "liga portuguesa": "https://media.api-sports.io/football/leagues/94.png",
    "segunda liga": "https://media.api-sports.io/football/leagues/95.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "liga holandesa": "https://media.api-sports.io/football/leagues/88.png",
    "eerste divisie": "https://media.api-sports.io/football/leagues/89.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "liga polaca": "https://media.api-sports.io/football/leagues/218.png",
    "scottish premiership": "https://media.api-sports.io/football/leagues/179.png",
    "super league suiza": "https://media.api-sports.io/football/leagues/207.png",
    "pro league belgica": "https://media.api-sports.io/football/leagues/144.png",
    "allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
    "eliteserien": "https://media.api-sports.io/football/leagues/188.png",
    "superliga dinamarca": "https://media.api-sports.io/football/leagues/189.png",

    # Copas / Internacional - api-sports
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "liga de campeones": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "copa del mundo": "https://media.api-sports.io/football/leagues/1.png",
    "euro championship": "https://media.api-sports.io/football/leagues/4.png",
    "eurocopa": "https://media.api-sports.io/football/leagues/4.png",
    "copa america": "https://media.api-sports.io/football/leagues/9.png",
    "copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "conmebol libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "concacaf champions cup": "https://media.api-sports.io/football/leagues/16.png",
    "concachampions": "https://media.api-sports.io/football/leagues/16.png",
    "gold cup": "https://media.api-sports.io/football/leagues/22.png",
    "copa oro": "https://media.api-sports.io/football/leagues/22.png",
    "club world cup": "https://media.api-sports.io/football/leagues/15.png",
    "mundial de clubes": "https://media.api-sports.io/football/leagues/15.png",
    "africa cup": "https://media.api-sports.io/football/leagues/6.png",
    "asian cup": "https://media.api-sports.io/football/leagues/7.png",
    "afc champions league elite": "https://media.api-sports.io/football/leagues/17.png",
    "caf champions league": "https://media.api-sports.io/football/leagues/12.png",
    "ofc champions league": "https://media.api-sports.io/football/leagues/27.png",

    # Arabia / Asia - api-sports - los que te salen vacíos en tu API
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
    "liga saudi": "https://media.api-sports.io/football/leagues/307.png",
    "qatar stars league": "https://media.api-sports.io/football/leagues/310.png",
    "liga qatar": "https://media.api-sports.io/football/leagues/310.png",
    "uae pro league": "https://media.api-sports.io/football/leagues/311.png",
    "j1 league": "https://media.api-sports.io/football/leagues/313.png",
    "liga japonesa": "https://media.api-sports.io/football/leagues/313.png",
    "k league 1": "https://media.api-sports.io/football/leagues/314.png",
    "indian super league": "https://media.api-sports.io/football/leagues/315.png",

    # Otros deportes - SofaScore, los más chidos para 【entity-NBA¦canonical_name=nba】/【entity-NFL¦canonical_name=nfl】
    "【entity-nba¦canonical_name=nba】": "https://img.sofascore.com/api/v1/unique-tournament/132/image",
    "【entity-nfl¦canonical_name=nfl】": "https://img.sofascore.com/api/v1/unique-tournament/133/image",
    "【entity-mlb¦canonical_name=mlb】": "https://img.sofascore.com/api/v1/unique-tournament/135/image",
    "【entity-nhl¦canonical_name=nhl】": "https://img.sofascore.com/api/v1/unique-tournament/136/image",
    "liga acb": "https://img.sofascore.com/api/v1/unique-tournament/138/image",
    "euroleague": "https://img.sofascore.com/api/v1/unique-tournament/139/image",
    "euroliga": "https://img.sofascore.com/api/v1/unique-tournament/139/image",
    "atp": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
    "wta": "https://img.sofascore.com/api/v1/unique-tournament/2/image",
    "formula 1": "https://media.api-sports.io/football/leagues/1.png",
    "f1": "https://media.api-sports.io/football/leagues/1.png",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga_manual(league_name):
    """Busca logo chido manual por coincidencia, sin API."""
    nombre = normalizar(league_name)
    if not nombre:
        return ""
    # 1. Exacto
    if nombre in LOGOS_LIGAS:
        return LOGOS_LIGAS[nombre]
    # 2. Coincidencia parcial: si el nombre de tu API contiene la clave, o viceversa
    # Ej: "Liga Arabia Saudita" -> contiene "liga arabia saudita" -> sí
    # Ej: "Saudi Pro League Arabia Saudita" -> contiene "saudi pro league" -> sí
    for clave, logo in LOGOS_LIGAS.items():
        if clave in nombre or nombre in clave:
            return logo
    # 3. Por palabras clave: si comparten 2 palabras importantes
    tokens = set([t for t in nombre.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup"]])
    for clave, logo in LOGOS_LIGAS.items():
        tokens_clave = set([t for t in clave.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup"]])
        if tokens and tokens_clave and len(tokens & tokens_clave) >= 1 and len(tokens & tokens_clave) >= min(len(tokens), len(tokens_clave)) - 1:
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
            league_name = league.get("name", "Sin liga")

            # --- SOLO AQUÍ SE APLICA EL DICCIONARIO MANUAL ---
            # Tu API viene así: {"name": "Liga Arabia Saudita", "logo": "", ...}
            # Si logo viene lleno, lo usa tal cual
            # Si logo viene vacío, busca en LOGOS_LIGAS por coincidencia
            # Si no hay coincidencia, usa fallback
            logo_liga = (league.get("logo", "") or "").strip()
            if not logo_liga.startswith("http"):
                logo_liga = ""
            if not logo_liga:
                logo_liga = buscar_logo_liga_manual(league_name)
            if not logo_liga:
                logo_liga = LOGO_DEFAULT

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
                
                # homeLogo y awayLogo NO usan el diccionario, quedan como antes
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
                    
                    base_nombre = f"{league_name} / {title}"
                    if time_str:
                        base_nombre += f" {time_str}"
                    
                    nombre = f"{base_nombre} - {server_name}"
                    
                    item = {
                        "nombre": nombre,
                        "logo": logo_liga,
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

    print(f"\nListo! {len(streams)} streams de hoy.")
    print("Archivo: agenda.json")

    print("\n--- Preview ---")
    for s in streams[:20]:
        print(f"  {s['nombre']} | logo={s['logo']}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3

import json
import urllib.request
import urllib.parse
import re
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

CDMX = ZoneInfo("America/Mexico_City")
LIMA = ZoneInfo("America/Lima")
PATH = "/eventos.json"
VERI = "https://streamveri.xyz"
LOGO_DEFAULT = "https://raw.githubusercontent.com/adria4n/agenda/refs/heads/main/logo.png"

API_KEY = "44217c6c89cfd28d1ce9e4b0f80fb54d"
API_FOOTBALL = "https://v3.football.api-sports.io"

_cache_ligas = {}

# Como tu API dice "Liga Arabia Saudita" y API-Football dice "Saudi Pro League",
# aquí van las coincidencias
ALIAS_LIGAS = {
    "liga arabia saudita": "Saudi Pro League",
    "liga mx": "Liga MX",
    "liga bbva mx": "Liga MX",
    "liga expansion mx": "Liga Expansion MX",
    "la liga": "La Liga",
    "liga española": "La Liga",
    "premier league": "Premier League",
    "liga inglesa": "Premier League",
    "serie a": "Serie A",
    "liga italiana": "Serie A",
    "bundesliga": "Bundesliga",
    "liga alemana": "Bundesliga",
    "ligue 1": "Ligue 1",
    "liga francesa": "Ligue 1",
    "ligue 2": "Ligue 2",
    "primeira liga": "Primeira Liga",
    "liga portuguesa": "Primeira Liga",
    "eredivisie": "Eredivisie",
    "liga holandesa": "Eredivisie",
    "championship": "Championship",
    "champions league": "UEFA Champions League",
    "europa league": "UEFA Europa League",
    "conference league": "UEFA Europa Conference League",
    "brasileirao": "Serie A Brazil",
    "primera division argentina": "Liga Profesional Argentina",
    "primera division": "Primera Division",
    "mls": "【entity-Major League Soccer¦canonical_name=Major League Soccer】",
    "liga pro ecuador": "Liga Pro",
    "primera a colombia": "Primera A",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def api_football_get(path):
    req = urllib.request.Request(
        API_FOOTBALL + path,
        headers={"x-apisports-key": API_KEY}
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def obtener_logo_liga_por_coincidencia(league_name):
    """Solo busca el logo de la LIGA por coincidencia de nombre."""
    if league_name in _cache_ligas:
        return _cache_ligas[league_name]

    nombre_norm = normalizar(league_name)
    # 1. Si tiene alias, usa ese nombre para buscar
    buscar = ALIAS_LIGAS.get(nombre_norm, league_name)

    intentos = []
    intentos.append(buscar)
    # 2. Si el nombre tiene varias palabras, prueba con cada palabra clave
    # Ej: "Liga Arabia Saudita" -> prueba "Arabia Saudita", "Arabia", "Saudita"
    palabras = nombre_norm.split()
    for p in palabras:
        if len(p) > 3 and p not in ["liga", "league", "primera", "segunda", "division"]:
            intentos.append(p)

    for q in intentos:
        try:
            data = api_football_get("/leagues?search=" + urllib.parse.quote(q))
            resp = data.get("response", [])
            for r in resp:
                api_nombre = normalizar(r["league"]["name"])
                # Coincidencia: si alguna palabra del nombre de tu API está en el nombre de API-Football, o viceversa
                # Ej: "arabia saudita" en "saudi pro league" -> no, por eso usamos alias primero
                # Pero para "Liga MX" -> "liga mx" en "liga mx" -> sí
                tokens_tu = set(nombre_norm.split())
                tokens_api = set(api_nombre.split())
                # Si comparten al menos 1 palabra importante, o el alias coincide
                if q.lower() == r["league"]["name"].lower() or tokens_tu & tokens_api:
                    logo = f"https://media.api-sports.io/football/leagues/{r['league']['id']}.png"
                    print(f"  Logo liga encontrado: {league_name} -> {r['league']['name']} -> {logo}")
                    _cache_ligas[league_name] = logo
                    return logo
            # Si el primer intento con alias ya dio 1 resultado, úsalo directo
            if resp and q == buscar:
                league = resp[0]["league"]
                logo = f"https://media.api-sports.io/football/leagues/{league['id']}.png"
                print(f"  Logo liga por alias: {league_name} -> {league['name']} -> {logo}")
                _cache_ligas[league_name] = logo
                return logo
        except Exception as e:
            print(f"  Fallo buscando liga {q}: {e}")

    print(f"  No hay logo en API-Football para: {league_name}, usa fallback")
    _cache_ligas[league_name] = ""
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

def main():
    data = obtener_json()
    hoy = datetime.now(CDMX).date()
    streams = []

    for sport in data.get("sports", []):
        for league in sport.get("leagues", []):
            league_name = league.get("name", "Sin liga")

            # --- SOLO LOGO DE LIGA ---
            # Si viene en la API de streamxhd, lo usa tal cual
            # Si viene vacío "", lo busca en API-Football por coincidencia de nombre
            # Si no hay, usa fallback
            logo_liga = (league.get("logo", "") or "").strip()
            if not logo_liga.startswith("http"):
                logo_liga = ""
            if not logo_liga:
                logo_liga = obtener_logo_liga_por_coincidencia(league_name)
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

                # homeLogo y awayLogo NO se tocan, quedan como vienen
                homelogo = (event.get("homeLogo", "") or "").strip()
                awaylogo = (event.get("awayLogo", "") or "").strip()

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
                        "logo": logo_liga,  # <-- este es el único que se rellena si está vacío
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

if __name__ == "__main__":
    main()

#!/usr/bin/env python3

import json
import urllib.request
import urllib.parse
import re
from datetime import datetime
from zoneinfo import ZoneInfo

CDMX = ZoneInfo("America/Mexico_City")
LIMA = ZoneInfo("America/Lima")
PATH = "/eventos.json"
VERI = "https://streamveri.xyz"
LOGO_DEFAULT = "https://raw.githubusercontent.com/adria4n/agenda/refs/heads/main/logo.png"

# Tu key de API-Football - solo en el servidor
API_KEY = "44217c6c89cfd28d1ce9e4b0f80fb54d"
API_FOOTBALL = "https://v3.football.api-sports.io"

# Cache para no gastar tus 100 requests buscando el mismo equipo 50 veces
_cache_equipos = {}
_cache_ligas = {}

def api_football_get(path):
    req = urllib.request.Request(
        API_FOOTBALL + path,
        headers={"x-apisports-key": API_KEY}
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def obtener_logo_equipo(nombre):
    nombre = (nombre or "").strip()
    if not nombre:
        return ""
    if nombre in _cache_equipos:
        return _cache_equipos[nombre]
    try:
        # Busca equipo por nombre: 【entity-América¦canonical_name=Club América】, 【entity-Chivas¦canonical_name=Chivas】, 【entity-Real Madrid¦canonical_name=Real Madrid】...
        data = api_football_get("/teams?search=" + urllib.parse.quote(nombre))
        resp = data.get("response", [])
        if resp:
            team = resp[0]["team"]
            logo = f"https://media.api-sports.io/football/teams/{team['id']}.png"
            _cache_equipos[nombre] = logo
            print(f"  Logo equipo encontrado: {nombre} -> {logo}")
            return logo
    except Exception as e:
        print(f"  No se pudo buscar logo equipo {nombre}: {e}")
    _cache_equipos[nombre] = ""
    return ""

def obtener_logo_liga(nombre):
    nombre = (nombre or "").strip()
    if not nombre:
        return ""
    if nombre in _cache_ligas:
        return _cache_ligas[nombre]
    try:
        # Busca liga por nombre: Liga MX, LaLiga, Premier League...
        data = api_football_get("/leagues?search=" + urllib.parse.quote(nombre))
        resp = data.get("response", [])
        if resp:
            league = resp[0]["league"]
            logo = f"https://media.api-sports.io/football/leagues/{league['id']}.png"
            _cache_ligas[nombre] = logo
            print(f"  Logo liga encontrado: {nombre} -> {logo}")
            return logo
    except Exception as e:
        print(f"  No se pudo buscar logo liga {nombre}: {e}")
    _cache_ligas[nombre] = ""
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
        return ""
    return valor

def main():
    data = obtener_json()

    hoy = datetime.now(CDMX).date()
    streams = []

    for sport in data.get("sports", []):
        for league in sport.get("leagues", []):
            league_name = league.get("name", "Sin liga")
            # Logo de liga: si viene vacío, lo busca en API-Football
            league_logo_cache = None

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
                
                # --- AQUÍ ESTÁ EL CAMBIO QUE PEDISTE ---
                # Si logo está vacío, lo OBTIENE, no usa fallback
                logo = limpiar_logo(event.get("logo", ""))
                if not logo:
                    if league_logo_cache is None:
                        league_logo_cache = obtener_logo_liga(league_name)
                    logo = league_logo_cache

                homelogo = limpiar_logo(event.get("homeLogo", ""))
                if not homelogo and home:
                    homelogo = obtener_logo_equipo(home)

                awaylogo = limpiar_logo(event.get("awayLogo", ""))
                if not awaylogo and away:
                    awaylogo = obtener_logo_equipo(away)

                # Solo si de plano ni API-Football lo encontró, usa fallback
                if not logo:
                    logo = LOGO_DEFAULT
                if not homelogo:
                    homelogo = logo
                if not awaylogo:
                    awaylogo = logo
                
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
                        "logo": logo,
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

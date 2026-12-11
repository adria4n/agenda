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

LOGOS_LIGAS = {
    "nba": "https://media.api-sports.io/basketball/leagues/12.png",
    "nba regular season": "https://media.api-sports.io/basketball/leagues/12.png",
    "nba playoffs": "https://media.api-sports.io/basketball/leagues/12.png",
    "nba finals": "https://media.api-sports.io/basketball/leagues/12.png",
    "national basketball association": "https://media.api-sports.io/basketball/leagues/12.png",
    "basketball nba": "https://media.api-sports.io/basketball/leagues/12.png",
    "baloncesto nba": "https://media.api-sports.io/basketball/leagues/12.png",
    "wnba": "https://media.api-sports.io/basketball/leagues/13.png",
    "womens nba": "https://media.api-sports.io/basketball/leagues/13.png",
    "nba g league": "https://media.api-sports.io/basketball/leagues/14.png",
    "g league": "https://media.api-sports.io/basketball/leagues/14.png",
    "ncaa basketball": "https://media.api-sports.io/basketball/leagues/36.png",
    "ncaa": "https://media.api-sports.io/basketball/leagues/36.png",
    "euroleague": "https://media.api-sports.io/basketball/leagues/120.png",
    "euroliga": "https://media.api-sports.io/basketball/leagues/120.png",
    "liga acb": "https://media.api-sports.io/basketball/leagues/117.png",
    "acb": "https://media.api-sports.io/basketball/leagues/117.png",
    "liga endesa": "https://media.api-sports.io/basketball/leagues/117.png",
    "nfl": "https://media.api-sports.io/american-football/leagues/1.png",
    "national football league": "https://media.api-sports.io/american-football/leagues/1.png",
    "futbol americano": "https://media.api-sports.io/american-football/leagues/1.png",
    "ncaa football": "https://media.api-sports.io/american-football/leagues/2.png",
    "college football": "https://media.api-sports.io/american-football/leagues/2.png",
    "mlb": "https://media.api-sports.io/baseball/leagues/1.png",
    "major league baseball": "https://media.api-sports.io/baseball/leagues/1.png",
    "beisbol": "https://media.api-sports.io/baseball/leagues/1.png",
    "lmb": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana de beisbol": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana del pacifico": "https://media.api-sports.io/baseball/leagues/3.png",
    "lmp": "https://media.api-sports.io/baseball/leagues/3.png",
    "nhl": "https://media.api-sports.io/hockey/leagues/1.png",
    "national hockey league": "https://media.api-sports.io/hockey/leagues/1.png",
    "hockey": "https://media.api-sports.io/hockey/leagues/1.png",
    "boxeo": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "boxing": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "box": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "wbc": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "wba": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "ibf": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "wbo": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "pelea boxeo": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "pelea": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "boxeo wbc": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "boxeo wba": "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png",
    "ufc": "https://media.api-sports.io/mma/leagues/1.png",
    "mma": "https://media.api-sports.io/mma/leagues/1.png",
    "artes marciales": "https://media.api-sports.io/mma/leagues/1.png",
    "bellator": "https://media.api-sports.io/mma/leagues/1.png",
    "atp": "https://media.api-sports.io/tennis/leagues/1.png",
    "wta": "https://media.api-sports.io/tennis/leagues/2.png",
    "tenis": "https://media.api-sports.io/tennis/leagues/1.png",
    "formula 1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "f1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "motogp": "https://media.api-sports.io/motogp/leagues/1.png",
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva": "https://media.api-sports.io/football/leagues/262.png",
    "primera division mexico": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "liga de expansion": "https://media.api-sports.io/football/leagues/263.png",
    "liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
    "liga femenil": "https://media.api-sports.io/football/leagues/265.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
    "major league soccer": "https://media.api-sports.io/football/leagues/253.png",
    "canada premier league": "https://media.api-sports.io/football/leagues/258.png",
    "cpl": "https://media.api-sports.io/football/leagues/258.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "liga profesional argentina": "https://media.api-sports.io/football/leagues/128.png",
    "liga profesional": "https://media.api-sports.io/football/leagues/128.png",
    "superliga argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera nacional": "https://media.api-sports.io/football/leagues/131.png",
    "copa argentina": "https://media.api-sports.io/football/leagues/130.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "brasil serie a": "https://media.api-sports.io/football/leagues/71.png",
    "serie a brasil": "https://media.api-sports.io/football/leagues/71.png",
    "campeonato brasileiro": "https://media.api-sports.io/football/leagues/71.png",
    "brasileirao serie a": "https://media.api-sports.io/football/leagues/71.png",
    "serie b brasil": "https://media.api-sports.io/football/leagues/72.png",
    "copa do brasil": "https://media.api-sports.io/football/leagues/73.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay dimayor": "https://media.api-sports.io/football/leagues/239.png",
    "categoria primera a": "https://media.api-sports.io/football/leagues/239.png",
    "primera b colombia": "https://media.api-sports.io/football/leagues/240.png",
    "torneo betplay": "https://media.api-sports.io/football/leagues/240.png",
    "primera division chile": "https://media.api-sports.io/football/leagues/281.png",
    "campeonato nacional chile": "https://media.api-sports.io/football/leagues/281.png",
    "primera b chile": "https://media.api-sports.io/football/leagues/282.png",
    "copa chile": "https://media.api-sports.io/football/leagues/568.png",
    "primera division paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "division de honor paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "liga paraguaya": "https://media.api-sports.io/football/leagues/273.png",
    "primera division uruguay": "https://media.api-sports.io/football/leagues/275.png",
    "campeonato uruguayo": "https://media.api-sports.io/football/leagues/275.png",
    "liga uruguaya": "https://media.api-sports.io/football/leagues/275.png",
    "primera division peru": "https://media.api-sports.io/football/leagues/271.png",
    "peru liga 1": "https://media.api-sports.io/football/leagues/271.png",
    "liga 1 peru": "https://media.api-sports.io/football/leagues/271.png",
    "liga 1 max": "https://media.api-sports.io/football/leagues/271.png",
    "liga ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "ecuador liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "serie a ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "primera division bolivia": "https://media.api-sports.io/football/leagues/284.png",
    "division profesional bolivia": "https://media.api-sports.io/football/leagues/284.png",
    "primera division venezuela": "https://media.api-sports.io/football/leagues/286.png",
    "liga futve": "https://media.api-sports.io/football/leagues/286.png",
    "primera division costa rica": "https://media.api-sports.io/football/leagues/255.png",
    "liga promamerica": "https://media.api-sports.io/football/leagues/255.png",
    "liga promerica": "https://media.api-sports.io/football/leagues/255.png",
    "primera division panama": "https://media.api-sports.io/football/leagues/266.png",
    "panama lpf": "https://media.api-sports.io/football/leagues/266.png",
    "lpf panama": "https://media.api-sports.io/football/leagues/266.png",
    "primera division honduras": "https://media.api-sports.io/football/leagues/264.png",
    "liga nacional honduras": "https://media.api-sports.io/football/leagues/264.png",
    "primera division guatemala": "https://media.api-sports.io/football/leagues/261.png",
    "liga nacional guatemala": "https://media.api-sports.io/football/leagues/261.png",
    "primera division el salvador": "https://media.api-sports.io/football/leagues/260.png",
    "primera division nicaragua": "https://media.api-sports.io/football/leagues/267.png",
    "premier league": "https://media.api-sports.io/football/leagues/39.png",
    "english premier league": "https://media.api-sports.io/football/leagues/39.png",
    "epl": "https://media.api-sports.io/football/leagues/39.png",
    "championship": "https://media.api-sports.io/football/leagues/40.png",
    "efl championship": "https://media.api-sports.io/football/leagues/40.png",
    "league one": "https://media.api-sports.io/football/leagues/41.png",
    "fa cup": "https://media.api-sports.io/football/leagues/45.png",
    "carabao cup": "https://media.api-sports.io/football/leagues/48.png",
    "laliga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga": "https://media.api-sports.io/football/leagues/140.png",
    "la liga ea sports": "https://media.api-sports.io/football/leagues/140.png",
    "primera division espana": "https://media.api-sports.io/football/leagues/140.png",
    "la liga 2": "https://media.api-sports.io/football/leagues/141.png",
    "segunda division": "https://media.api-sports.io/football/leagues/141.png",
    "laliga hypermotion": "https://media.api-sports.io/football/leagues/141.png",
    "copa del rey": "https://media.api-sports.io/football/leagues/143.png",
    "serie a": "https://media.api-sports.io/football/leagues/135.png",
    "serie a italia": "https://media.api-sports.io/football/leagues/135.png",
    "serie a tim": "https://media.api-sports.io/football/leagues/135.png",
    "serie b": "https://media.api-sports.io/football/leagues/136.png",
    "coppa italia": "https://media.api-sports.io/football/leagues/137.png",
    "bundesliga": "https://media.api-sports.io/football/leagues/78.png",
    "bundesliga 1": "https://media.api-sports.io/football/leagues/78.png",
    "2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "2. bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
    "ligue 1": "https://media.api-sports.io/football/leagues/61.png",
    "liga francesa": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 1 mcdonalds": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 1 uber eats": "https://media.api-sports.io/football/leagues/61.png",
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "liga portuguesa": "https://media.api-sports.io/football/leagues/94.png",
    "liga portugal": "https://media.api-sports.io/football/leagues/94.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "super liga": "https://media.api-sports.io/football/leagues/203.png",
    "superliga": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "super lig turquia": "https://media.api-sports.io/football/leagues/203.png",
    "super lig turkiye": "https://media.api-sports.io/football/leagues/203.png",
    "trendyol super lig": "https://media.api-sports.io/football/leagues/203.png",
    "turkiye super ligi": "https://media.api-sports.io/football/leagues/203.png",
    "liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "turkish super lig": "https://media.api-sports.io/football/leagues/203.png",
    "1 lig": "https://media.api-sports.io/football/leagues/204.png",
    "1 lig turquia": "https://media.api-sports.io/football/leagues/204.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "scottish premiership": "https://media.api-sports.io/football/leagues/179.png",
    "belgian pro league": "https://media.api-sports.io/football/leagues/144.png",
    "jupiler pro league": "https://media.api-sports.io/football/leagues/144.png",
    "swiss super league": "https://media.api-sports.io/football/leagues/207.png",
    "russian premier league": "https://media.api-sports.io/football/leagues/235.png",
    "greek super league": "https://media.api-sports.io/football/leagues/197.png",
    "super league grecia": "https://media.api-sports.io/football/leagues/197.png",
    "super league suiza": "https://media.api-sports.io/football/leagues/207.png",
    "austria bundesliga": "https://media.api-sports.io/football/leagues/169.png",
    "austria 2 liga": "https://media.api-sports.io/football/leagues/170.png",
    "croatia hnl": "https://media.api-sports.io/football/leagues/171.png",
    "1 hnl": "https://media.api-sports.io/football/leagues/171.png",
    "czech first league": "https://media.api-sports.io/football/leagues/174.png",
    "chance liga": "https://media.api-sports.io/football/leagues/174.png",
    "hungary nb i": "https://media.api-sports.io/football/leagues/195.png",
    "otp bank liga": "https://media.api-sports.io/football/leagues/195.png",
    "romania liga i": "https://media.api-sports.io/football/leagues/220.png",
    "romania liga 1": "https://media.api-sports.io/football/leagues/220.png",
    "superliga romania": "https://media.api-sports.io/football/leagues/220.png",
    "bulgaria first league": "https://media.api-sports.io/football/leagues/172.png",
    "efbet liga": "https://media.api-sports.io/football/leagues/172.png",
    "serbia super liga": "https://media.api-sports.io/football/leagues/224.png",
    "serbia superliga": "https://media.api-sports.io/football/leagues/224.png",
    "slovakia super liga": "https://media.api-sports.io/football/leagues/225.png",
    "slovenia prva liga": "https://media.api-sports.io/football/leagues/226.png",
    "ukraine premier league": "https://media.api-sports.io/football/leagues/227.png",
    "iceland urvalsdeild": "https://media.api-sports.io/football/leagues/197.png",
    "besta deild karla": "https://media.api-sports.io/football/leagues/197.png",
    "wales cymru premier": "https://media.api-sports.io/football/leagues/229.png",
    "ireland premier division": "https://media.api-sports.io/football/leagues/179.png",
    "northern ireland premiership": "https://media.api-sports.io/football/leagues/180.png",
    "denmark superliga": "https://media.api-sports.io/football/leagues/189.png",
    "superliga dinamarca": "https://media.api-sports.io/football/leagues/189.png",
    "sweden allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
    "allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
    "norway eliteserien": "https://media.api-sports.io/football/leagues/188.png",
    "finland veikkausliiga": "https://media.api-sports.io/football/leagues/190.png",
    "veikkausliiga": "https://media.api-sports.io/football/leagues/190.png",
    "belarus premier league": "https://media.api-sports.io/football/leagues/352.png",
    "georgia erovnuli liga": "https://media.api-sports.io/football/leagues/357.png",
    "armenia premier league": "https://media.api-sports.io/football/leagues/351.png",
    "azerbaijan premier league": "https://media.api-sports.io/football/leagues/354.png",
    "kazakhstan premier league": "https://media.api-sports.io/football/leagues/369.png",
    "uzbekistan super league": "https://media.api-sports.io/football/leagues/393.png",
    "cyprus first division": "https://media.api-sports.io/football/leagues/173.png",
    "malta premier league": "https://media.api-sports.io/football/leagues/377.png",
    "luxembourg national division": "https://media.api-sports.io/football/leagues/375.png",
    "lithuania a lyga": "https://media.api-sports.io/football/leagues/374.png",
    "latvia virsliga": "https://media.api-sports.io/football/leagues/372.png",
    "estonia meistriliiga": "https://media.api-sports.io/football/leagues/355.png",
    "albania superliga": "https://media.api-sports.io/football/leagues/327.png",
    "bosnia premier league": "https://media.api-sports.io/football/leagues/353.png",
    "montenegro first league": "https://media.api-sports.io/football/leagues/379.png",
    "moldova super liga": "https://media.api-sports.io/football/leagues/378.png",
    "north macedonia first league": "https://media.api-sports.io/football/leagues/383.png",
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "uefa champions league": "https://media.api-sports.io/football/leagues/2.png",
    "liga de campeones": "https://media.api-sports.io/football/leagues/2.png",
    "ucl": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "uefa europa league": "https://media.api-sports.io/football/leagues/3.png",
    "uel": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "uefa conference league": "https://media.api-sports.io/football/leagues/848.png",
    "uecl": "https://media.api-sports.io/football/leagues/848.png",
    "supercopa de europa": "https://media.api-sports.io/football/leagues/531.png",
    "uefa super cup": "https://media.api-sports.io/football/leagues/531.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "copa del mundo": "https://media.api-sports.io/football/leagues/1.png",
    "mundial": "https://media.api-sports.io/football/leagues/1.png",
    "mundial femenino": "https://media.api-sports.io/football/leagues/108.png",
    "womens world cup": "https://media.api-sports.io/football/leagues/108.png",
    "copa america": "https://media.api-sports.io/football/leagues/9.png",
    "copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "conmebol libertadores": "https://media.api-sports.io/football/leagues/13.png",
    "copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "conmebol sudamericana": "https://media.api-sports.io/football/leagues/11.png",
    "concacaf champions cup": "https://media.api-sports.io/football/leagues/16.png",
    "concacaf champions league": "https://media.api-sports.io/football/leagues/16.png",
    "gold cup": "https://media.api-sports.io/football/leagues/22.png",
    "copa oro": "https://media.api-sports.io/football/leagues/22.png",
    "club world cup": "https://media.api-sports.io/football/leagues/15.png",
    "mundial de clubes": "https://media.api-sports.io/football/leagues/15.png",
    "fifa club world cup": "https://media.api-sports.io/football/leagues/15.png",
    "nations league": "https://media.api-sports.io/football/leagues/5.png",
    "uefa nations league": "https://media.api-sports.io/football/leagues/5.png",
    "eurocopa": "https://media.api-sports.io/football/leagues/4.png",
    "european championship": "https://media.api-sports.io/football/leagues/4.png",
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
    "saudi league": "https://media.api-sports.io/football/leagues/307.png",
    "j league": "https://media.api-sports.io/football/leagues/98.png",
    "j1 league": "https://media.api-sports.io/football/leagues/98.png",
    "k league": "https://media.api-sports.io/football/leagues/292.png",
    "k league 1": "https://media.api-sports.io/football/leagues/292.png",
    "chinese super league": "https://media.api-sports.io/football/leagues/169.png",
    "csl": "https://media.api-sports.io/football/leagues/169.png",
    "indian super league": "https://media.api-sports.io/football/leagues/323.png",
    "isl": "https://media.api-sports.io/football/leagues/323.png",
    "uae pro league": "https://media.api-sports.io/football/leagues/301.png",
    "qatar stars league": "https://media.api-sports.io/football/leagues/305.png",
    "afc champions league": "https://media.api-sports.io/football/leagues/17.png",
    "egyptian premier league": "https://media.api-sports.io/football/leagues/233.png",
    "south african premier division": "https://media.api-sports.io/football/leagues/288.png",
    "caf champions league": "https://media.api-sports.io/football/leagues/12.png",
    "africa cup of nations": "https://media.api-sports.io/football/leagues/6.png",
    "afcon": "https://media.api-sports.io/football/leagues/6.png",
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
    if "nba" in ev or "nba" in parent or code == "nba" or "national basketball" in ev or "national basketball" in parent:
        return "https://media.api-sports.io/basketball/leagues/12.png"
    if "super lig" in ev or "super lig" in parent or "super liga" in ev or "super liga" in parent:
        if "argentina" not in ev and "argentina" not in parent:
            return "https://media.api-sports.io/football/leagues/203.png"
    if "box" in ev or "box" in parent or "boxeo" in ev or "boxeo" in parent or code in ["box", "wbc", "wba", "ibf", "wbo"]:
        return "https://a3.espncdn.com/combiner/i?img=%2Fredesign%2Fassets%2Fimg%2Ficons%2FESPN%2Dicon%2Dboxing.png"
    if "ufc" in ev or "ufc" in parent or code in ["ufc", "mma"]:
        return LOGOS_LIGAS.get("ufc", LOGO_DEFAULT)
    if "nfl" in ev or "nfl" in parent or code == "nfl" or "futbol americano" in ev or "futbol americano" in parent:
        return LOGOS_LIGAS.get("nfl", LOGO_DEFAULT)
    if "mlb" in ev or "mlb" in parent or code == "mlb" or "beisbol" in ev or "beisbol" in parent:
        return LOGOS_LIGAS.get("mlb", LOGO_DEFAULT)
    for nombre in [ev, parent]:
        if nombre and nombre in LOGOS_LIGAS:
            return LOGOS_LIGAS[nombre]
    mejor_logo = ""
    mejor_score = 0
    for nombre in [ev, parent]:
        if not nombre or len(nombre) < 3:
            continue
        if nombre in ["liga", "league", "super liga", "super lig", "primera division", "primera", "division"]:
            continue
        for clave, logo in LOGOS_LIGAS.items():
            score = 0
            if clave == nombre:
                score = 1000
            elif clave in nombre:
                score = len(clave) * 12
            elif nombre in clave:
                score = len(nombre) * 10
            else:
                tn = set(nombre.split())
                tc = set(clave.split())
                comun = tn & tc
                if comun:
                    score = sum(len(w) * 4 for w in comun)
                    if len(comun) >= 2:
                        score += 15
            if score > mejor_score:
                mejor_score = score
                mejor_logo = logo
    if mejor_score >= 20:
        return mejor_logo
    return LOGO_DEFAULT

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

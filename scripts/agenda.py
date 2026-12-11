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
"a league australia": "https://media.api-sports.io/football/leagues/188.png",
"a league men": "https://media.api-sports.io/football/leagues/188.png",
"a league women": "https://media.api-sports.io/football/leagues/189.png",
"acb": "https://img.sofascore.com/api/v1/unique-tournament/138/image",
"afc champions league elite": "https://media.api-sports.io/football/leagues/17.png",
"afc cup": "https://media.api-sports.io/football/leagues/18.png",
"africa cup": "https://media.api-sports.io/football/leagues/6.png",
"africa cup of nations": "https://media.api-sports.io/football/leagues/6.png",
"albania superliga": "https://media.api-sports.io/football/leagues/327.png",
"algeria ligue 1": "https://media.api-sports.io/football/leagues/342.png",
"allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
"american football": "https://img.sofascore.com/api/v1/unique-tournament/133/image",
"argentina primera division": "https://media.api-sports.io/football/leagues/128.png",
"argentina primera nacional": "https://media.api-sports.io/football/leagues/131.png",
"armenia premier league": "https://media.api-sports.io/football/leagues/351.png",
"asian cup": "https://media.api-sports.io/football/leagues/7.png",
"atp": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"atp 250": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"atp 500": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"atp masters 1000": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"australia a league": "https://media.api-sports.io/football/leagues/188.png",
"australia cup": "https://media.api-sports.io/football/leagues/190.png",
"austria bundesliga": "https://media.api-sports.io/football/leagues/169.png",
"austria 2 liga": "https://media.api-sports.io/football/leagues/170.png",
"azerbaijan premier league": "https://media.api-sports.io/football/leagues/354.png",
"bahrain premier league": "https://media.api-sports.io/football/leagues/358.png",
"bangladesh premier league": "https://media.api-sports.io/football/leagues/360.png",
"basketball": "https://img.sofascore.com/api/v1/unique-tournament/132/image",
"belarus premier league": "https://media.api-sports.io/football/leagues/352.png",
"belgium pro league": "https://media.api-sports.io/football/leagues/144.png",
"belgium challenger pro league": "https://media.api-sports.io/football/leagues/145.png",
"belgium cup": "https://media.api-sports.io/football/leagues/146.png",
"bolivia primera division": "https://media.api-sports.io/football/leagues/284.png",
"bosnia premier league": "https://media.api-sports.io/football/leagues/353.png",
"brasileirao": "https://media.api-sports.io/football/leagues/71.png",
"brasil serie a": "https://media.api-sports.io/football/leagues/71.png",
"brasil serie b": "https://media.api-sports.io/football/leagues/72.png",
"brasil serie c": "https://media.api-sports.io/football/leagues/75.png",
"bulgaria first league": "https://media.api-sports.io/football/leagues/172.png",
"bundesliga": "https://media.api-sports.io/football/leagues/78.png",
"bundesliga 2": "https://media.api-sports.io/football/leagues/79.png",
"bundesliga alemana": "https://media.api-sports.io/football/leagues/78.png",
"caf champions league": "https://media.api-sports.io/football/leagues/12.png",
"caf confederation cup": "https://media.api-sports.io/football/leagues/14.png",
"cambodia premier league": "https://media.api-sports.io/football/leagues/361.png",
"cameroon elite one": "https://media.api-sports.io/football/leagues/343.png",
"canada premier league": "https://media.api-sports.io/football/leagues/258.png",
"canadian premier league": "https://media.api-sports.io/football/leagues/258.png",
"champions league": "https://media.api-sports.io/football/leagues/2.png",
"championship": "https://media.api-sports.io/football/leagues/40.png",
"chile primera division": "https://media.api-sports.io/football/leagues/281.png",
"chile primera b": "https://media.api-sports.io/football/leagues/282.png",
"china super league": "https://media.api-sports.io/football/leagues/169.png",
"china league one": "https://media.api-sports.io/football/leagues/170.png",
"colombia primera a": "https://media.api-sports.io/football/leagues/239.png",
"colombia primera b": "https://media.api-sports.io/football/leagues/240.png",
"colombia liga betplay": "https://media.api-sports.io/football/leagues/239.png",
"concacaf champions cup": "https://media.api-sports.io/football/leagues/16.png",
"concacaf gold cup": "https://media.api-sports.io/football/leagues/22.png",
"concacaf nations league": "https://media.api-sports.io/football/leagues/30.png",
"conference league": "https://media.api-sports.io/football/leagues/848.png",
"copa america": "https://media.api-sports.io/football/leagues/9.png",
"copa argentina": "https://media.api-sports.io/football/leagues/130.png",
"copa brasil": "https://media.api-sports.io/football/leagues/73.png",
"copa chile": "https://media.api-sports.io/football/leagues/568.png",
"copa colombia": "https://media.api-sports.io/football/leagues/242.png",
"copa del rey": "https://media.api-sports.io/football/leagues/143.png",
"copa ecuador": "https://media.api-sports.io/football/leagues/569.png",
"copa libertadores": "https://media.api-sports.io/football/leagues/13.png",
"copa mx": "https://media.api-sports.io/football/leagues/264.png",
"copa oro": "https://media.api-sports.io/football/leagues/22.png",
"copa peru": "https://media.api-sports.io/football/leagues/272.png",
"copa sudamericana": "https://media.api-sports.io/football/leagues/11.png",
"costa rica primera division": "https://media.api-sports.io/football/leagues/255.png",
"costa rica liga promamerica": "https://media.api-sports.io/football/leagues/255.png",
"croatia hnl": "https://media.api-sports.io/football/leagues/171.png",
"croatia 1 hnl": "https://media.api-sports.io/football/leagues/171.png",
"cuba primera division": "https://media.api-sports.io/football/leagues/257.png",
"cyprus first division": "https://media.api-sports.io/football/leagues/173.png",
"czech first league": "https://media.api-sports.io/football/leagues/174.png",
"czech cup": "https://media.api-sports.io/football/leagues/175.png",
"denmark superliga": "https://media.api-sports.io/football/leagues/189.png",
"denmark 1st division": "https://media.api-sports.io/football/leagues/190.png",
"denmark superligaen": "https://media.api-sports.io/football/leagues/189.png",
"dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
"dominican republic ldf": "https://media.api-sports.io/football/leagues/259.png",
"ecuador liga pro": "https://media.api-sports.io/football/leagues/289.png",
"ecuador serie b": "https://media.api-sports.io/football/leagues/290.png",
"egypt premier league": "https://media.api-sports.io/football/leagues/344.png",
"el salvador primera division": "https://media.api-sports.io/football/leagues/260.png",
"el salvador liga mayor": "https://media.api-sports.io/football/leagues/260.png",
"england premier league": "https://media.api-sports.io/football/leagues/39.png",
"england championship": "https://media.api-sports.io/football/leagues/40.png",
"england league one": "https://media.api-sports.io/football/leagues/41.png",
"england league two": "https://media.api-sports.io/football/leagues/42.png",
"england fa cup": "https://media.api-sports.io/football/leagues/45.png",
"england efl cup": "https://media.api-sports.io/football/leagues/48.png",
"eredivisie": "https://media.api-sports.io/football/leagues/88.png",
"eredivisie holanda": "https://media.api-sports.io/football/leagues/88.png",
"eerste divisie": "https://media.api-sports.io/football/leagues/89.png",
"estonia meistriliiga": "https://media.api-sports.io/football/leagues/355.png",
"ethiopia premier league": "https://media.api-sports.io/football/leagues/345.png",
"euro championship": "https://media.api-sports.io/football/leagues/4.png",
"eurocopa": "https://media.api-sports.io/football/leagues/4.png",
"euroleague": "https://img.sofascore.com/api/v1/unique-tournament/139/image",
"euroliga": "https://img.sofascore.com/api/v1/unique-tournament/139/image",
"europa league": "https://media.api-sports.io/football/leagues/3.png",
"europa conference league": "https://media.api-sports.io/football/leagues/848.png",
"f1": "https://img.sofascore.com/api/v1/unique-tournament/155/image",
"fa cup": "https://media.api-sports.io/football/leagues/45.png",
"faroe islands premier league": "https://media.api-sports.io/football/leagues/356.png",
"fiji premier league": "https://media.api-sports.io/football/leagues/362.png",
"finland veikkausliiga": "https://media.api-sports.io/football/leagues/190.png",
"finland ykkonen": "https://media.api-sports.io/football/leagues/191.png",
"football": "https://media.api-sports.io/football/leagues/39.png",
"formula 1": "https://img.sofascore.com/api/v1/unique-tournament/155/image",
"france ligue 1": "https://media.api-sports.io/football/leagues/61.png",
"france ligue 2": "https://media.api-sports.io/football/leagues/62.png",
"france national 1": "https://media.api-sports.io/football/leagues/63.png",
"france coupe de france": "https://media.api-sports.io/football/leagues/66.png",
"france ligue 1": "https://media.api-sports.io/football/leagues/61.png",
"georgia erovnuli liga": "https://media.api-sports.io/football/leagues/357.png",
"germany bundesliga": "https://media.api-sports.io/football/leagues/78.png",
"germany 2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
"germany 3 liga": "https://media.api-sports.io/football/leagues/80.png",
"germany dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
"ghana premier league": "https://media.api-sports.io/football/leagues/346.png",
"gibraltar premier division": "https://media.api-sports.io/football/leagues/358.png",
"gold cup": "https://media.api-sports.io/football/leagues/22.png",
"greece super league": "https://media.api-sports.io/football/leagues/192.png",
"greece super league 2": "https://media.api-sports.io/football/leagues/193.png",
"greece cup": "https://media.api-sports.io/football/leagues/194.png",
"guatemala liga nacional": "https://media.api-sports.io/football/leagues/261.png",
"guatemala primera division": "https://media.api-sports.io/football/leagues/261.png",
"haiti ligue haitienne": "https://media.api-sports.io/football/leagues/262.png",
"honduras liga nacional": "https://media.api-sports.io/football/leagues/263.png",
"honduras liga betcris": "https://media.api-sports.io/football/leagues/263.png",
"hong kong premier league": "https://media.api-sports.io/football/leagues/363.png",
"hungary nb i": "https://media.api-sports.io/football/leagues/195.png",
"hungary nb ii": "https://media.api-sports.io/football/leagues/196.png",
"iceland urvalsdeild": "https://media.api-sports.io/football/leagues/197.png",
"iceland 1 deild": "https://media.api-sports.io/football/leagues/198.png",
"india isl": "https://media.api-sports.io/football/leagues/315.png",
"india indian super league": "https://media.api-sports.io/football/leagues/315.png",
"india i league": "https://media.api-sports.io/football/leagues/316.png",
"indonesia liga 1": "https://media.api-sports.io/football/leagues/364.png",
"iran pro league": "https://media.api-sports.io/football/leagues/365.png",
"iraq premier league": "https://media.api-sports.io/football/leagues/366.png",
"ireland premier division": "https://media.api-sports.io/football/leagues/179.png",
"ireland first division": "https://media.api-sports.io/football/leagues/180.png",
"israel premier league": "https://media.api-sports.io/football/leagues/367.png",
"italy serie a": "https://media.api-sports.io/football/leagues/135.png",
"italy serie b": "https://media.api-sports.io/football/leagues/136.png",
"italy serie c": "https://media.api-sports.io/football/leagues/137.png",
"italy coppa italia": "https://media.api-sports.io/football/leagues/137.png",
"j1 league": "https://media.api-sports.io/football/leagues/313.png",
"j2 league": "https://media.api-sports.io/football/leagues/314.png",
"jamaica premier league": "https://media.api-sports.io/football/leagues/264.png",
"japan j1 league": "https://media.api-sports.io/football/leagues/313.png",
"japan j2 league": "https://media.api-sports.io/football/leagues/314.png",
"jordan pro league": "https://media.api-sports.io/football/leagues/368.png",
"k league 1": "https://media.api-sports.io/football/leagues/314.png",
"k league 2": "https://media.api-sports.io/football/leagues/315.png",
"kazakhstan premier league": "https://media.api-sports.io/football/leagues/369.png",
"kenya premier league": "https://media.api-sports.io/football/leagues/347.png",
"korea k league 1": "https://media.api-sports.io/football/leagues/314.png",
"kuwait premier league": "https://media.api-sports.io/football/leagues/370.png",
"kyrgyzstan premier league": "https://media.api-sports.io/football/leagues/371.png",
"la liga": "https://media.api-sports.io/football/leagues/140.png",
"la liga 2": "https://media.api-sports.io/football/leagues/141.png",
"la liga hypermotion": "https://media.api-sports.io/football/leagues/141.png",
"latvia virsliga": "https://media.api-sports.io/football/leagues/372.png",
"lebanon premier league": "https://media.api-sports.io/football/leagues/373.png",
"liga acb": "https://img.sofascore.com/api/v1/unique-tournament/138/image",
"liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
"liga argentina": "https://media.api-sports.io/football/leagues/128.png",
"liga betplay": "https://media.api-sports.io/football/leagues/239.png",
"liga de campeones": "https://media.api-sports.io/football/leagues/2.png",
"liga ecuador": "https://media.api-sports.io/football/leagues/289.png",
"liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
"liga francesa": "https://media.api-sports.io/football/leagues/61.png",
"liga italiana": "https://media.api-sports.io/football/leagues/135.png",
"liga mx": "https://media.api-sports.io/football/leagues/262.png",
"liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
"liga portuguesa": "https://media.api-sports.io/football/leagues/94.png",
"liga pro": "https://media.api-sports.io/football/leagues/289.png",
"liga saudi": "https://media.api-sports.io/football/leagues/307.png",
"ligue 1": "https://media.api-sports.io/football/leagues/61.png",
"ligue 2": "https://media.api-sports.io/football/leagues/62.png",
"lithuania a lyga": "https://media.api-sports.io/football/leagues/374.png",
"luxembourg national division": "https://media.api-sports.io/football/leagues/375.png",
"malaysia super league": "https://media.api-sports.io/football/leagues/376.png",
"malta premier league": "https://media.api-sports.io/football/leagues/377.png",
"mexico liga mx": "https://media.api-sports.io/football/leagues/262.png",
"mexico liga expansion": "https://media.api-sports.io/football/leagues/263.png",
"mlb": "https://img.sofascore.com/api/v1/unique-tournament/135/image",
"mls": "https://media.api-sports.io/football/leagues/253.png",
"moldova super liga": "https://media.api-sports.io/football/leagues/378.png",
"montenegro first league": "https://media.api-sports.io/football/leagues/379.png",
"morocco botola pro": "https://media.api-sports.io/football/leagues/348.png",
"morocco botola 1": "https://media.api-sports.io/football/leagues/348.png",
"motogp": "https://img.sofascore.com/api/v1/unique-tournament/156/image",
"myanmar national league": "https://media.api-sports.io/football/leagues/380.png",
"nba": "https://img.sofascore.com/api/v1/unique-tournament/132/image",
"nba g league": "https://img.sofascore.com/api/v1/unique-tournament/134/image",
"ncaa basketball": "https://img.sofascore.com/api/v1/unique-tournament/140/image",
"ncaa football": "https://img.sofascore.com/api/v1/unique-tournament/141/image",
"nepal a division": "https://media.api-sports.io/football/leagues/381.png",
"netherlands eredivisie": "https://media.api-sports.io/football/leagues/88.png",
"netherlands eerste divisie": "https://media.api-sports.io/football/leagues/89.png",
"new zealand premiership": "https://media.api-sports.io/football/leagues/382.png",
"nfl": "https://img.sofascore.com/api/v1/unique-tournament/133/image",
"nhl": "https://img.sofascore.com/api/v1/unique-tournament/136/image",
"nicaragua primera division": "https://media.api-sports.io/football/leagues/265.png",
"nigeria premier league": "https://media.api-sports.io/football/leagues/349.png",
"north macedonia first league": "https://media.api-sports.io/football/leagues/383.png",
"norway eliteserien": "https://media.api-sports.io/football/leagues/188.png",
"norway obos ligaen": "https://media.api-sports.io/football/leagues/189.png",
"oman professional league": "https://media.api-sports.io/football/leagues/384.png",
"pakistan premier league": "https://media.api-sports.io/football/leagues/385.png",
"palestine west bank league": "https://media.api-sports.io/football/leagues/386.png",
"panama lpf": "https://media.api-sports.io/football/leagues/266.png",
"panama liga panamena": "https://media.api-sports.io/football/leagues/266.png",
"paraguay primera division": "https://media.api-sports.io/football/leagues/273.png",
"peru liga 1": "https://media.api-sports.io/football/leagues/271.png",
"peru liga 2": "https://media.api-sports.io/football/leagues/272.png",
"philippines pfl": "https://media.api-sports.io/football/leagues/387.png",
"poland ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
"poland i liga": "https://media.api-sports.io/football/leagues/219.png",
"portugal primeira liga": "https://media.api-sports.io/football/leagues/94.png",
"portugal segunda liga": "https://media.api-sports.io/football/leagues/95.png",
"portugal taca de portugal": "https://media.api-sports.io/football/leagues/96.png",
"premier league": "https://media.api-sports.io/football/leagues/39.png",
"primera division": "https://media.api-sports.io/football/leagues/128.png",
"primera division chile": "https://media.api-sports.io/football/leagues/281.png",
"primera division paraguay": "https://media.api-sports.io/football/leagues/273.png",
"primera division peru": "https://media.api-sports.io/football/leagues/271.png",
"primera division uruguay": "https://media.api-sports.io/football/leagues/275.png",
"primera division venezuela": "https://media.api-sports.io/football/leagues/286.png",
"primera nacional": "https://media.api-sports.io/football/leagues/131.png",
"qatar stars league": "https://media.api-sports.io/football/leagues/310.png",
"romania liga i": "https://media.api-sports.io/football/leagues/220.png",
"romania liga 1": "https://media.api-sports.io/football/leagues/220.png",
"romania liga ii": "https://media.api-sports.io/football/leagues/221.png",
"russia premier league": "https://media.api-sports.io/football/leagues/222.png",
"russia first league": "https://media.api-sports.io/football/leagues/223.png",
"rwanda premier league": "https://media.api-sports.io/football/leagues/350.png",
"saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
"scotland premiership": "https://media.api-sports.io/football/leagues/179.png",
"scotland championship": "https://media.api-sports.io/football/leagues/180.png",
"senegal ligue 1": "https://media.api-sports.io/football/leagues/351.png",
"serbia super liga": "https://media.api-sports.io/football/leagues/224.png",
"serbia superliga": "https://media.api-sports.io/football/leagues/224.png",
"serie a": "https://media.api-sports.io/football/leagues/135.png",
"serie b": "https://media.api-sports.io/football/leagues/136.png",
"serie c": "https://media.api-sports.io/football/leagues/137.png",
"singapore premier league": "https://media.api-sports.io/football/leagues/388.png",
"slovakia super liga": "https://media.api-sports.io/football/leagues/225.png",
"slovenia prva liga": "https://media.api-sports.io/football/leagues/226.png",
"south africa psl": "https://media.api-sports.io/football/leagues/353.png",
"south africa premier division": "https://media.api-sports.io/football/leagues/353.png",
"spain la liga": "https://media.api-sports.io/football/leagues/140.png",
"spain la liga 2": "https://media.api-sports.io/football/leagues/141.png",
"spain copa del rey": "https://media.api-sports.io/football/leagues/143.png",
"sweden allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
"sweden superettan": "https://media.api-sports.io/football/leagues/186.png",
"switzerland super league": "https://media.api-sports.io/football/leagues/207.png",
"switzerland challenge league": "https://media.api-sports.io/football/leagues/208.png",
"syria premier league": "https://media.api-sports.io/football/leagues/389.png",
"taiwan premier league": "https://media.api-sports.io/football/leagues/390.png",
"tanzania premier league": "https://media.api-sports.io/football/leagues/354.png",
"tenis": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"tennis": "https://img.sofascore.com/api/v1/unique-tournament/1/image",
"thailand league 1": "https://media.api-sports.io/football/leagues/391.png",
"togo championnat national": "https://media.api-sports.io/football/leagues/392.png",
"tunisia ligue 1": "https://media.api-sports.io/football/leagues/355.png",
"turkey super lig": "https://media.api-sports.io/football/leagues/203.png",
"turkey 1 lig": "https://media.api-sports.io/football/leagues/204.png",
"turkey super lig": "https://media.api-sports.io/football/leagues/203.png",
"uae pro league": "https://media.api-sports.io/football/leagues/311.png",
"uganda premier league": "https://media.api-sports.io/football/leagues/356.png",
"ukraine premier league": "https://media.api-sports.io/football/leagues/227.png",
"ukraine first league": "https://media.api-sports.io/football/leagues/228.png",
"uruguay primera division": "https://media.api-sports.io/football/leagues/275.png",
"uruguay segunda division": "https://media.api-sports.io/football/leagues/276.png",
"usa mls": "https://media.api-sports.io/football/leagues/253.png",
"usa usl championship": "https://media.api-sports.io/football/leagues/254.png",
"usa us open cup": "https://media.api-sports.io/football/leagues/255.png",
"uzbekistan super league": "https://media.api-sports.io/football/leagues/393.png",
"venezuela primera division": "https://media.api-sports.io/football/leagues/286.png",
"venezuela segunda division": "https://media.api-sports.io/football/leagues/287.png",
"vietnam v league 1": "https://media.api-sports.io/football/leagues/394.png",
"wales cymru premier": "https://media.api-sports.io/football/leagues/229.png",
"wnba": "https://img.sofascore.com/api/v1/unique-tournament/137/image",
"world cup": "https://media.api-sports.io/football/leagues/1.png",
"wta": "https://img.sofascore.com/api/v1/unique-tournament/2/image",
"yemen league": "https://media.api-sports.io/football/leagues/395.png",
"zambia super league": "https://media.api-sports.io/football/leagues/357.png",
"zimbabwe premier league": "https://media.api-sports.io/football/leagues/358.png",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga_manual(league_name):
    nombre = normalizar(league_name)
    if not nombre:
        return ""
    if nombre in LOGOS_LIGAS:
        return LOGOS_LIGAS[nombre]
    for clave, logo in LOGOS_LIGAS.items():
        if clave in nombre or nombre in clave:
            return logo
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
            league_name = league.get("name", "Sin liga")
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
    print(f"Listo! {len(streams)} streams de hoy.")
    print("Archivo: agenda.json")
    print("--- Preview ---")
    for s in streams[:20]:
        print(f"  {s['nombre']} | logo={s['logo']}")

if __name__ == "__main__":
    main()

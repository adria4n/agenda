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
    "ncaa basketball": "https://media.api-sports.io/basketball/leagues/36.png",
    "ncaa": "https://media.api-sports.io/basketball/leagues/36.png",
    "euroleague": "https://media.api-sports.io/basketball/leagues/120.png",
    "euroliga": "https://media.api-sports.io/basketball/leagues/120.png",
    "eurocup": "https://media.api-sports.io/basketball/leagues/121.png",
    "liga acb": "https://media.api-sports.io/basketball/leagues/117.png",
    "acb": "https://media.api-sports.io/basketball/leagues/117.png",
    "liga nacional de basquet": "https://media.api-sports.io/basketball/leagues/118.png",
    "lnb argentina": "https://media.api-sports.io/basketball/leagues/118.png",
    "nbb brasil": "https://media.api-sports.io/basketball/leagues/119.png",
    "fiba world cup": "https://media.api-sports.io/basketball/leagues/1.png",
    "fiba americas": "https://media.api-sports.io/basketball/leagues/2.png",
    "baloncesto": "https://media.api-sports.io/basketball/leagues/12.png",
    "basketball": "https://media.api-sports.io/basketball/leagues/12.png",
    "nfl": "https://media.api-sports.io/american-football/leagues/1.png",
    "national football league": "https://media.api-sports.io/american-football/leagues/1.png",
    "futbol americano": "https://media.api-sports.io/american-football/leagues/1.png",
    "futbol americano nfl": "https://media.api-sports.io/american-football/leagues/1.png",
    "ncaa football": "https://media.api-sports.io/american-football/leagues/2.png",
    "college football": "https://media.api-sports.io/american-football/leagues/2.png",
    "mlb": "https://media.api-sports.io/baseball/leagues/1.png",
    "major league baseball": "https://media.api-sports.io/baseball/leagues/1.png",
    "beisbol": "https://media.api-sports.io/baseball/leagues/1.png",
    "beisbol mlb": "https://media.api-sports.io/baseball/leagues/1.png",
    "lmb": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana de beisbol": "https://media.api-sports.io/baseball/leagues/2.png",
    "liga mexicana del pacifico": "https://media.api-sports.io/baseball/leagues/3.png",
    "lmp": "https://media.api-sports.io/baseball/leagues/3.png",
    "npb japon": "https://media.api-sports.io/baseball/leagues/4.png",
    "kbo": "https://media.api-sports.io/baseball/leagues/5.png",
    "nhl": "https://media.api-sports.io/hockey/leagues/1.png",
    "national hockey league": "https://media.api-sports.io/hockey/leagues/1.png",
    "hockey": "https://media.api-sports.io/hockey/leagues/1.png",
    "boxeo": "https://media.api-sports.io/boxing/leagues/1.png",
    "boxing": "https://media.api-sports.io/boxing/leagues/1.png",
    "box": "https://media.api-sports.io/boxing/leagues/1.png",
    "wbc": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/WBC_logo.svg/512px-WBC_logo.svg.png",
    "wbc boxeo": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/WBC_logo.svg/512px-WBC_logo.svg.png",
    "wba": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/WBA_logo.png/512px-WBA_logo.png",
    "wba boxeo": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/WBA_logo.png/512px-WBA_logo.png",
    "ibf": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/IBF_logo.svg/512px-IBF_logo.svg.png",
    "【entity-wbo¦canonical_name=WBO】": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/WBO_logo.svg/512px-WBO_logo.svg.png",
    "boxeo wbc": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/WBC_logo.svg/512px-WBC_logo.svg.png",
    "boxeo wba": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/WBA_logo.png/512px-WBA_logo.png",
    "pelea boxeo": "https://media.api-sports.io/boxing/leagues/1.png",
    "【entity-ufc¦canonical_name=UFC】": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/UFC_Logo.svg/512px-UFC_Logo.svg.png",
    "mma": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/UFC_Logo.svg/512px-UFC_Logo.svg.png",
    "artes marciales": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/UFC_Logo.svg/512px-UFC_Logo.svg.png",
    "【entity-atp¦canonical_name=ATP】": "https://media.api-sports.io/tennis/leagues/1.png",
    "【entity-wta¦canonical_name=WTA】": "https://media.api-sports.io/tennis/leagues/2.png",
    "tenis": "https://media.api-sports.io/tennis/leagues/1.png",
    "tennis": "https://media.api-sports.io/tennis/leagues/1.png",
    "grand slam": "https://media.api-sports.io/tennis/leagues/1.png",
    "【entity-australian open¦canonical_name=Australian Open】": "https://media.api-sports.io/tennis/leagues/3.png",
    "【entity-roland garros¦canonical_name=Roland Garros】": "https://media.api-sports.io/tennis/leagues/4.png",
    "【entity-wimbledon¦canonical_name=Wimbledon】": "https://media.api-sports.io/tennis/leagues/5.png",
    "【entity-us open¦canonical_name=US Open】": "https://media.api-sports.io/tennis/leagues/6.png",
    "【entity-formula 1¦canonical_name=Formula 1】": "https://media.api-sports.io/formula-1/leagues/1.png",
    "f1": "https://media.api-sports.io/formula-1/leagues/1.png",
    "【entity-motogp¦canonical_name=MotoGP】": "https://media.api-sports.io/motogp/leagues/1.png",
    "【entity-nascar¦canonical_name=NASCAR】": "https://media.api-sports.io/nascar/leagues/1.png",
    "liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "liga bbva mx": "https://media.api-sports.io/football/leagues/262.png",
    "mexico liga mx": "https://media.api-sports.io/football/leagues/262.png",
    "primera division mexico": "https://media.api-sports.io/football/leagues/262.png",
    "liga expansion mx": "https://media.api-sports.io/football/leagues/263.png",
    "liga mx femenil": "https://media.api-sports.io/football/leagues/265.png",
    "liga femenil mx": "https://media.api-sports.io/football/leagues/265.png",
    "copa mx": "https://media.api-sports.io/football/leagues/264.png",
    "mls": "https://media.api-sports.io/football/leagues/253.png",
    "major league soccer": "https://media.api-sports.io/football/leagues/253.png",
    "usa mls": "https://media.api-sports.io/football/leagues/253.png",
    "usl championship": "https://media.api-sports.io/football/leagues/254.png",
    "【entity-us open¦canonical_name=US Open】 cup": "https://media.api-sports.io/football/leagues/255.png",
    "【entity-us open¦canonical_name=US Open】 cup usa": "https://media.api-sports.io/football/leagues/255.png",
    "canada premier league": "https://media.api-sports.io/football/leagues/258.png",
    "canadian premier league": "https://media.api-sports.io/football/leagues/258.png",
    "liga canada": "https://media.api-sports.io/football/leagues/258.png",
    "primera division argentina": "https://media.api-sports.io/football/leagues/128.png",
    "liga profesional argentina": "https://media.api-sports.io/football/leagues/128.png",
    "argentina primera division": "https://media.api-sports.io/football/leagues/128.png",
    "primera nacional": "https://media.api-sports.io/football/leagues/131.png",
    "primera b nacional": "https://media.api-sports.io/football/leagues/131.png",
    "primera b metropolitana": "https://media.api-sports.io/football/leagues/132.png",
    "copa argentina": "https://media.api-sports.io/football/leagues/130.png",
    "liga argentina": "https://media.api-sports.io/football/leagues/128.png",
    "primera division chile": "https://media.api-sports.io/football/leagues/281.png",
    "chile primera division": "https://media.api-sports.io/football/leagues/281.png",
    "primera b chile": "https://media.api-sports.io/football/leagues/282.png",
    "copa chile": "https://media.api-sports.io/football/leagues/568.png",
    "primera division paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "paraguay primera division": "https://media.api-sports.io/football/leagues/273.png",
    "division de honor paraguay": "https://media.api-sports.io/football/leagues/273.png",
    "division intermedia paraguay": "https://media.api-sports.io/football/leagues/274.png",
    "copa paraguay": "https://media.api-sports.io/football/leagues/275.png",
    "primera division uruguay": "https://media.api-sports.io/football/leagues/275.png",
    "uruguay primera division": "https://media.api-sports.io/football/leagues/275.png",
    "campeonato uruguayo": "https://media.api-sports.io/football/leagues/275.png",
    "segunda division uruguay": "https://media.api-sports.io/football/leagues/276.png",
    "brasileirao": "https://media.api-sports.io/football/leagues/71.png",
    "brasil serie a": "https://media.api-sports.io/football/leagues/71.png",
    "serie a brasil": "https://media.api-sports.io/football/leagues/71.png",
    "brasil serie b": "https://media.api-sports.io/football/leagues/72.png",
    "brasil serie c": "https://media.api-sports.io/football/leagues/75.png",
    "copa do brasil": "https://media.api-sports.io/football/leagues/73.png",
    "campeonato paulista": "https://media.api-sports.io/football/leagues/74.png",
    "campeonato carioca": "https://media.api-sports.io/football/leagues/76.png",
    "primera a colombia": "https://media.api-sports.io/football/leagues/239.png",
    "colombia primera a": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay": "https://media.api-sports.io/football/leagues/239.png",
    "liga betplay dimayor": "https://media.api-sports.io/football/leagues/239.png",
    "primera b colombia": "https://media.api-sports.io/football/leagues/240.png",
    "copa colombia": "https://media.api-sports.io/football/leagues/242.png",
    "primera division peru": "https://media.api-sports.io/football/leagues/271.png",
    "peru liga 1": "https://media.api-sports.io/football/leagues/271.png",
    "liga 1 peru": "https://media.api-sports.io/football/leagues/271.png",
    "liga 2 peru": "https://media.api-sports.io/football/leagues/272.png",
    "copa peru": "https://media.api-sports.io/football/leagues/272.png",
    "liga ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "ecuador liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "serie a ecuador": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro bet593": "https://media.api-sports.io/football/leagues/289.png",
    "liga pro": "https://media.api-sports.io/football/leagues/289.png",
    "serie b ecuador": "https://media.api-sports.io/football/leagues/290.png",
    "copa ecuador": "https://media.api-sports.io/football/leagues/569.png",
    "primera division bolivia": "https://media.api-sports.io/football/leagues/284.png",
    "bolivia primera division": "https://media.api-sports.io/football/leagues/284.png",
    "primera division venezuela": "https://media.api-sports.io/football/leagues/286.png",
    "venezuela primera division": "https://media.api-sports.io/football/leagues/286.png",
    "liga futve": "https://media.api-sports.io/football/leagues/286.png",
    "segunda division venezuela": "https://media.api-sports.io/football/leagues/287.png",
    "primera division costa rica": "https://media.api-sports.io/football/leagues/255.png",
    "costa rica primera division": "https://media.api-sports.io/football/leagues/255.png",
    "liga promamerica": "https://media.api-sports.io/football/leagues/255.png",
    "liga nacional costa rica": "https://media.api-sports.io/football/leagues/255.png",
    "primera division panama": "https://media.api-sports.io/football/leagues/266.png",
    "panama lpf": "https://media.api-sports.io/football/leagues/266.png",
    "liga panamena": "https://media.api-sports.io/football/leagues/266.png",
    "primera division honduras": "https://media.api-sports.io/football/leagues/263.png",
    "honduras liga nacional": "https://media.api-sports.io/football/leagues/263.png",
    "liga betcris honduras": "https://media.api-sports.io/football/leagues/263.png",
    "primera division guatemala": "https://media.api-sports.io/football/leagues/261.png",
    "guatemala liga nacional": "https://media.api-sports.io/football/leagues/261.png",
    "liga guate": "https://media.api-sports.io/football/leagues/261.png",
    "primera division el salvador": "https://media.api-sports.io/football/leagues/260.png",
    "el salvador liga mayor": "https://media.api-sports.io/football/leagues/260.png",
    "primera division nicaragua": "https://media.api-sports.io/football/leagues/265.png",
    "nicaragua primera division": "https://media.api-sports.io/football/leagues/265.png",
    "ldf dominicana": "https://media.api-sports.io/football/leagues/259.png",
    "republica dominicana ldf": "https://media.api-sports.io/football/leagues/259.png",
    "cuba primera division": "https://media.api-sports.io/football/leagues/257.png",
    "haiti ligue haitienne": "https://media.api-sports.io/football/leagues/262.png",
    "jamaica premier league": "https://media.api-sports.io/football/leagues/264.png",
    "jamaica national premier league": "https://media.api-sports.io/football/leagues/264.png",
    "trinidad and tobago pro league": "https://media.api-sports.io/football/leagues/267.png",
    "premier league": "https://crests.football-data.org/PL.png",
    "premier league inglaterra": "https://crests.football-data.org/PL.png",
    "championship": "https://media.api-sports.io/football/leagues/40.png",
    "league one": "https://media.api-sports.io/football/leagues/41.png",
    "league two": "https://media.api-sports.io/football/leagues/42.png",
    "fa cup": "https://media.api-sports.io/football/leagues/45.png",
    "efl cup": "https://media.api-sports.io/football/leagues/48.png",
    "carabao cup": "https://media.api-sports.io/football/leagues/48.png",
    "laliga": "https://crests.football-data.org/PD.png",
    "la liga": "https://crests.football-data.org/PD.png",
    "la liga ea sports": "https://crests.football-data.org/PD.png",
    "la liga 2": "https://media.api-sports.io/football/leagues/141.png",
    "la liga hypermotion": "https://media.api-sports.io/football/leagues/141.png",
    "segunda division": "https://media.api-sports.io/football/leagues/141.png",
    "copa del rey": "https://media.api-sports.io/football/leagues/143.png",
    "serie a": "https://crests.football-data.org/SA.png",
    "serie a italia": "https://crests.football-data.org/SA.png",
    "serie b": "https://media.api-sports.io/football/leagues/136.png",
    "serie c": "https://media.api-sports.io/football/leagues/137.png",
    "coppa italia": "https://media.api-sports.io/football/leagues/137.png",
    "bundesliga": "https://crests.football-data.org/BL1.png",
    "bundesliga alemana": "https://crests.football-data.org/BL1.png",
    "2 bundesliga": "https://media.api-sports.io/football/leagues/79.png",
    "3 liga alemana": "https://media.api-sports.io/football/leagues/80.png",
    "dfb pokal": "https://media.api-sports.io/football/leagues/81.png",
    "ligue 1": "https://crests.football-data.org/FL1.png",
    "liga francesa": "https://crests.football-data.org/FL1.png",
    "ligue 1 mcdonalds": "https://crests.football-data.org/FL1.png",
    "ligue 2": "https://media.api-sports.io/football/leagues/62.png",
    "coupe de france": "https://media.api-sports.io/football/leagues/66.png",
    "primeira liga": "https://media.api-sports.io/football/leagues/94.png",
    "liga portuguesa": "https://media.api-sports.io/football/leagues/94.png",
    "liga portugal": "https://media.api-sports.io/football/leagues/94.png",
    "segunda liga": "https://media.api-sports.io/football/leagues/95.png",
    "taca de portugal": "https://media.api-sports.io/football/leagues/96.png",
    "eredivisie": "https://media.api-sports.io/football/leagues/88.png",
    "liga holandesa": "https://media.api-sports.io/football/leagues/88.png",
    "eerste divisie": "https://media.api-sports.io/football/leagues/89.png",
    "knvb beker": "https://media.api-sports.io/football/leagues/90.png",
    "super lig": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "super liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "liga turca": "https://media.api-sports.io/football/leagues/203.png",
    "liga turquia": "https://media.api-sports.io/football/leagues/203.png",
    "turkish super lig": "https://media.api-sports.io/football/leagues/203.png",
    "1 lig turquia": "https://media.api-sports.io/football/leagues/204.png",
    "ekstraklasa": "https://media.api-sports.io/football/leagues/218.png",
    "liga polaca": "https://media.api-sports.io/football/leagues/218.png",
    "i liga polonia": "https://media.api-sports.io/football/leagues/219.png",
    "scottish premiership": "https://media.api-sports.io/football/leagues/179.png",
    "super league suiza": "https://media.api-sports.io/football/leagues/207.png",
    "challenge league suiza": "https://media.api-sports.io/football/leagues/208.png",
    "pro league belgica": "https://media.api-sports.io/football/leagues/144.png",
    "challenger pro league": "https://media.api-sports.io/football/leagues/145.png",
    "allsvenskan": "https://media.api-sports.io/football/leagues/185.png",
    "superettan suecia": "https://media.api-sports.io/football/leagues/186.png",
    "eliteserien": "https://media.api-sports.io/football/leagues/188.png",
    "superliga dinamarca": "https://media.api-sports.io/football/leagues/189.png",
    "veikkausliiga": "https://media.api-sports.io/football/leagues/190.png",
    "austria bundesliga": "https://media.api-sports.io/football/leagues/169.png",
    "austria 2 liga": "https://media.api-sports.io/football/leagues/170.png",
    "greece super league": "https://media.api-sports.io/football/leagues/192.png",
    "super league grecia": "https://media.api-sports.io/football/leagues/192.png",
    "croatia hnl": "https://media.api-sports.io/football/leagues/171.png",
    "1 hnl": "https://media.api-sports.io/football/leagues/171.png",
    "czech first league": "https://media.api-sports.io/football/leagues/174.png",
    "hungary nb i": "https://media.api-sports.io/football/leagues/195.png",
    "romania liga i": "https://media.api-sports.io/football/leagues/220.png",
    "romania liga 1": "https://media.api-sports.io/football/leagues/220.png",
    "bulgaria first league": "https://media.api-sports.io/football/leagues/172.png",
    "serbia super liga": "https://media.api-sports.io/football/leagues/224.png",
    "slovakia super liga": "https://media.api-sports.io/football/leagues/225.png",
    "slovenia prva liga": "https://media.api-sports.io/football/leagues/226.png",
    "ukraine premier league": "https://media.api-sports.io/football/leagues/227.png",
    "russia premier league": "https://media.api-sports.io/football/leagues/222.png",
    "iceland urvalsdeild": "https://media.api-sports.io/football/leagues/197.png",
    "wales cymru premier": "https://media.api-sports.io/football/leagues/229.png",
    "ireland premier division": "https://media.api-sports.io/football/leagues/179.png",
    "northern ireland premiership": "https://media.api-sports.io/football/leagues/180.png",
    "champions league": "https://media.api-sports.io/football/leagues/2.png",
    "liga de campeones": "https://media.api-sports.io/football/leagues/2.png",
    "uefa champions league": "https://media.api-sports.io/football/leagues/2.png",
    "europa league": "https://media.api-sports.io/football/leagues/3.png",
    "uefa europa league": "https://media.api-sports.io/football/leagues/3.png",
    "conference league": "https://media.api-sports.io/football/leagues/848.png",
    "uefa conference league": "https://media.api-sports.io/football/leagues/848.png",
    "world cup": "https://media.api-sports.io/football/leagues/1.png",
    "copa del mundo": "https://media.api-sports.io/football/leagues/1.png",
    "mundial 2026": "https://media.api-sports.io/football/leagues/1.png",
    "mundial femenino": "https://media.api-sports.io/football/leagues/108.png",
    "mundial femenino 2027": "https://media.api-sports.io/football/leagues/108.png",
    "womens world cup": "https://media.api-sports.io/football/leagues/108.png",
    "women world cup": "https://media.api-sports.io/football/leagues/108.png",
    "fifa womens world cup": "https://media.api-sports.io/football/leagues/108.png",
    "fifa womens world cup 2027": "https://media.api-sports.io/football/leagues/108.png",
    "copa mundial femenina": "https://media.api-sports.io/football/leagues/108.png",
    "copa mundial femenina 2027": "https://media.api-sports.io/football/leagues/108.png",
    "euro championship": "https://media.api-sports.io/football/leagues/4.png",
    "eurocopa": "https://media.api-sports.io/football/leagues/4.png",
    "euro femenina": "https://media.api-sports.io/football/leagues/109.png",
    "womens euro": "https://media.api-sports.io/football/leagues/109.png",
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
    "liga arabia saudita": "https://media.api-sports.io/football/leagues/307.png",
    "saudi pro league": "https://media.api-sports.io/football/leagues/307.png",
    "liga saudi": "https://media.api-sports.io/football/leagues/307.png",
    "qatar stars league": "https://media.api-sports.io/football/leagues/310.png",
    "uae pro league": "https://media.api-sports.io/football/leagues/311.png",
    "j1 league": "https://media.api-sports.io/football/leagues/313.png",
    "japan j1 league": "https://media.api-sports.io/football/leagues/313.png",
    "k league 1": "https://media.api-sports.io/football/leagues/314.png",
    "korea k league 1": "https://media.api-sports.io/football/leagues/314.png",
    "indian super league": "https://media.api-sports.io/football/leagues/315.png",
    "china super league": "https://media.api-sports.io/football/leagues/169.png",
    "a league": "https://media.api-sports.io/football/leagues/188.png",
    "australia a league": "https://media.api-sports.io/football/leagues/188.png",
    "egypt premier league": "https://media.api-sports.io/football/leagues/344.png",
    "morocco botola pro": "https://media.api-sports.io/football/leagues/348.png",
    "tunisia ligue 1": "https://media.api-sports.io/football/leagues/355.png",
    "algeria ligue 1": "https://media.api-sports.io/football/leagues/342.png",
    "nigeria premier league": "https://media.api-sports.io/football/leagues/349.png",
    "ghana premier league": "https://media.api-sports.io/football/leagues/346.png",
    "kenya premier league": "https://media.api-sports.io/football/leagues/347.png",
    "south africa psl": "https://media.api-sports.io/football/leagues/353.png",
    "south africa premier division": "https://media.api-sports.io/football/leagues/353.png",
}

def normalizar(s):
    s = (s or "").lower().strip()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def buscar_logo_liga(league_event, league_parent):
    candidatos = []
    if league_event:
        candidatos.append(league_event)
    if league_parent and league_parent != league_event:
        candidatos.append(league_parent)
    for nombre_raw in candidatos:
        nombre = normalizar(nombre_raw)
        if not nombre:
            continue
        if nombre in LOGOS_LIGAS:
            return LOGOS_LIGAS[nombre]
        for clave, logo in LOGOS_LIGAS.items():
            if clave in nombre or nombre in clave:
                return logo
    for nombre_raw in candidatos:
        nombre = normalizar(nombre_raw)
        tokens = set([t for t in nombre.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup", "super", "mundial", "femenino", "femenina", "2027", "2026"]])
        for clave, logo in LOGOS_LIGAS.items():
            tokens_clave = set([t for t in clave.split() if t not in ["liga", "league", "division", "primera", "segunda", "copa", "cup", "super", "mundial", "femenino", "femenina", "2027", "2026"]])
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
                    logo_final = buscar_logo_liga(league_event, league_parent)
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

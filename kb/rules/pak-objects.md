# Pak128 vehicle objects (the owner's custom Czech pak)

Every vehicle on a fleet sheet maps to an object in the owner's custom pak (`~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128`,
built objects readable under `build/VZ-<City>-<mode>/`). Owner, 28 Sep 2026: "Ask the pak128 custom set which trams it has from each
city and show me clearly which."

## Naming
- `VZ-<Operator/City>-<type>-<livery>-<core>`, e.g. `VZ-DPBrno-EVO2-dpmbbilocervena-EVO2`.
- **Pak core** = last segment after the prefix (`EVO2`; a pair → `T6A5 + T6A5b`). Multi-section trams: first core only.
- Append the livery to the core only where the pak has more than one livery object for that type.
- Meaningless core (e.g. `A`) → show the family name instead.
- Stand-ins (nearest or other-city object) are written `≈ core`, with the reason once in the pak table.
- Prague: DPP cars `VZ-DPPraha-…`; every other operator shares `VZ-Praha-…` (no operator in the name); ferries `VZ-Praha-water`.
  PID suburban/regional contracts (lines 300+ run by other operators) are `VZ-PID-…` in `VZ-PID-bus` (66 objects on 30 Oct;
  tokens differ: `Setra_S_515_LE`, `SOR_ICN_10_5`). Regional PID lines use the `VZ-Praha-bus` and `VZ-DPPraha-bus` objects as they are; `VZ-PID-bus` holds only the type ×
  livery combinations those two lack (fleet desk, 2 Nov 2026, after the PID regional sheets asked for 20 types that already existed
  there). Look a type up in all three packs (DPP's own buses in `VZ-DPPraha` first) before requesting it (fleet desk, 30 Oct: all
  five "missing" objects already existed in `VZ-PID-bus`). `name=` is `<basename>-<vehicle id>`, articulated `-A` + `-B`.
  Non-DPP lines must be exactly as good as DPP ones — never DPP or other-city stand-ins. Advert wraps → the type's normal livery.
- Neighbouring regions' own paints (owner via the fleet desk, 2 Nov 2026): `VZ-DUK-bus` (Ústecký kraj: DSÚK, Platil…), `VZ-IDOL-bus`
  (Liberecký: ČSAD Liberec, BusLine LK, ČSAD Česká Lípa…), `VZ-JIKORD-bus` (Jihočeský: ČSAD AUTOBUSY České Budějovice…), as
  `VZ-ODIS` / `VZ-IREDO`; `VZ-<agency>-<Type>-<livery>`. A plain white bus uses the existing white object (IREDO / DPPraha).
- Jihomoravský kraj (pakset session, 22 Dec 2026): `VZ-IDSJMK-bus` (IDS JMK scheme `idsjmk` and the operators' own paints), `VZ-MHDZnojmo-bus`, `VZ-MHDVyskov-bus`; SOR CN 12 and
  Crossway LE City 12M in the IDS JMK scheme stay in `VZ-Brno-bus`. Coaches sit in the pak of their operator's kraj (`VZ-IDSOK` Olomoucký, `VZ-IDZK` Zlínský, `VZ-RegioJet`).
  Plain white: IREDO `bilapk` before IREDO `bila` (that one carries the kraj sticker). Per-kraj pages read `kraj/data/pak_<KRAJ>.json` ("type|paint" → object, or
  [object to come, nearest until then]) first. All of it is installed (22 Dec 2026), the coaches too; the pages check the game's own pak files and write "drawn, not installed yet"
  by themselves where one is missing. Stations of the kraj: `VZ-StationsBrno-rail` / `-road` / `-tram`, `VZ-StationsJMK-rail` / `-road`.
- **Jihočeský kraj** (installed 28 and 29 Dec 2026): `VZ-DPCeskeBudejovice-<type>-dpmcbcervena` (trolleybuses and buses of the city; also for its white vehicles and adverts), `VZ-JIKORD-<type>-busem` (ČSAD AUTOBUSY České Budějovice, big lettering on both sides: Crossway LINE 10,8M, 12M and 13M, LE LINE 10,8M and 12M, Dekstra LE 37),
  `VZ-JIKORD-<type>-gwbus` (GW BUS, white with a blue skirt; the MANs without the red letters), `VZ-JIKORD-<type>-ideska` (the green of the kraj: every bus bought since the end of 2025), `VZ-MHDTabor-<type>-comettbila`, `VZ-MHDStrakonice-Lions_City_12C-bila`, `VZ-MHDPisek-<type>-pisekzluta`, `VZ-MHDJindrichuvHradec-<type>-jhmodrozluta`. The buses of 2022 are plain white: IREDO.
  Map: `kraj/data/pak_JHC.json`; how the lettering stands: `registers/JHC/2026-12-28/lettering.md`. No object: SOR C 10,5 with the lettering (no picture).
- **Liberecký kraj** (installed 28 Dec 2026): `VZ-DPLiberec-<type>-dpmljzelenobila` (trams T3R_PV, T3R_PLF, T3M_04, T3R_SLF, which all couple; buses Urbanway_12M_CNG, Urbanway_12M, Citelis_12M, SOR_NS_12, SOR_NSG_12, SOR_NSG_18, Urbino_18_IV_CNG);
  regional `VZ-IDOL-…-idol` (white with the red IDOL lettering), else the plain white body of another region; `VZ-MHDCeskaLipa-Citibus-bila`, `VZ-MHDJablonec-Sprinter_519_BusDesign-bila`; ČD 841.3 `libereckykraj` for L6, L61, L62. Same type and same paint = one object for every operator
  (the Conectos from Třebíč in Česká Lípa: `VZ-IREDO-Conecto_LF-bilacervenypruh`). Stops: `VZ-StationsLBK-road` (Stop-IDOL-…, Stop-DPMLJ-…, Stop-Jablonec, Stop-CeskaLipa) and `VZ-StationsLBK-tram` (Tram-Street, -Island, -Own, each with a shelter form). Table: `python3 -I registers/LBK/pak_map.py --table`.
- **Brno, city stops** (in both saves since 28 Dec 2026): `Tram-Brno-<ground>-<kind>` and `Stop-DPMB-<kind>`, ground `Track`, `Street` or `StreetRail` (tracks in a road take the kerb), kind `Post` or a shelter, `-LED` = departure board on the
  head tile only, `-L` = platform north or west of the track, `-P` = south or east, `-BS` = both kerbs. Stops with an object of their own: Mendlovo (tram and road), Pisarky, ModriceSmycka, Zeleznicni, Tylova, Babicka, StefanikovaCtvrt, CertovaRokle,
  Vystaviste (no side in the name), StranskaSkala, NemocniceBohunice; below ground on railway tiles `Rail-Jirova`, `Rail-ZapadniBrana`. Which object stands where: `pipeline/registers/JMK/stop_map_brno.py` and `stop_map_brno_2.py`.
- **Královéhradecký kraj, stations** (installed 22 Dec 2026): `VZ-StationsHKK-rail` (platforms `Rail-<town>` and `-Open`, buildings `Building-<town>-…`) and `VZ-StationsHKK-road` (Terminál HD, Hlavní nádraží, Trutnov, Jaroměř, Nová Paka, Svoboda); names in `registers/HKK/hkk_names.tsv`. Which object belongs to which station and stop:
  `registers/HKK/stations.py`, `stations_rail.py`, `station_places.json`. Vehicles: `kraj/data/pak_HKK.json`; counts per operator and type stand at the top of the pakset's `family.yaml` files and are a source when no register can be read.
- **Kraj Vysočina, stations and ordinary stops** (first part installed 28 Dec 2026): `VZ-StationsVYS-rail` (`Rail-BlueButterfly`, `-Open`, `-Low`, `-Low-Open` for Havlíčkův Brod, Žďár and Jihlava; `Rail-Trebic`, `Rail-JihlavaMesto`; `Building-RedAttic-<town>`, and in pieces from left to right seen from the street `Building-JihlavaMesto-Letters, -Middle, -Canopy`, `-HavlickuvBrod-Left, -Glass, -Right`, `-Jihlava-End, -Middle, -End`, `-Svetla-Left, -Right`, `-Zdar-Wing, -Hall, -Wing`, `-Trebic-Wing, -Block, -Wing`, `-NoveMesto`; the second half of the list since 28 Dec 2026, among them `Rail-Pribyslav` (one slope over the whole island: the second track on the far side of the first), `Building-Pelhrimov-Block, -Hall`, `-Ledec`, `-VelkeMezirici-Hall, -Canopy, -Block`; closed village hut `Stop-VDV-Gabled`; roofed stairs `VZ-Stations-Platform-Ribbed-StairsStone`)
  and `VZ-StationsVYS-road` (`Stop-VDV-<kind>`, the kinds of the IREDO set and Tiled; town posts `Stop-Jihlava-…`, `Stop-Trebic-…`; bus stations `Bus-<town>` with -L and -P only; Jihlava: `VZ-BusStations-Jihlava-Stands, -StandWait, -Island`). When more is installed run `registers/VYS/stations_build.py` (pages) and `registers/VYS/stop_map.py` (list for the session Save).
- **Pardubický kraj, stations and ordinary stops** (installed 22 Dec 2026): `VZ-StationsPAK-rail` (platforms `Rail-<town>` and `-Open`, buildings in pieces `Building-<town>-…`) and `VZ-StationsPAK-road`. Ordinary stops: `Stop-DPMP-Shelter` and
  `Stop-DPMP-Sign` (-L, -P, -BS) replace `SedaMHD_ModernShelter` and `SedaMHD_Plain` in Pardubice; `Stop-DPMP-Panel`, `Stop-DPMP-Pillar`, `Stop-TridaMiru-Shelter` / `-Sign`, `Stop-CeskaTrebova-Shelter`, `Stop-Chrudim-Sign` (also Jevíčko). Bus stations
  `Bus-<town>`: Pardubice TerminalA / TerminalB / Univerzita, Chrudim, Chrudim-Terminal, Hlinsko, HermanuvMestec, Litomysl, Policka, Svitavy, CeskaTrebova. -L = far kerb (north or west), -P = near one, -BS = both. The pages name them under "Stations and stops"
  (`registers/PAK/station_objects.json`); the research is in `registers/PAK/2026-12-22/stations.md` and `stops_town.md`. The village stops are one shared set for the Královéhradecký and
  Pardubický kraj, `VZ-StationsIREDO-road`: `Stop-<KHK or PAK>-<kind>-<L, P or BS>`, kinds Sign-Verge, Sign-Paving, Masonry, NamePlate, Glass, Timber, Curved, Arched, Tilted, Leaning, Plastered (here -BS = shelter on the far kerb, only the sign on the near one);
  `Stop-DPMHK-Sign` / `-Shelter` for Hradec, `Stop-Old-Hoop` / `-Old-Arch` for older years. Which kind stands where: `registers/HKK/2026-12-22/stations_regular_bus.md`; railway: `stations_regular_rail.md`.
  **Ordinary railway stations** (every kraj): `VZ-Stations-rail`, `VZ-Stations-Platform-<Ribbed, Console or Low>-<Open or shelter>` and `VZ-Stations-House-<shape>-<colour>`, 53 objects; the two kraje's stops, one by one, are in `stations_regular_rail.md`.
- Zlínský kraj (pakset session, 22 Dec 2026): `VZ-DSZO-trolleybus` and `VZ-DSZO-bus` (Zlín), `VZ-IDZK-bus` (the regional operators' own paints, coaches too), `VZ-MHDVsetin`, `VZ-MHDValasskeMezirici`, `VZ-MHDUherskeHradiste`, `VZ-MHDKromeriz`; plain white uses the IREDO and ODIS objects.
  Map: `registers/ZLK/pak_map.py` (an object still to come is named with the nearest one, and swaps itself in once it is installed). Stations: `VZ-StationsZLK-rail` (38) and `-road` (14), named on the five pages under Station objects.
- Olomoucký kraj (pakset session, 22 Dec 2026): `VZ-IDSOK-bus` (the operators' own paints, coaches too), `VZ-MHDZabreh-bus`, `VZ-MHDHranice-bus`; plain white uses the IREDO objects. Map: `kraj/data/pak_OLK.json`. Stations: `VZ-StationsOLK-rail` / `-road` / `-tram`
  (Olomouc, Přerov, Hranice na Moravě, Šumperk, Hanušovice, Zábřeh, Prostějov, Mohelnice, Štěpánov, Grygov).
- ODIS: regional buses `VZ-ODIS-bus` (livery by real paint: 3ČSAD → `3csadbilozelena`, white → `bilazelenykruh`, Transdev
  `transdev`, Z-Group `bila`…); town lines `VZ-MHD<Town>` for the town's own paint (a town-line bus in PID paint uses the PID object; fleet desk, 2 Nov 2026) (Havířov, Karviná, Orlová, Krnov, Nový Jičín, Třinec…).
- Trolleybuses `VZ-<City>-trolleybus` (waytype road, electric engine — wire is information only). Battery/diesel-generator variants
  exist where the real car has auxiliary drive (Opava 32Tr_battery 314–323, 26TrDG 305–306).
- Trams: Praha/Brno/Ostrava trams are VZ objects only (native pak trams uninstalled 28 Sep).

## Who to ask
- **New or missing objects (art): the art session** (announced 23 Nov 2026 as `simutrans-122-0-c1`; find the current one with
  ListAgents). Owner, 23 Nov 2026: "ask the art session, I saw you doing the nearest match - that's what it is in there for".
  A nearest-match stand-in (≈) is only a placeholder until the object is drawn, never the answer: request the object when the
  sheet is built, and name the requested object in the sheet's pak rules so the mark clears when it is built. The request
  says: object name(s) and use, the makeobj keys, the image layout (8 directions, unlit empty + lit freight), an existing object to
  match in size and look, where it goes (the pakset repo) and whether to install it.
- **Fleet desk session** (announced 21 Oct as `simutrans-custom-czech-pak128-35`; names change — find the current one with
  ListAgents): which objects exist. Send one inventory per sheet: type × paint × area kind × count, with operator and where it runs.
- Each pipeline keeps its open requests in `pak_request.md` (type × livery × car numbers); `pak_objects.json` files are read from
  the pak build so "requested" marks clear by themselves.
- Impossible sets (missing objects, couplings that don't work) are the pak's job to fix: ask, don't work around.
- A different drive or variant of a type (ELEC battery, Hybrid, NP/CNG) is a different object. Owner, 6 Dec 2026: "Prefer
  creating a new one over reusing a wrong one." Type rules that match by substring need the variant's rule ahead of the base
  type (pid-regional `pak.rules`: `Crossway LE LINE 12M ELEC` before `Crossway LE LINE 12M`). If the owner can't find an
  object in the game, check that its en/cz text names the operator.
- Renames of objects that the save uses go through the save-migration flow on the pak side; renames of save objects (stops, lines)
  go through the engine's rename service (see [../related-projects.md](../related-projects.md)).
- **Small railway stations: only the distinct ones, in every region** (owner, 28 and 29 Dec 2026): about 10 per region, more only where they really stand out. Never offer or start a whole kraj; make a short list with pictures. Choose by what stands out in photographs; ordinary stations keep their objects.

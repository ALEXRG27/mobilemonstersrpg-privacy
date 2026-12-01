"""Builds the Monstara wiki (wiki/*.html, sitemap.xml, robots.txt).

Run from anywhere:  python _build/build_wiki.py
Folders starting with "_" are not published by GitHub Pages (Jekyll), so this script stays private to the repo.
Facts come from the game data on the revert-expansion branch (v1.0.61). Update them here when the game changes.
"""
import datetime
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")
SITE = "https://alexrg27.github.io/mobilemonstersrpg-privacy/"
BASE = SITE + "wiki/"
PLAY = "https://play.google.com/store/apps/details?id=com.mobilemonsterrpg.game"
GAME = "Monstara: MobileMonstersRPG"
TODAY = datetime.date.today().isoformat()
KEYWORDS = ("Monstara, MobileMonsters, MobileMonstersRPG, Mobile Monsters RPG, Monstara wiki, Monstara guide, "
            "monster RPG, pet RPG, action RPG Android, offline RPG, companions, world bosses")

NAV = [
    ("index.html", "Home"),
    ("beginners-guide.html", "Beginner's Guide"),
    ("world-map.html", "World & Areas"),
    ("monsters.html", "Monsters & Bosses"),
    ("companions.html", "Companions"),
    ("equipment.html", "Equipment"),
    ("items.html", "Items & Shop"),
    ("quests.html", "Quests"),
    ("achievements.html", "Achievements"),
    ("faq.html", "FAQ"),
]

e = html.escape


def img(name, alt, w=None, cls="sprite"):
    return f'<img class="{cls}" src="img/{name}.webp" alt="{e(alt)}" loading="lazy" decoding="async">'


def table(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tablewrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def card(name, image, alt, body):
    return (f'<article class="card"><div class="card-img">{img(image, alt)}</div>'
            f'<div class="card-body"><h3>{e(name)}</h3>{body}</div></article>')


def page(slug, title, description, h1, body, ld_extra=None):
    url = BASE + ("" if slug == "index.html" else slug)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Monstara Wiki", "item": BASE}]
    if slug != "index.html":
        crumbs.append({"@type": "ListItem", "position": 2, "name": h1, "item": url})
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}]
    if ld_extra:
        ld.extend(ld_extra)
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    current = ' aria-current="page"'
    nav = "".join(
        f'<a href="{href}"{current if href == slug else ""}>{e(label)}</a>' for href, label in NAV)
    full_title = title if "Monstara" in title else f"{title} – Monstara Wiki"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<meta name="keywords" content="{e(KEYWORDS)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#14161c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Monstara Wiki">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/icon-512.png">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="img/icon-192.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
{ld_html}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-row">
    <a class="brand" href="index.html"><img src="img/icon-192.png" alt="" width="40" height="40"><span>Monstara <small>Wiki</small></span></a>
    <a class="play-btn small" href="{PLAY}" rel="noopener">Get it on Google Play</a>
  </div>
  <nav class="wrap nav" aria-label="Wiki sections">{nav}</nav>
</header>
<main id="main" class="wrap">
<h1>{e(h1)}</h1>
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <p><strong>{e(GAME)}</strong> (also known as Monstara, MobileMonsters or Mobile Monsters RPG) is a free action RPG for Android with monster hunting, magical companions and world bosses.</p>
    <p><a href="{PLAY}" rel="noopener">Google Play</a> · <a href="../index.html">Privacy Policy</a> · <a href="../terms.html">Terms of Service</a> · <a href="faq.html">FAQ</a></p>
    <p class="muted">Official wiki by the developer, Alex Romagosa Girones. Information matches game version 1.0.61; numbers may change in updates. Last updated {TODAY}.</p>
  </div>
</footer>
</body>
</html>
"""


# --------------------------------------------------------------------------------------------- pages
pages = {}

# ---- Home
home_ld = [
    {"@context": "https://schema.org", "@type": "WebSite", "name": "Monstara Wiki",
     "alternateName": ["MobileMonsters Wiki", "Mobile Monsters RPG Wiki", "MobileMonstersRPG Wiki"], "url": BASE},
    {"@context": "https://schema.org", "@type": "VideoGame", "name": GAME,
     "alternateName": ["Monstara", "MobileMonsters", "MobileMonstersRPG", "Mobile Monsters RPG"],
     "url": BASE, "image": BASE + "img/icon-512.png",
     "description": "Free action RPG for Android: hunt monsters, free and evolve magical companions, collect 66 equipment sets and defeat world bosses across forests, volcanoes and frozen realms.",
     "genre": ["Action RPG", "Role-playing game", "Monster collecting"],
     "gamePlatform": "Android", "operatingSystem": "Android", "applicationCategory": "Game",
     "playMode": "SinglePlayer", "inLanguage": ["en", "es", "pt", "fr", "de", "it"],
     "author": {"@type": "Person", "name": "Alex Romagosa Girones"},
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
     "installUrl": PLAY},
]
pages["index.html"] = page(
    "index.html",
    "Monstara Wiki – MobileMonstersRPG guide: monsters, companions, gear & quests",
    "Official Monstara wiki for MobileMonstersRPG (Mobile Monsters RPG) on Android: areas, monsters, world bosses, "
    "companions, 66 equipment sets, items, quests, achievements and tips.",
    "Monstara Wiki – the MobileMonstersRPG guide",
    f"""
<section class="hero">
  <img class="hero-icon" src="img/icon-512.png" alt="Monstara: MobileMonstersRPG app icon" width="160" height="160">
  <div>
    <p class="lead"><strong>{e(GAME)}</strong> is a free action RPG for Android. You hunt monsters, break Cursed Totems to free magical companions, collect and forge gear, and fight world bosses on your way from the forest town of Hearthwood to the Volcanic and Frozen Realms – all the way to level 100.</p>
    <p>This is the official wiki for <strong>Monstara</strong> (also searched as <strong>MobileMonsters</strong> or <strong>Mobile Monsters RPG</strong>). It explains every area, monster, companion, equipment set, item and quest in the game.</p>
    <p><a class="play-btn" href="{PLAY}" rel="noopener">Download Monstara on Google Play</a></p>
  </div>
</section>

<h2>Quick facts</h2>
{table(["", ""], [
    ["Genre", "Top-down action RPG with monster hunting and companion collecting"],
    ["Platform", "Android (Google Play)"],
    ["Price", "Free – no ads and no in-app purchases"],
    ["Internet", "Plays offline; optional cloud save with Google Play Games"],
    ["Level cap", "100"],
    ["Companions", "8 magical pets, up to 3 in your team, 50 stars and 5 evolutions each"],
    ["Equipment", "66 five-piece sets (330 pieces), 8 qualities from Common to Divine"],
    ["Bosses", "10 world bosses, lair bosses, labyrinth bosses and dragon skill bosses"],
    ["Languages", "English, Español, Português, Français, Deutsch, Italiano"],
], "facts")}

<h2>Explore the wiki</h2>
<div class="grid">
  <a class="tile" href="beginners-guide.html">{img("pet-sylvan-sprite", "Sylvan Sprite companion")}<span><strong>Beginner's Guide</strong>Controls, the tutorial and the best tips to get started.</span></a>
  <a class="tile" href="world-map.html">{img("mon-grassland-scavenger", "Grassland Scavenger")}<span><strong>World &amp; Areas</strong>Every area in order with its level range, realms and NPCs.</span></a>
  <a class="tile" href="monsters.html">{img("boss-volcanic-elder", "Volcanic Elder world boss")}<span><strong>Monsters &amp; Bosses</strong>Monsters by area, world bosses, skill bosses and totems.</span></a>
  <a class="tile" href="companions.html">{img("pet-elemental-wyrmling-final", "Elemental Wyrmling final evolution")}<span><strong>Companions</strong>All 8 pets, how to free them, stars, evolutions and cores.</span></a>
  <a class="tile" href="equipment.html">{img("mon-deathless-champion", "Deathless Champion")}<span><strong>Equipment</strong>Gear qualities, all 66 sets, drops, forging and transmutation.</span></a>
  <a class="tile" href="items.html">{img("pet-starlight-kitty", "Starlight Kitty companion")}<span><strong>Items &amp; Shop</strong>Potions, lures, keys, passes, cores and shop prices.</span></a>
  <a class="tile" href="quests.html">{img("boss-void-lord", "The Void Lord")}<span><strong>Quests</strong>Boss Hunt, Totem Hunt, Infested Caves, the Manor and CATACLYSM.</span></a>
  <a class="tile" href="achievements.html">{img("pet-celestial-kitty-final", "Celestial Kitty final evolution")}<span><strong>Achievements</strong>All 19 Google Play Games achievements.</span></a>
</div>
""",
    home_ld,
)

# ---- Beginner's guide
pages["beginners-guide.html"] = page(
    "beginners-guide.html", "Beginner's Guide – controls and tips",
    "Monstara beginner's guide: controls, auto battle, BURST and CATACLYSM skills, the Training Isle tutorial "
    "and tips to level up fast in MobileMonstersRPG.",
    "Beginner's Guide",
    f"""
<p class="lead">New to Monstara? This guide covers the controls, the tutorial on the Training Isle and the tips that make the first hours of MobileMonstersRPG much easier.</p>

<h2>Controls</h2>
{table(["Control", "What it does"], [
    ["Left side of the screen", "Drag to walk. The joystick floats where you touch, or you can fix it in place in OPTIONS."],
    ["Right side of the screen", "Touch to aim and shoot. Normal shots are free."],
    ["FIRE", "Auto fire: your hero keeps shooting at the nearest monster."],
    ["AUTO", "Auto battle (on by default)."],
    ["BURST", "A shockwave of 10 projectiles around you. Costs 20 mana; hold the button to keep casting."],
    ["CATACLYSM", "Late-game skill (see <a href='quests.html#cataclysm'>Quests</a>). Costs 40 mana and hits the closest enemy on screen for 3× Burst damage, even behind walls."],
    ["Quick slots 1–4", "Use potions and other items with one tap."],
    ["AUTO POTIONS", "Drinks a potion automatically when health or mana drops below 35%."],
    ["BAG", "Inventory and equipment."],
    ["TEAM", "Change your companions (only in town)."],
    ["KILLS", "Your kill count for every monster type."],
    ["Minimap", "Top-left. Tap it to open the full map of the realm."],
], "")}
<p>You can move and resize the buttons in <strong>OPTIONS → MOVE BUTTONS</strong>. On a keyboard: WASD to move, Space to shoot, F fire, Q/E burst, R cataclysm, Tab bag, K kills, H guide, 1–4 quick slots.</p>

<h2>Your hero</h2>
<ul>
  <li>You choose a boy or a girl hero at the start. The choice only changes how you look.</li>
  <li>You start with 100 health and 50 mana. Mana refills slowly by itself.</li>
  <li>Every level adds +10 max health and +1 damage. The level cap is <strong>100</strong>.</li>
  <li>A new game starts with the Solar Warden set, 50 gold, 3 Howling Lures and 5 health and 5 mana potions.</li>
</ul>

<h2>The tutorial: Training Isle</h2>
<p>The game starts on the Training Isle. Step by step you learn to equip gear, break a Weak Cursed Totem (which frees your first companion), put that companion in your team, travel with Sera the Waykeeper, compose a pet with Nyx the Pet Tamer (you get a Pet Elixir and a Companion Essence for it) and visit Brann's forge. Then you arrive in <strong>Hearthwood</strong>, the Town of the Crystal Fountain.</p>

<h2>Tips</h2>
<ul>
  <li><strong>Easy mode:</strong> leave AUTO on, turn FIRE on and just steer.</li>
  <li>Save <strong>BURST</strong> for crowds and bosses.</li>
  <li>A mixed team – an attacker, a defender and a support pet – survives best. See <a href="companions.html">Companions</a>.</li>
  <li>Too hard? Go back one area, upgrade your gear at the forge or level your companions.</li>
  <li>Monsters drop gear of their area's level, so keep moving to harder areas and changing equipment as you level up. See <a href="equipment.html">Equipment</a>.</li>
  <li>Break every <strong>Cursed Totem</strong> you find: totems free new companions and always drop good gear.</li>
  <li>Walk up to an NPC and a button appears: SHOP, FORGE, PETS, STYLE, TRAVEL, ENTER or HELP. Pip the Guide in Hearthwood opens the in-game Adventurer's Guide.</li>
  <li>Turn on <strong>SAVE WITH GOOGLE</strong> in OPTIONS to keep your progress if you change phones.</li>
</ul>
""",
)

# ---- World
pages["world-map.html"] = page(
    "world-map.html", "World map, areas and level ranges",
    "All Monstara areas in order with level ranges: Hearthwood, Whispering Glades, Blightwood, the Volcanic and "
    "Frozen Realms, the Labyrinths, Dragon Highlands and the Infested Caves. Plus every NPC.",
    "World & Areas",
    f"""
<p class="lead">The world of Monstara is one large, continuous map. You start in the town of Hearthwood and head north into ever more dangerous lands, then travel to the Volcanic and Frozen Realms for the last 34 levels.</p>

<h2>Main land</h2>
{table(["Area", "Levels", "Notes"], [
    ["Training Isle", "Tutorial", "Where every adventure starts."],
    ["Hearthwood", "Town", "The Town of the Crystal Fountain. Safe; all main NPCs are here."],
    ["Whispering Glades", "1–6", "First hunting grounds."],
    ["Mossy Hollow", "6–12", "First Cursed Totems."],
    ["Elder Grove", "12–20", "Lair of the Ancient Treant."],
    ["Sunken Ruins", "20–30", "Golems and clockwork automatons. Orrin the Keykeeper waits here."],
    ["Blightwood Edge", "30–40", "Start of the cursed Blightwood in the north. The Enchanted Manor is here."],
    ["Weeping Hollow", "40–50", ""],
    ["Shadowmire Depths", "50–58", ""],
    ["Cursed Sanctum", "58–66", "End of the main land."],
], "")}

<h2>Volcanic Realm (levels 66–84)</h2>
<p>Kael the Flamewarden opens the Volcanic Realm from the Blightwood village. Ysra the Ashwalker takes you back.</p>
{table(["Area", "Levels"], [["Ember Camp", "Safe camp – you revive here"], ["Ashen Foothills", "66–72"], ["Magma Rivers", "72–78"], ["Caldera Core", "78–84"]])}
<p>The Volcanic Realm has 30 Cursed Totems – destroy 3 different ones to earn a <a href="quests.html#totem-hunt">Dragon Pass</a>. Its realm boss is the <strong>Caldera Wyrm</strong>.</p>

<h2>Frozen Realm (levels 84–100)</h2>
<p>Hrima the Frostseer opens the Frozen Realm from the Ember Camp. Bjorn the Icewarden takes you back.</p>
{table(["Area", "Levels"], [["Frost Camp", "Safe camp – you revive here"], ["Frostfall Fields", "84–90"], ["Glacier Rift", "90–95"], ["Frozen Throne", "95–100"]])}
<p>The realm boss is the <strong>Frostfang Alpha</strong>.</p>

<h2>Special areas</h2>
{table(["Area", "Levels", "How to enter"], [
    ["The Infested Cave", "1–30", "Entrance beside Hearthwood. Glowmoss Tunnels, Fungal Hollow, Rootdeep Caverns and Abandoned Mines. See the <a href='quests.html#infested-cave'>quest</a>."],
    ["The Enchanted Manor", "36–40", "Door in the Blightwood Edge. See the <a href='quests.html#manor'>Manor quest</a>."],
    ["The Forgotten Labyrinth", "40–50", "Give 1 <strong>Labyrinth Key</strong> to Orrin the Keykeeper in the Sunken Ruins."],
    ["The Abyssal Labyrinth", "50–60", "Costs 1 <strong>Abyssal Key</strong>, via Orrin or Sera the Waykeeper."],
    ["Dragon Highlands", "60–84", "Give 1 <strong>Dragon Pass</strong> to Vorr the Dragonwarden at the Ember Camp. Dragon Camp, Emerald Verge, Scorched Plains, Crystal Reach and Dragon's Throne. Gear drops far more often here."],
    ["The Frozen Infested Cave", "84–100", "Through a manor door in the Frostfall Fields. Frostbite Passage, Glacier Hollow, Frozen Catacombs and Frostbound Citadel."],
], "")}
<p>If you are defeated in the Volcanic Realm, the Frozen Realm or the Dragon Highlands, you revive at that realm's camp. In the Labyrinths, the Infested Caves and the Enchanted Manor you revive in town.</p>

<h2>NPCs</h2>
{table(["NPC", "Role"], [
    ["Pip the Guide", "Opens the Adventurer's Guide."],
    ["Mira the Merchant", "Sells potions, lures and Pet Elixirs; buys your gear (SELL ALL BELOW MYTHIC). See <a href='items.html#shop'>Shop</a>."],
    ["Brann the Armorer", "The forge: FORGE and AUTO FORGE ALL. See <a href='equipment.html#forge'>Forging</a>."],
    ["Vesper the Stylist", "Armor transmutation (STYLE). See <a href='equipment.html#transmutation'>Transmutation</a>."],
    ["Nyx the Pet Tamer", "COMPOSE and ASCEND your companions. See <a href='companions.html'>Companions</a>."],
    ["Kael the Flamewarden", "Travel to the Volcanic Realm."],
    ["Ysra the Ashwalker", "Travel back to the Blightwood."],
    ["Hrima the Frostseer", "Travel to the Frozen Realm."],
    ["Bjorn the Icewarden", "Travel back to the Ember Camp."],
    ["Orrin the Keykeeper", "Lets you into the Labyrinths."],
    ["Sera the Waykeeper", "Inside the Labyrinth; also takes you off the Training Isle."],
    ["Nyx the Pathfinder", "Exit of the Abyssal Labyrinth."],
    ["Vorr the Dragonwarden", "Lets you into the Dragon Highlands."],
    ["Lyra the Dragonherald", "Travel back to the Ember Camp."],
], "")}
""",
)

# ---- Monsters
WB = [
    ("Ironhorn Mauler", "Minotaur", "boss-ironhorn-mauler"), ("Abyssal Weaver", "Giant Spider", "boss-abyssal-weaver"),
    ("Volcanic Elder", "Dragon", "boss-volcanic-elder"), ("Lunar Alpha", "Wolfman", "boss-lunar-alpha"),
    ("Voidbringer Archon", "Demon", "boss-voidbringer-archon"), ("Stone Giant", "Cyclops", "boss-stone-giant"),
    ("Marsh Hydra", "Hydra", "boss-marsh-hydra"), ("Chimera", "Manticore", "boss-chimera"),
    ("Abyssal Behemoth", "Kraken", "boss-abyssal-behemoth"), ("Medusa Queen", "Gorgon", "boss-medusa-queen"),
]
wb_cards = "".join(card(n, i, f"{n} – Monstara world boss", f"<p>{e(t)}</p>") for n, t, i in WB)
BOSSES = [
    ("Ancient Treant", "boss-ancient-treant", "Lair boss of the Elder Grove."),
    ("Abyssal Leviathan", "boss-abyssal-leviathan", "Lair boss on the main land."),
    ("Dreadlich Lord", "boss-dreadlich-lord", "Lair boss on the main land."),
    ("Caldera Wyrm", "boss-volcanic-elder", "Realm boss of the Volcanic Realm."),
    ("Frostfang Alpha", "boss-lunar-alpha", "Realm boss of the Frozen Realm."),
    ("Balor Lord Margoz", "boss-balor-lord-margoz", "Labyrinth boss. Can drop Mythic set pieces."),
    ("Vorgath the Abyssal Overlord", "boss-vorgath", "Boss of the Abyssal Labyrinth. Can drop Mythic set pieces."),
    ("Secret Keeper", "secret-keeper", "Elite hidden at a random spot in the Forgotten Labyrinth. Drops the Abyssal Key."),
]
SKILL = [
    ("The Void Lord", "boss-void-lord", "Rises in the Enchanted Manor."),
    ("Elder Wyldscale", "boss-elder-wyldscale", "Dragon Highlands."),
    ("Ashmaw Tyrant", "boss-ashmaw-tyrant", "Dragon Highlands."),
    ("Crystal Archwyrm", "boss-crystal-archwyrm", "Dragon Highlands."),
    ("Saint Dragon Aurelion", "boss-saint-dragon-aurelion", "Dragon Highlands."),
]
AREA_MON = [
    ("Whispering Glades", "mon-grassland-scavenger", "Grassland Scavenger, Moss Crab, Woodland Viper, Spore Slug, Spore Sprout"),
    ("Mossy Hollow", "mon-jungle-tusk-moss", "Jungle Tusk Moss, Mycelium Brawler, Cavern Chomper, Lichen Serpent, Mycelium Serpent, Moss Crab"),
    ("Elder Grove", "mon-ancient-root-golem", "Ancient Root Golem, Root-Seed Automa and the Mossy Hollow monsters"),
    ("Sunken Ruins", "mon-ruin-stone-golem", "Ruin Stone Golem, Guardian Automa, Ancient Clockwork Automa, Bronze Ruin Golem, Ancient Root Golem, Root-Seed Automa, Cavern Chomper"),
    ("Blightwood", "mon-void-cat-alpha", "Ghoul, Ghoul Spitter, Skeleton Warrior, Dusk Phantom, Succubus, Nekro-Cat Minion, Moss Wraith, Hollow Specter, Void-Cat, Void-Cat Alpha, Void-Corrupted Sylph, Cursed Sentinel, Shadow-Automaton Assassin, Cyber-Demon Wyrm, Void Phoenix"),
    ("Volcanic Realm", "mon-magma-broodlord", "Fire Gargoyle, Lava Spider, Flamesword Skeleton, Blazing Skull, Soot Gargoyle, Magma Centipede, Ember Knight, Obsidian Ravager, Pyre Sentinel, Emberwing Fiend, Ashwing Warlock, Scorch Drake, Infernal Reaver, Inferno Cyclone, Flamebrand Knight, Ash Reaper, Horned Pit Fiend, Brimstone Harvester, Basalt Brute, Slag Warden, Ironhide Gargoyle, Magma Broodlord"),
    ("Frozen Realm", "mon-pale-wisp-fae", "Pale Wisp-Fae, Moss Sprite, Murk Axolotl, Ruin Golem, Skeleton Warrior, Tesla Sentry, Hollow Specter, Cursed Sentinel, Moss Wraith"),
    ("Frozen Infested Cave", "mon-rimefang-dire-wolf", "Frozen Marksman, Rime Weaver, Rimeslime, Frost Watcher, Rimefang Dire-Wolf, Rimeguard Skeleton, Shardback Crab, Blizzard Wraith, Glacial Blademaster, Hoarfrost Lich, Frostbound Reaper, Permafrost Rhino, Glacier Colossus, Shatterstone Golem, Wintershroud Lich"),
    ("Forgotten Labyrinth", "mon-labyrinth-cyclops", "Void-Seer Archon, Orb-Master Malacor, Abyssal Malefactor, Labyrinth Cyclops, Chaos Demon, Iron Minotaur, Void-Knight Valphas"),
    ("Abyssal Labyrinth", "mon-deathless-champion", "Hollow Lich-Priest, Abyssal Orb-Master, Dread Knight, Grave Ogre, Winged Hellspawn, Twin-Headed Hellhound, Deathless Champion"),
    ("Dragon Highlands", "mon-shadow-dragonlord", "Emerald and Magma Crocoman; Verdant, Jade, Cinder, Void and Rime Dragonkin; Shadow Dragonlord; Whelps, Drakes and Wyrmlords in 12 elements (Venom, Moss, Stone, Magma, Blood, Ember, Storm, Frost, Void, Shadow, Dread, Sunfire)"),
]
area_cards = "".join(card(a, i, f"Monster from {a}", f"<p>{e(m)}</p>") for a, i, m in AREA_MON)
pages["monsters.html"] = page(
    "monsters.html", "Monsters, world bosses and totems",
    "Every monster in Monstara (MobileMonstersRPG) by area, all 10 world bosses, lair and labyrinth bosses, dragon "
    "skill bosses, the Secret Keeper and the 57 Cursed Totems.",
    "Monsters & Bosses",
    f"""
<p class="lead">Monstara has more than 150 monster types, from Moss Crabs in the Whispering Glades to Wyrmlords in the Dragon Highlands. Elite monsters are stronger versions that drop gear more often. Every monster you defeat is counted in the KILLS menu.</p>
<p class="toc">Jump to: <a href="#by-area">Monsters by area</a> · <a href="#world-bosses">World bosses</a> · <a href="#bosses">Lair &amp; labyrinth bosses</a> · <a href="#skill-bosses">Skill bosses</a> · <a href="#totems">Cursed Totems</a></p>

<h2 id="by-area">Monsters by area</h2>
<div class="cards">{area_cards}</div>
<p>The <strong>Infested Cave</strong> next to Hearthwood is full of forest and ruins monsters.</p>

<h2 id="world-bosses">World bosses</h2>
<p>Ten world bosses appear in random areas of the main land and the realms. A world boss always drops <strong>2 pieces of gear</strong>, the first one Rare or better. They count for the <a href="quests.html#boss-hunt">Boss Hunt</a> quest and the World Boss achievement.</p>
<div class="cards">{wb_cards}</div>

<h2 id="bosses">Lair, realm and labyrinth bosses</h2>
<div class="cards">{"".join(card(n, i, n, f"<p>{e(t)}</p>") for n, i, t in BOSSES)}</div>

<h2 id="skill-bosses">Skill bosses</h2>
<p>Skill bosses fight with special attacks – Volley, Nova, Spiral, Rifts, Shadow Step and dodge dashes. They summon minions at 70% and 40% health and become enraged below 35%.</p>
<div class="cards">{"".join(card(n, i, n, f"<p>{e(t)}</p>") for n, i, t in SKILL)}</div>

<h2 id="totems">Cursed Totems</h2>
<p>There are <strong>57 Cursed Totems</strong> in fixed places. A totem calls waves of monsters as it takes damage and comes back 60 seconds after you destroy it. Destroying a totem frees a companion you don't own yet, drops a piece of Rare-or-better gear of the area's level and, outside the Frozen Realm, gives the area's <a href="companions.html#cores">Ascension Cores</a>.</p>
{table(["Area", "Totems"], [["Training Isle", "1 (Weak Cursed Totem)"], ["Mossy Hollow", "5"], ["Elder Grove", "2"], ["Sunken Ruins", "5"], ["Blightwood", "4"], ["Volcanic Realm", "30"], ["Frozen Realm", "3"], ["Abyssal Labyrinth", "3 (Abyss, Inferno, Rime)"], ["Dragon Highlands", "4"]])}
<p>Roaming <strong>Elder Spirit</strong> totems (Elder Tree Spirit, Ruins, Magma and Frost) wander the world and do not come back once destroyed.</p>
""",
)

# ---- Companions
PETS = [
    ("Sylvan Sprite", "sylvan-sprite", "Support", "Heal • Nature", "A forest fairy whose falling leaves close wounds.", "Mossy Hollow / Elder Grove"),
    ("Starlight Kitty", "starlight-kitty", "Shield", "Shield • Light", "Its glittering wings fold into a shield of stars.", "Mossy Hollow / Elder Grove"),
    ("Neco-Minion", "neco-minion", "Attacker", "Ranged • Neko", "A tin cat that fires heart-shaped bolts of love. Painful love.", "Mossy Hollow / Elder Grove"),
    ("Celestial Kitty", "celestial-kitty", "Support", "Heal • Light", "A winged cat that purrs starlight onto its friends.", "Later areas"),
    ("Arcane Familiar", "arcane-familiar", "Attacker", "Ranged • Arcane", "A spectral owl that looses volleys of arcane bolts.", "Later areas"),
    ("Chronoling", "chronoling", "Special", "Dash • Tesla", "Half cat, half clockwork – it charges through the enemy line.", "Later areas"),
    ("Chrono-Automaton", "chrono-automaton", "Defender", "Taunt • Tesla", "A clockwork guardian that draws every monster's attention.", "Later areas"),
    ("Elemental Wyrmling", "elemental-wyrmling", "Attacker", "Ranged • Fire", "A hatchling dragon with a very grown-up fire breath.", "Later areas"),
]
pet_cards = "".join(
    f'<article class="card pet"><div class="pet-imgs"><figure>{img("pet-" + s, n + " base form")}<figcaption>Base</figcaption></figure>'
    f'<figure>{img("pet-" + s + "-final", n + " final evolution")}<figcaption>Final form</figcaption></figure></div>'
    f'<div class="card-body"><h3>{e(n)}</h3><p class="tag">{e(r)} · {e(lbl)}</p><p>{e(d)}</p><p class="muted">Freed in: {e(w)}</p></div></article>'
    for n, s, r, lbl, d, w in PETS)
pages["companions.html"] = page(
    "companions.html", "Companions (pets): all 8, stars, evolutions and cores",
    "All 8 Monstara companions with their base and final evolution forms. How to free pets from Cursed Totems, "
    "level them, compose stars with Nyx, ascend with cores and evolve them in MobileMonstersRPG.",
    "Companions",
    f"""
<p class="lead">Companions are magical pets that fight at your side. You can take <strong>up to 3</strong> into battle, and each one can grow to <strong>50 stars</strong> and evolve <strong>5 times</strong>, changing its look and attacks.</p>
<p class="toc">Jump to: <a href="#list">All companions</a> · <a href="#free">How to free them</a> · <a href="#grow">Levels, stars and evolutions</a> · <a href="#cores">Ascension Cores</a></p>

<h2 id="list">All companions</h2>
<div class="cards pets">{pet_cards}</div>

<h2 id="free">How to free companions</h2>
<ul>
  <li>You start without companions. Each time you destroy a <a href="monsters.html#totems">Cursed Totem</a>, a random companion you don't own yet is freed – until you have all 8.</li>
  <li>The Weak Cursed Totem in the tutorial gives your first one.</li>
  <li>Totems in Mossy Hollow and Elder Grove free the Sylvan Sprite, Starlight Kitty and Neco-Minion. Totems in the Sunken Ruins, the Blightwood, the Abyssal Labyrinth, the Volcanic Realm, the Dragon Highlands and the Frozen Realm free the other five.</li>
  <li>Change your team with the <strong>TEAM</strong> button in town. Companions can also wear gear.</li>
</ul>

<h2 id="grow">Levels, stars and evolutions</h2>
<ul>
  <li><strong>Levels 1–20.</strong> Companions share the XP you earn. Each level makes them about 3% stronger. A <strong>Pet Elixir</strong> takes every companion you own straight to level 20.</li>
  <li><strong>Compose.</strong> At level 20, Nyx the Pet Tamer can compose the companion with 1 <strong>Companion Essence</strong>. It goes back to level 1 and counts towards its next star. The first star needs 3 composes, the next ones need more (6, 12, 24…).</li>
  <li><strong>Ascend.</strong> When the composes for a star are done, ASCEND spends <a href="#cores">Ascension Cores</a> to give the star.</li>
  <li><strong>Stars.</strong> Up to 50 stars. Every star gives a large permanent bonus.</li>
  <li><strong>Evolutions.</strong> Every 10 stars the companion evolves into a new form (+15% power) with new attacks – 5 evolutions in total.</li>
  <li><strong>Best team:</strong> mix an attacker, a defender and a support companion.</li>
</ul>

<h2 id="cores">Ascension Cores</h2>
{table(["Stars", "Core type", "Where to get it"], [
    ["1–10", "Forest Core", "Cursed Totems in Mossy Hollow and Elder Grove; Infested Cave quest"],
    ["11–20", "Ruins Core", "Cursed Totems in the Sunken Ruins"],
    ["21–30", "Dark Forest Core", "Cursed Totems in the Blightwood; Enchanted Manor quest"],
    ["31–40", "Abyssal Core", "Cursed Totems in the Abyssal Labyrinth and the Volcanic Realm; Frozen Infested Cave quest"],
    ["41–50", "Dragon Core", "Cursed Totems in the Dragon Highlands"],
], "")}
<p>Within each band of 10 stars the core cost goes up: 2, 4, 7, 11, 16, 22, 29, 37, 46 and 56 cores.</p>
""",
)

# ---- Equipment
SETS = [[1, "Solar Warden"], [5, "Thornheart Dryad"], [5, "World-Tree Guardian"], [10, "Divine Angel"], [15, "Radiant Seraph"], [17, "Infernal Knight"], [20, "Ember Warden"], [25, "Storm Mage"], [26, "Amber Wizard"], [28, "Verdant Guardian"], [30, "Abyssal Draconic"], [35, "Ashen Pyromancer"], [35, "Elderstag Druid"], [37, "Imperial Clockwork"], [38, "Bone Wraith"], [39, "Amethyst Sovereign"], [40, "Celestial Dragon"], [40, "Sunfire Mage"], [41, "Shadow Assassin"], [42, "Pyromancer"], [44, "Crimson Warlock"], [45, "Frostantler Wizard"], [50, "Wildwood Lion Mage"], [52, "Night Reaper"], [53, "Forest Druid"], [55, "Cinder Salamander Lord"], [55, "Glacier Warden"], [57, "Neko Slayer"], [57, "Stormdruid"], [60, "Azure Tempest Mage"], [60, "Celestial Dragon Angel"], [60, "Imperial Necromancer"], [60, "Nekro-Cat"], [61, "Spectral Archon"], [63, "Violet Archmage"], [65, "Chronos-Lord"], [65, "Duskwing Knight"], [65, "Tidecaller Lion Mage"], [67, "Sunfire Lich"], [69, "Crimson Warden"], [70, "Dark Necromancer"], [70, "Royal Frostdrake Wizard"], [71, "Sunflare Knight"], [73, "Ashen Lion Guardian"], [73, "Volcanic Emperor"], [75, "Gilded Assassin"], [75, "Infernal Brute"], [77, "Storm Valkyrie"], [79, "Storm Knight"], [80, "Bloodmane Lion Knight"], [81, "Arcane Archmage"], [81, "Stormwing Dragon Knight"], [83, "Lunar Arcanist"], [85, "Frostmancer"], [85, "Ice Mage"], [85, "Voidmane Lion Knight"], [87, "Azure Warden"], [89, "Crystal Mage"], [90, "Emberdrake Knight"], [91, "Frostguard Knight"], [93, "Silverwing Knight"], [95, "Celestial Wizard"], [95, "Sweetheart Neko"], [97, "Celestial Draconic"], [97, "Frozen Wyrm Lich"], [100, "Spirit Dragon Lord"]]
assert len(SETS) == 66
QUAL = [("Common", "#f2f2f2", "–"), ("Uncommon", "#7ddc6a", "Green"), ("Rare", "#5fb8ff", "Blue"),
        ("Epic", "#c77dff", "Purple"), ("Legendary", "#ffb347", "Gold"), ("Mythic", "#ff4d5e", "Crimson"),
        ("Ancient", "#3ee6d8", "Icy teal"), ("Divine", "#fff0a8", "Radiant white-gold")]
qual_rows = [[f'<span class="q" style="color:{c}">{n}</span>', g] for n, c, g in QUAL]
pages["equipment.html"] = page(
    "equipment.html", "Equipment: all 66 sets, qualities, forging and transmutation",
    "Monstara equipment guide: weapon, helmet, armor, boots and ring; 8 qualities from Common to Divine; the full "
    "list of 66 gear sets with levels; drop rules, forging with Brann and transmutation with Vesper.",
    "Equipment",
    f"""
<p class="lead">Your hero wears five pieces of gear: <strong>weapon, helmet, armor, boots and ring</strong>. The armor also decides your outfit. Every piece belongs to one of 66 five-piece sets, from the Solar Warden (level 1) to the Spirit Dragon Lord (level 100).</p>
<p class="toc">Jump to: <a href="#quality">Qualities</a> · <a href="#drops">Drops</a> · <a href="#forge">Forging</a> · <a href="#transmutation">Transmutation</a> · <a href="#sets">All 66 sets</a></p>

<h2 id="quality">Qualities</h2>
<p>Each piece has one of 8 qualities. Better quality means much higher stats (up to 4.5× a Common piece) and a glowing effect on your character.</p>
{table(["Quality", "Glow"], qual_rows, "")}

<h2 id="drops">How gear drops</h2>
<ul>
  <li>Monsters drop gear of their own level: from about 10 levels below the monster's level up to it.</li>
  <li>Elite monsters drop gear far more often than normal monsters.</li>
  <li>World bosses always drop 2 pieces; Cursed Totems always drop a Rare-or-better piece.</li>
  <li>Monsters drop up to Legendary. <strong>Mythic</strong> and better come from the forge, the Labyrinth bosses and, rarely, from totems.</li>
  <li>The <strong>Dragon Highlands</strong> have much higher gear drop rates.</li>
  <li>Quest rewards include full Legendary sets – see <a href="quests.html">Quests</a>.</li>
  <li>Sell what you don't need to Mira the Merchant (SELL ALL BELOW MYTHIC).</li>
</ul>

<h2 id="forge">Forging (Brann the Armorer)</h2>
<p>Brann turns several copies of the same piece into one piece of the next quality. AUTO FORGE ALL forges everything it can at once.</p>
{table(["From", "To", "Copies needed"], [
    ["Common", "Uncommon", "5"], ["Uncommon", "Rare", "5"], ["Rare", "Epic", "10"], ["Epic", "Legendary", "20"],
    ["Legendary", "Mythic", "20"], ["Mythic", "Ancient", "10"], ["Ancient", "Divine", "5"]], "")}

<h2 id="transmutation">Transmutation (Vesper the Stylist)</h2>
<p>Love the look of an armor but need better stats? Combine an <strong>Ancient</strong> chest armor with a complete, higher-level <strong>Legendary-or-better</strong> set. You keep the armor's look and get the set's level, quality and stats. All six pieces are used up.</p>

<h2 id="sets">All 66 equipment sets</h2>
<p>Each set has a weapon, helmet, armor, boots and ring (330 pieces in total).</p>
{table(["Level", "Set"], [[str(l), e(n)] for l, n in SETS], "sets")}
""",
)

# ---- Items
pages["items.html"] = page(
    "items.html", "Items, potions, keys and shop",
    "Monstara items: Health and Mana Potions, Howling Lure, Pet Elixir, Companion Essence, Labyrinth Key, Abyssal "
    "Key, Dragon Pass, Ascension Cores and Mira the Merchant's shop prices.",
    "Items & Shop",
    f"""
<p class="lead">Items go in your BAG. Put the ones you use most in the four quick slots for one-tap use.</p>

<h2>Consumables</h2>
{table(["Item", "Effect"], [
    ["Health Potion", "Restores 35% of your health."],
    ["Mana Potion", "Restores 50% of your mana."],
    ["Howling Lure", "Every monster within 2–3 screens comes after you. Great for farming."],
    ["Pet Elixir", "Takes every companion you own straight to level 20."],
    ["Companion Essence", "Used by Nyx the Pet Tamer to compose a level-20 companion. Drops from monsters and totems."],
], "")}

<h2>Keys and passes</h2>
{table(["Item", "Opens", "How to get it"], [
    ["Labyrinth Key", "The Forgotten Labyrinth", "<a href='quests.html#boss-hunt'>Boss Hunt</a> quest"],
    ["Abyssal Key", "The Abyssal Labyrinth", "Defeat the Secret Keeper in the Forgotten Labyrinth"],
    ["Dragon Pass", "The Dragon Highlands", "<a href='quests.html#totem-hunt'>Totem Hunt</a> quest"],
], "")}

<h2>Ascension Cores</h2>
<p>Five types – Forest, Ruins, Dark Forest, Abyssal and Dragon – dropped by Cursed Totems and used to give companions their stars. See <a href="companions.html#cores">Companions</a>.</p>

<h2>Other</h2>
<p>Gold (from monsters and selling gear) and crafting materials such as Bark Chip, Moss Fibre and Wisp Essence.</p>

<h2 id="shop">Shop – Mira the Merchant</h2>
{table(["Item", "Price"], [["Health Potion", "25 gold"], ["Mana Potion", "25 gold"], ["Howling Lure", "80 gold"], ["Pet Elixir", "1,000 gold"]], "")}
<p>Mira also buys your gear. SELL ALL BELOW MYTHIC sells every unequipped piece below Mythic in one go.</p>
""",
)

# ---- Quests
pages["quests.html"] = page(
    "quests.html", "Quests: Boss Hunt, Totem Hunt, Infested Caves, Manor and CATACLYSM",
    "All Monstara quests and rewards: Boss Hunt (Labyrinth Key), Totem Hunt (Dragon Pass), the Infested Cave and "
    "Frozen Infested Cave, the Enchanted Manor and the CATACLYSM skill quest.",
    "Quests",
    f"""
<p class="lead">Open the <strong>QUESTS</strong> menu to follow your progress. Most quests can be repeated for more rewards.</p>
{table(["Quest", "What to do", "Reward", "Repeatable"], [
    ["<span id='boss-hunt'>Boss Hunt</span>", "Defeat 6 different main-land bosses (lair bosses and world bosses count).", "Labyrinth Key", "Yes"],
    ["Abyssal Key", "Find and defeat the Secret Keeper hidden in the Forgotten Labyrinth.", "Abyssal Key", "Yes"],
    ["<span id='totem-hunt'>Totem Hunt</span>", "Destroy 3 different Cursed Totems in the Volcanic Realm.", "Dragon Pass", "Yes"],
    ["<span id='infested-cave'>Infested Cave</span>", "Defeat 1,500 monsters in a single visit.", "Legendary Infernal Knight set + 20 Forest Cores", "Yes"],
    ["Frozen Infested Cave", "Defeat 1,500 monsters in a single visit.", "Legendary Frozen Wyrm Lich set + 20 Abyssal Cores", "Yes"],
    ["<span id='manor'>Enchanted Manor</span>", "Stand in each of the 4 ritual circles for 30 seconds while 300 Blightwood monsters attack each circle, then defeat the Void Lord.", "Legendary Wildwood Lion Mage set (level 50) + 20 Dark Forest Cores", "Yes"],
    ["<span id='cataclysm'>CATACLYSM</span>", "Destroy each of the 3 Abyssal Labyrinth totems (Abyss, Inferno, Rime) 10 times and reach level 50.", "The CATACLYSM skill", "No"],
], "")}

<h2>CATACLYSM skill</h2>
<p>Once unlocked, CATACLYSM gets its own button above FIRE. It costs 40 mana and strikes the closest enemy on screen for 3× Burst damage – even through walls. Completing it also unlocks the Abyssal Power achievement.</p>
""",
)

# ---- Achievements
ACH = [("First Steps", "Finish the tutorial.", 10), ("First Companion", "Free your first magical pet from a Cursed Totem.", 20),
       ("Full Team", "Fight with 3 companions at once.", 20), ("Level 10", "Reach level 10.", 10), ("Level 25", "Reach level 25.", 30),
       ("Level 50", "Reach level 50.", 60), ("Level 100", "Reach the maximum level.", 150), ("First Star", "Give a pet its first star.", 20),
       ("First Evolution", "Evolve a pet into a new form.", 40), ("Final Form", "Bring a pet to 50 stars.", 120),
       ("Pet Collector", "Free every magical pet.", 100), ("World Boss", "Defeat a world boss.", 40),
       ("Monster Hunter", "Defeat 1,000 monsters.", 50), ("Totem Breaker", "Destroy 50 totems.", 50),
       ("Key Hunter", "Complete the Boss Hunt and earn a Labyrinth Key.", 50), ("Dragon Pass", "Earn the Dragon Pass.", 60),
       ("Abyssal Power", "Unlock the Labyrinth totem skill (CATACLYSM).", 60), ("Legendary Gear", "Own a piece of Legendary gear.", 30),
       ("Divine Gear", "Own a piece of Divine gear.", 80)]
assert sum(p for _, _, p in ACH) == 1000
pages["achievements.html"] = page(
    "achievements.html", "Achievements – all 19 and how to unlock them",
    "All 19 Monstara Google Play Games achievements (1,000 points): First Steps, Full Team, Final Form, Pet "
    "Collector, World Boss, Monster Hunter, Divine Gear and more.",
    "Achievements",
    f"""
<p class="lead">Monstara has <strong>19 Google Play Games achievements</strong> worth 1,000 points. Open them from <strong>OPTIONS → ACHIEVEMENTS</strong> (sign in with Google Play Games).</p>
{table(["Achievement", "How to unlock", "Points"], [[e(n), e(d), str(p)] for n, d, p in ACH] + [["<strong>Total</strong>", "", "<strong>1,000</strong>"]], "")}
""",
)

# ---- FAQ
FAQ = [
    ("What is Monstara?", f"{GAME} is a free action RPG for Android. You hunt monsters, free and evolve magical companions, collect gear and defeat world bosses on your way to level 100."),
    ("Are Monstara, MobileMonsters and Mobile Monsters RPG the same game?", f"Yes. The full name on Google Play is “{GAME}”. Players also call it Monstara, MobileMonsters, MobileMonstersRPG or Mobile Monsters RPG."),
    ("Is Monstara free? Does it have ads or in-app purchases?", "Monstara is free, with no ads and no in-app purchases."),
    ("Can I play Monstara offline?", "Yes. The game saves on your phone and plays without an Internet connection. When you are online, a cloud save backs up your progress automatically (you can delete it in OPTIONS), and SAVE WITH GOOGLE links it to Google Play Games so you can continue on another phone."),
    ("Is Monstara on iPhone or PC?", "Monstara is currently available for Android on Google Play."),
    ("What is the max level?", "The level cap is 100. The Frozen Realm covers levels 84–100."),
    ("How do I get companions (pets)?", "Destroy Cursed Totems. Each one frees a random companion you don't own yet, until you have all 8."),
    ("How do I evolve my companions?", "Level a companion to 20, compose it with a Companion Essence at Nyx the Pet Tamer, and ascend it with Ascension Cores to give it stars. Every 10 stars it evolves into a new form."),
    ("How do I get a Labyrinth Key?", "Complete the Boss Hunt quest: defeat 6 different main-land bosses, including world bosses."),
    ("How do I get the Dragon Pass?", "Destroy 3 different Cursed Totems in the Volcanic Realm (Totem Hunt quest), then give the pass to Vorr the Dragonwarden at the Ember Camp."),
    ("How do I reach the Volcanic Realm?", "Talk to Kael the Flamewarden in the Blightwood village. The Volcanic Realm covers levels 66–84."),
    ("Which languages does Monstara support?", "English, Spanish (Español), Portuguese (Português), French (Français), German (Deutsch) and Italian (Italiano)."),
    ("How do I delete my cloud account?", "In the game, open OPTIONS → DELETE CLOUD ACCOUNT. See the privacy policy for other options."),
]
faq_ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
pages["faq.html"] = page(
    "faq.html", "Monstara FAQ – MobileMonstersRPG questions and answers",
    "Answers to common questions about Monstara (MobileMonstersRPG): is it free, can you play offline, max level, "
    "how to get and evolve companions, Labyrinth Key, Dragon Pass and more.",
    "Frequently asked questions",
    "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ),
    faq_ld,
)

# --------------------------------------------------------------------------------------------- write
os.makedirs(WIKI, exist_ok=True)
for name, content in pages.items():
    with open(os.path.join(WIKI, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

urls = [(BASE, "1.0")] + [(BASE + n, "0.8") for n in pages if n != "index.html"] + \
       [(SITE, "0.3"), (SITE + "terms.html", "0.3")]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sitemap += [f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls]
sitemap.append("</urlset>")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(sitemap) + "\n")
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
print("pages:", len(pages))

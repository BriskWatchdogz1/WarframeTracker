"""German test data: what the game shows and what a reading of it looks like.

The one file of the tests with German in it; every such line is marked.
"""

#: Lines of a game log that name the language, as the game writes them.
LOG_DE = ("0.100 Sys [Diag]: Process Command-line: -windowMode:2 -language:de -clienttype:Steam\n"
          "3.000 Sys [Info]: Using language: _de\n")

#: unique_name -> (English name in the database, name in the German manifests).
NAMES = {
    "/T/SevagothPrime": ("Sevagoth Prime", "Sevagoth Prime"),
    "/T/SevagothPrimeHelmet": ("Sevagoth Prime Neuroptics", "Sevagoth Prime: Neuroptik"),  # game text
    "/T/ProteaPrime": ("Protea Prime", "Protea Prime"),
    "/T/Forma": ("Forma", "Forma"),
    "/T/BratonStock": ("Braton Prime Stock", "Braton Prime: Schaft"),  # game text
    "/T/LexReceiver": ("Lex Prime Receiver", "Lex Prime: Geh\u00e4use"),
    "/T/Buckle": ("Kavasa Prime Buckle", "Kavasa Prime : Schnal\u00adle"),  # game text
}

#: (unique_name, item_unique, alias_of, is_blueprint) of the parts.
PARTS = [
    ("/T/SevagothPrimeHelmetBlueprint", "/T/SevagothPrime", "/T/SevagothPrimeHelmet", 1),
    ("/T/ProteaPrimeBlueprint", "/T/ProteaPrime", None, 1),
    ("/T/FormaBlueprint", "/T/FormaBlueprint", None, 1),
    ("/T/BratonStock", "/T/Braton", None, 0),
    ("/T/LexReceiver", "/T/Lex", None, 0),
    ("/T/Buckle", "/T/Kavasa", None, 0),
    ("/T/UnnamedBlueprint", "/T/Unnamed", None, 1),
]

#: blueprint -> what it builds.
RECIPES = {
    "/T/SevagothPrimeHelmetBlueprint": "/T/SevagothPrimeHelmet",
    "/T/ProteaPrimeBlueprint": "/T/ProteaPrime",
    "/T/FormaBlueprint": "/T/Forma",
}

#: unique_name -> what the reward screen shows, as evidenced on videos of the game.
SHOWN = {
    "/T/SevagothPrimeHelmetBlueprint": "Sevagoth Prime: Neuroptik Blaupause",  # game text
    "/T/ProteaPrimeBlueprint": "Protea Prime Blaupause",  # game text
    "/T/FormaBlueprint": "Forma Blaupause",  # game text
    "/T/BratonStock": "Braton Prime: Schaft",  # game text
    "/T/LexReceiver": "Lex Prime: Geh\u00e4use",
    "/T/Buckle": "Kavasa Prime : Schnalle",  # game text
}

#: (reading, English name of the part it is): the screen's words as OCR gives
#: them, whole and damaged.
READINGS = [
    ("Sevagoth Prime: Neuroptik Blaupause", "Sevagoth Prime Neuroptics Blueprint"),  # game text
    ("Sevagoth Prime:\nNeuroptik Blaupause", "Sevagoth Prime Neuroptics Blueprint"),  # game text
    ("SEVAGOTH PRlME NEUROPTIK BLAUPAUSE", "Sevagoth Prime Neuroptics Blueprint"),  # game text
    ("Protea Prime Blaupause", "Protea Prime Blueprint"),  # game text
    ("Protea Prirne Blaupau5e |", "Protea Prime Blueprint"),  # game text
    ("2 X Forma Blaupause", "Forma Blueprint"),  # game text
    ("Braton Prime: Schaft", "Braton Prime Stock"),  # game text
    ("Lex Prime: Geh\u00e4use", "Lex Prime Receiver"),
    ("Lex Prime Gehause", "Lex Prime Receiver"),
    ("Kavasa Prime : Schnalle", "Kavasa Prime Buckle"),  # game text
]

#: English name in the database -> what the reward screen of a German game
#: shows, for the painted reward screen of the smoke test.
SCREEN = {
    "Braton Prime Stock": "Braton Prime: Schaft",  # game text
    "Lex Prime Receiver": "Lex Prime: Geh\u00e4use",
    "Protea Prime Blueprint": "Protea Prime Blaupause",  # game text
    "Forma Blueprint": "Forma Blaupause",  # game text
}

#: Dialog sentences made up for the test of the mechanism; the game's own are
#: not known and none of these belongs in `wft.gamelang`.
INVENTED_EQUIP = "Erfundener Satz: {relic} mitnehmen?"  # game text (invented)
INVENTED_REFINE = "Erfundener Satz: {relic} verfeinern und mitnehmen?"  # game text (invented)
#: How those dialogs and the loader lines would sit in a log.
INVENTED_RELICS = ("Meso-Relikt: D8 [MAKELLOS]", "Meso-Relikt: D8 [STRAHLEND]")  # game text

#: A small catalogue for the check of the pages: unique_name -> (English name,
#: name of a German game). The item names are made up to differ from English.
PAGE_NAMES = {
    "/P/Braton": ("Braton Prime", "Braton Prime Gewehr"),  # game text (invented)
    "/P/Lex": ("Lex Prime", "Lex Prime Pistole"),  # game text (invented)
    "/P/Paris": ("Paris Prime", "Paris Prime Bogen"),  # game text (invented)
    "/P/BratonStock": ("Braton Prime Stock", "Braton Prime Gewehr: Schaft"),  # game text (invented)
    "/P/BratonBarrel": ("Braton Prime Barrel", "Braton Prime Gewehr: Lauf"),  # game text (invented)
    "/P/LexReceiver": ("Lex Prime Receiver", "Lex Prime Pistole: Kasten"),  # game text (invented)
    "/P/ParisString": ("Paris Prime String", "Paris Prime Bogen: Sehne"),  # game text (invented)
}

#: The relic of that catalogue as a German game writes it, intact and radiant.
PAGE_RELIC = ("Meso-Relikt: D8", "Meso-Relikt: D8 [Strahlend]")  # game text

#: The inventory's small catalogue: the database's parts and relics, the names
#: of the German manifests beside them, and the untracked things among those
#: names.
INVENTORY_PARTS = {
    "/I/AkariusReceiver": ("Akarius Prime Receiver",
                           "Akarius Prime: Geh\u00e4use"),
    "/I/GaraSystemsBlueprint": ("Gara Prime Systems Blueprint",
                                "Gara Prime: Systeme Blaupause"),  # game text
    "/I/BratonStock": ("Braton Prime Stock", "Braton Prime: Schaft"),  # game text
    "/I/SnipetronStock": ("Snipetron Stock", "Snipetron: Schaft"),  # game text
    "/I/SnipetronVandalStock": ("Snipetron Vandal Stock",
                                "Snipetron Vandal: Schaft"),  # game text
}
INVENTORY_RELICS = ("Lith D8 Relic", "Requiem III Relic")
INVENTORY_DECOYS = ("Gara-Helm", "Omni Forma Blaupause",  # game text
                    "Kinetische Siphon-Falle", "Dechiffrierer")  # game text

#: (what a tile reads as, the database's name, the refinement it shows).
TILES = [
    ("Akarius Prime: Geh\u00e4use", "Akarius Prime Receiver", None),
    ("Akarius Prime:\nGehause", "Akarius Prime Receiver", None),
    ("Gara Prime: Systeme Blaupause", "Gara Prime Systems Blueprint",  # game text
     None),
    ("Braton Prime: Schaft [30]", "Braton Prime Stock", None),  # game text
    ("Lith-Relikt: D8", "Lith D8 Relic", None),  # game text
    ("Lith-Relikt: D8 [STRAHLEND]", "Lith D8 Relic", "RADIANT"),  # game text
    ("Lith-Relikt: D8 [\u00dcberragend]", "Lith D8 Relic",  # game text
     "EXCEPTIONAL"),
    ("Requiem-Relikt: III [Intakt]", "Requiem III Relic", "INTACT"),  # game text
]
#: Readings of things that are not tracked: dismissed, not taken for one.
UNTRACKED_TILES = ["Gara-Helm", "Kinetische Siphon-Falle",  # game text
                   "Omni Forma Blaupause"]  # game text
#: Readings that name nothing by themselves.
FRAGMENTS = ["Blaupause", "Prime Blaupause", "20 Blaupause", "Set Teil"]  # game text
#: A tile's text and what is compared: the code of a relic keeps its number, a
#: rank goes.
NORMALISED = [("Lith-Relikt: D8", "Lith Relikt D8"),  # game text
              ("Braton Prime: Schaft [30]", "Braton Prime Schaft")]  # game text
#: The item's name stands apart from the telling word: an untracked thing that
#: holds a tracked name and more, and the frame's own part of it.
QUALIFIED_DECOY = "Gara-Helm"  # game text
QUALIFIED_ITEM = ("Gara", "Gara")
#: The second line of a tile under a built item's name, as a reading returns it,
#: and whether the tile is then accepted as the built item.
SECOND_LINES = [
    (["Gara [30]"], True),
    (["Gara {30]"], True),
    (["Gara", "30]"], True),
    (["Gara 1 '5}", "' x %4"], False),
    (["Gara"], False),
    (["Gara laupause"], False),  # game text
    (["Gara [30]", "Gara Blaupause"], False),  # game text
]
#: An untracked two-line name, and what is left of it when the first line is lost.
TAIL_DECOY = "Beinschienen: Vahd Blaupause"  # game text
TAIL_READING = "Vahd Blaupause"  # game text

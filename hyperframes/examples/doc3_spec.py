"""Long-form #3: "5 People, 1 Frozen Island, 2 Years (True Story)" - Ada Blackjack on Wrangel Island, 1921-23.

Narration lives in doc3_text.py; this file pairs each line with what is on screen. All pictures are public domain / CC0
from Wikimedia Commons (credits.json beside them). F(file, caption, fx, fy, zoom) is a full-screen crop centred on (fx, fy).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import doc3_text as T  # noqa: E402

TITLE = "5 People, 1 Frozen Island, 2 Years (True Story)"
VOICE = "en-US-AndrewNeural"
RATE = "-4%"
CHAPTER_TAG = "Chapter"
OUTRO_CHAPTER = "Would you have walked, or stayed?"


def F(file, caption="", fx=0.5, fy=0.5, zoom=1.0, big=None):
    return ("full", file, caption, (fx, fy, zoom), big)


def E(n, title, where):
    return ("entry", n, title, where)


L = lambda text: ("line", text)  # noqa: E731
Q = lambda text, who: ("quote", text, who)  # noqa: E731
N = lambda big, label: ("fact", big, label)  # noqa: E731

TEAM = "The expedition: Ada Blackjack (front), with Crawford, Knight, Maurer and Galle"

VIS_INTRO = [
    [F("ice_sea.jpg", "The Arctic Ocean"), F("team.jpg", TEAM, 0.5, 0.45, 1.0)],
    [F("team.jpg", TEAM, 0.3, 0.3, 1.5), F("team.jpg", "Ada Blackjack, the expedition's seamstress", 0.42, 0.55, 2.0)],
    [N("2 years", "until a ship came back"), F("ice_lead.jpg", "")],
    [F("ada_winter.jpg", "Ada Blackjack, 1923", 0.5, 0.3, 1.1), F("polar.jpg", "Polar bear on the pack ice")],
    ("title", TITLE),
]

VIS = {
1: [E(1, "The Seamstress From Nome", "Alaska · 1898-1921"),
    [F("nome_beach.jpg", "Nome, Alaska"), N("1898", "Spruce Creek, near Nome")],
    F("nome_street.jpg", "Nome, Alaska"),
    L("Married at 16 · three children · two died"),
    F("ada_bennett.jpg", "Ada Blackjack and her son Bennett, 1923", 0.5, 0.35, 1.1),
    F("ada_bennett.jpg", "Bennett", 0.62, 0.45, 1.6),
    F("nome_steamers.jpg", "The waterfront at Nome"),
    [N("$50", "a month"), L("Seamstress wanted")],
    F("ada_bennett.jpg", "Ada Blackjack", 0.45, 0.25, 1.4)],
2: [E(2, "The Plan", "Nome · September 1921"),
    F("stef.jpg", "Vilhjalmur Stefansson", 0.5, 0.4, 1.0),
    [F("wrangel_sat.jpg", "Wrangel Island from space"), F("map_1916.jpg", "Wrangel Island, map of 1916")],
    F("map_1916.jpg", "Wrangel Island, off the north coast of Siberia", 0.5, 0.5, 1.4),
    [F("stef2.jpg", "Stefansson"), L("The Friendly Arctic")],
    F("tundra.jpg", "Wrangel Island tundra"),
    L("Stefansson stayed behind"),
    [F("seattle_men.jpg", "Crawford, Maurer and Knight in Seattle, 1921", 0.5, 0.4, 1.0), F("galle.jpg", "Milton Galle", 0.5, 0.35, 1.1)],
    F("karluk.jpg", "The Karluk, 1913", big="He'd been here before"),
    L("He was going back anyway."),
    [F("team.jpg", TEAM), F("ada_winter.jpg", "The only woman on the expedition", 0.5, 0.3, 1.1)],
    [F("crawford_vic.jpg", "Allan Crawford and Vic, the expedition cat", 0.5, 0.35, 1.0), F("vic_walrus.jpg", "Vic", 0.5, 0.4, 1.1)],
    N("6 months", "of food"),
    L("A warning, before she left"),
    [F("driftwood.jpg", "Wrangel Island beach"), F("camp_autumn.jpg", "The camp on Wrangel Island")]],
3: [E(3, "The Island's First Ghosts", "The Karluk · 1913-1914"),
    L("1913"),
    F("karluk.jpg", "The Karluk, 1913"),
    F("karluk_ice.jpg", "The Karluk trapped in the ice pack"),
    [F("stef2.jpg", "Stefansson"), L("He never got back on board")],
    L("Some suspected he left on purpose"),
    [N("11 Jan 1914", "the Karluk sinks"), F("karluk_ice.jpg", "", 0.5, 0.5, 1.5)],
    F("ice_lead.jpg", "The march across the ice"),
    [N("17", "reached Wrangel Island"), F("rodgers.jpg", "Karluk survivors' camp, Wrangel Island, 1914")],
    [F("karluk_survivors.jpg", "Captain Bartlett (centre) with Karluk survivors"), L("Bartlett and Kataktovik walk to Siberia")],
    F("rodgers.jpg", "The Karluk camp on Wrangel Island, 1914", 0.5, 0.5, 1.3),
    [F("king_winge.jpg", "The King & Winge brings the survivors out, September 1914"), N("11", "dead")],
    F("karluk_survivors.jpg", "Karluk survivors aboard the Bear, 1914", 0.6, 0.5, 1.3),
    L("Seven years later, he went back")],
4: [E(4, "The First Winter", "Wrangel Island · 1921-22"),
    [F("walrus_cut.jpg", "Crawford and Maurer cutting up a walrus"), F("three_hunt.jpg", "Crawford, Maurer and Galle going hunting")],
    F("camp_autumn.jpg", "Ada Blackjack by the main tent", 0.5, 0.5, 1.4),
    F("polar2.jpg", "Polar bear"),
    L("November 1921: tied to the flagpole"),
    L("Threats, and mockery"),
    [F("ada_winter.jpg", "Ada in the furs she sewed", 0.5, 0.22, 1.0), F("shelter.jpg", "Shelter against the wind")],
    [F("aurora.jpg", "The polar night"), N("-50°", "winter on Wrangel Island")],
    F("maurer_watch.jpg", "Maurer watching for a ship, 1922", 0.5, 0.4, 1.0)],
5: [E(5, "The Ship That Didn't Come", "Summer 1922"),
    F("maurer_watch.jpg", "Watching for the ship, 1922", 0.5, 0.45, 1.3),
    L("No ship."),
    [L("The Teddy Bear"), F("ice_sea.jpg", "The ice never broke up")],
    L("Moscow claims the island"),
    F("dory_dogs.jpg", "The dory and the dogs, spring 1922"),
    L("A second winter"),
    [F("fox.jpg", "Arctic fox"), F("seal.jpg", "Bearded seal")],
    F("seattle_men.jpg", "Lorne Knight (right), 1921", 0.82, 0.42, 1.9)],
6: [E(6, "Into the Ice", "January 1923"),
    [F("knight_tusk.jpg", "Lorne Knight on Wrangel Island", 0.5, 0.35, 1.0), L("Scurvy")],
    L("Ada had it too"),
    [F("map_1916.jpg", "Siberia lies to the south", 0.5, 0.5, 1.0), N("~90 miles", "of frozen sea to Siberia")],
    F("three_hunt.jpg", "Crawford, Maurer and Galle"),
    F("karluk_survivors.jpg", "Bartlett had walked to Siberia in 1914", 0.5, 0.5, 1.2),
    F("camp_autumn.jpg", "The camp", 0.5, 0.5, 1.2),
    [N("28 Jan 1923", "the three men leave"), F("ice_lead.jpg", "")],
    F("ice_sea.jpg", "", big="Never seen again"),
    L("No sled. No body. No note."),
    F("ada_winter.jpg", "Ada Blackjack", 0.5, 0.3, 1.2)],
7: [E(7, "The Nurse", "February-June 1923"),
    N("5 months", "keeping Knight alive"),
    F("shelter.jpg", "The camp"),
    [F("ada_blubber.jpg", "Ada Blackjack at work", 0.5, 0.4, 1.0), L("She taught herself to shoot")],
    [F("fox.jpg", "White fox"), F("ada_blubber.jpg", "", 0.5, 0.6, 1.4)],
    F("seattle_men.jpg", "Lorne Knight", 0.82, 0.42, 1.9),
    L("Constant criticism"),
    L("Ada's diary · April 1923"),
    Q("...for my only son.", "Ada Blackjack's diary, April 1923"),
    Q("...nothing but raven track", "Ada Blackjack's diary, May 1923"),
    N("23 June 1923", "Lorne Knight dies"),
    L("Typed on Milton Galle's typewriter"),
    L("A wall of boxes"),
    [F("vic_walrus.jpg", "Vic", 0.5, 0.4, 1.1), F("camp_autumn.jpg", "", 0.6, 0.5, 1.5)]],
8: [E(8, "Alone", "June-August 1923"),
    F("ada_winter.jpg", "Ada Blackjack", 0.5, 0.35, 1.0, big="The only one left"),
    [F("wrangel_sat.jpg", "Wrangel Island"), L("No radio. No boat. No ship.")],
    F("polar.jpg", "Polar bear"),
    [L("A lookout on the tent"), F("polar2.jpg", "")],
    F("driftwood.jpg", "Driftwood on the Wrangel beach"),
    [F("fox.jpg", "Arctic fox"), F("seal.jpg", "Seal")],
    [F("sled_boat.jpg", "Converting a sled into a boat", 0.5, 0.35, 1.0), F("umiak.jpg", "A skin boat", 0.5, 0.35, 1.0)],
    F("ada_blubber.jpg", "Ada Blackjack scraping a skin", 0.5, 0.45, 1.1),
    F("ada_winter.jpg", "Ada Blackjack", 0.5, 0.3, 1.3)],
9: [E(9, "The Ship in the Fog", "20 August 1923"),
    N("20 Aug 1923", "Wrangel Island"),
    F("ice_sea.jpg", ""),
    L("The schooner Donaldson"),
    F("driftwood.jpg", "The beach"),
    L("Where are the others?"),
    [F("three_hunt.jpg", "Crawford, Maurer, Galle"), F("knight_tusk.jpg", "Knight", 0.5, 0.35, 1.0)],
    F("ada_vic.jpg", "Ada Blackjack and Vic aboard the Donaldson", 0.5, 0.18, 1.0, big="The only one left"),
    L("She could have lasted another year"),
    F("grave.jpg", "Ada Blackjack at the grave of Lorne Knight"),
    F("ada_vic.jpg", "Ada and Vic, 1923", 0.5, 0.22, 1.3)],
10: [E(10, "After the Island", "1923-1983"),
     L("The female Robinson Crusoe"),
     F("ada_bennett.jpg", "Ada Blackjack, 1923", 0.5, 0.3, 1.2),
     L("Her own diary says the opposite"),
     L("Paid less than promised"),
     [F("seattle.jpg", "Seattle (archive photo)"), F("ada_bennett.jpg", "Ada and Bennett", 0.5, 0.28, 1.0)],
     [N("1924", "the Soviet Union takes Wrangel Island"), F("wrangel_sat.jpg", "Wrangel Island, Russia")],
     F("map_1916.jpg", "Never Canadian. Never British.", 0.5, 0.5, 1.2),
     F("team.jpg", TEAM, 0.5, 0.45, 1.0, big="Four men died"),
     F("stef.jpg", "Vilhjalmur Stefansson", 0.5, 0.4, 1.1),
     L("Another son: Billy"),
     L("Ten years apart from her sons"),
     F("ada_bennett.jpg", "Bennett", 0.6, 0.38, 1.6),
     N("1983", "Palmer, Alaska · aged 85"),
     Q("Heroine, Wrangel Island Expedition", "her headstone")],
}

VIS_OUTRO = [F("ada_vic.jpg", "Ada Blackjack and Vic, 1923", 0.5, 0.18, 1.0),
             [F("ice_lead.jpg", "The ice"), F("camp_autumn.jpg", "The camp")],
             ("title", "A new strange true story every week")]


def _pair(texts, vis, where):
    assert len(texts) == len(vis), (where, len(texts), len(vis))
    return list(zip(texts, vis))


INTRO = _pair(T.INTRO, VIS_INTRO, "intro")
ENTRIES = [_pair(T.ENTRIES[n], VIS[n], n) for n in range(1, 11)]
OUTRO = _pair(T.OUTRO, VIS_OUTRO, "outro")

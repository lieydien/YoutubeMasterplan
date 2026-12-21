"""Long-form #2: "15 Historical Coincidences So Strange They Sound Made Up".

Narration lives in doc2_text.py; this file pairs each line with what is on screen. A visual may be a list of
visuals that share the line's time. F(file, caption, fx, fy, zoom) is a full-screen crop of an archive picture
centred on (fx, fy); all pictures are public domain / CC0 from Wikimedia Commons (credits.json beside them).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import doc2_text as T  # noqa: E402

TITLE = "15 Historical Coincidences So Strange They Sound Made Up"
VOICE = "en-US-AndrewNeural"
RATE = "-4%"
OUTRO_CHAPTER = "Which one was more than a coincidence?"


def F(file, caption="", fx=0.5, fy=0.5, zoom=1.0, big=None):
    return ("full", file, caption, (fx, fy, zoom), big)


def E(n, title, where):
    return ("entry", n, title, where)


L = lambda text: ("line", text)  # noqa: E731
Q = lambda text, who: ("quote", text, who)  # noqa: E731
N = lambda big, label: ("fact", big, label)  # noqa: E731

VIS_INTRO = [
    [F("robert_lincoln.jpg", "Robert Todd Lincoln, the president's eldest son", 0.5, 0.3, 1.2),
     F("edwin_booth.jpg", "Edwin Booth, actor", 0.5, 0.3, 1.2)],
    [F("jw_booth.jpg", "John Wilkes Booth", 0.5, 0.3, 1.2, big="His brother killed Lincoln"),
     F("fords.jpg", "Ford's Theatre, 14 April 1865")],
    Q("That was a narrow escape, Mr. Booth.", "Robert Lincoln's account, 1909"),
    [F("captrafalgar.jpg", "SMS Cap Trafalgar, 1914"), F("futility.jpg", "Futility, 1898", 0.5, 0.4, 1.0),
     F("hiroshima_cloud.jpg", "Hiroshima, 6 August 1945")],
    ("title", TITLE),
]

VIS = {
1: [E(1, "The Man Who Couldn't Escape the War", "Virginia · 1861-1865"),
    F("mclean_manassas.jpg", "McLean's first house, near Manassas, Virginia"),
    [F("bullrun.jpg", "First Battle of Bull Run, July 1861"), F("mclean_manassas.jpg", "General Beauregard's headquarters", 0.5, 0.5, 1.4)],
    F("appomattox_today.jpg", "Appomattox Court House, Virginia"),
    F("mclean_appomattox.jpg", "The McLean house, Appomattox, 1865", big="Appomattox Court House"),
    [F("mclean_appomattox.jpg", "The McLean house, Appomattox, 1865", 0.5, 0.55, 1.3), N("9 April 1865", "the meeting")],
    [F("surrender_parlor.jpg", "Lee surrenders to Grant in McLean's parlour"), F("surrender_painting.jpg", "Lee and Grant in the McLean parlour (painting)")],
    F("parlor_today.jpg", "The parlour today (furniture reconstructed)"),
    Q("The war began in my front yard and ended in my front parlour.", "attributed to Wilmer McLean - unproven")],
2: [E(2, "The Ship That Met Itself", "South Atlantic · 1914"),
    F("captrafalgar.jpg", "Cap Trafalgar, German liner, 1914"),
    [F("captrafalgar2.jpg", "Cap Trafalgar: three funnels"), F("carmania.jpg", "RMS Carmania: two funnels")],
    [L("Trindade Island · 14 September 1914"), L("Smoke on the horizon")],
    F("carmania.jpg", "The real Carmania", big="The real one"),
    F("carmania_armed.jpg", "HMS Carmania, armed merchant cruiser", 0.5, 0.5, 1.2),
    [F("battle_trindade.jpg", "Carmania sinks Cap Trafalgar, 14 September 1914"), F("battle_trindade.jpg", "", 0.4, 0.5, 1.5)],
    L("Myth: the Carmania was disguised too.")],
3: [E(3, "Two Telephones, One Morning", "Washington · 1876"),
    N("14 Feb 1876", "U.S. Patent Office, Washington"),
    F("bell.jpg", "Alexander Graham Bell", 0.5, 0.3, 1.1),
    [F("gray_notebook.jpg", "Elisha Gray's drawing of a telephone, 11 February 1876"), L("Elisha Gray")],
    [F("bell_patent.jpg", "Bell's patent drawing"), F("gray_caveat.jpg", "Bell's notes and Gray's caveat compared")],
    L("Who was first? Still argued."),
    Q("Mr. Watson, come here. I want to see you.", "Alexander Graham Bell, 10 March 1876"),
    [F("bell_phone.jpg", "Bell opens the New York-Chicago line, 1892"), N("4-3", "Supreme Court, 1888")]],
4: [E(4, "December the Twentieth", "Colorado River · 1922 / 1935"),
    [L("J. G. Tierney · 20 December 1922"), F("hoover_adams.jpg", "Black Canyon, the Colorado River", 0.5, 0.7, 1.2)],
    L("Often listed as the first death"),
    [F("highscalers.jpg", "High-scalers on the canyon walls"), F("dam_workers.jpg", "Hoover Dam workers")],
    [F("towers_build.jpg", "The intake towers under construction, 1934"), F("tower_1934.jpg", "Intake tower, 1934")],
    [N("20 Dec 1935", "Patrick Tierney - his son"), F("hoover_1935.jpg", "Hoover Dam, 1935")],
    L("Another man drowned months earlier."),
    F("hoover_adams.jpg", "Myth: no one is buried in the concrete")],
5: [E(5, "The Man Who Came In With a Comet", "Missouri · 1835-1910"),
    F("halley_1835.jpg", "Looking at Halley's Comet, 1835"),
    [N("30 Nov 1835", "Samuel Clemens is born"), F("twain.jpg", "Mark Twain", 0.5, 0.3, 1.2)],
    [F("twain_1909.jpg", "Mark Twain, 1909", 0.5, 0.35, 1.1),
     Q("I came in with Halley's Comet... I expect to go out with it.", "Mark Twain, 1909")],
    Q("They came in together, they must go out together.", "Mark Twain, 1909"),
    [F("halley_1910.jpg", "Halley's Comet, 1910"), N("20 April 1910", "the comet's closest pass to the sun")],
    N("21 April 1910", "Mark Twain dies"),
    [F("comet_seekers.jpg", "Waiting for Halley's Comet, 1910"), F("comet_ad.jpg", "Comet fever in the adverts, 1910")]],
6: [E(6, "The Moons Nobody Had Seen", "1726 / 1877"),
    [F("swift.jpg", "Jonathan Swift", 0.5, 0.3, 1.1), F("laputa.jpg", "The flying island of Laputa")],
    Q("Two lesser stars, or satellites, which revolve about Mars.", "Gulliver's Travels, 1726"),
    L("Mars had no known moons."),
    [N("1877", "151 years later"), F("asaph_hall.jpg", "Asaph Hall, astronomer", 0.5, 0.3, 1.1)],
    [F("phobos.jpg", "Phobos: under 8 hours"), F("deimos.jpg", "Deimos: about 30 hours")],
    L("Two. Small. Close. Fast."),
    L("Earth: 1 moon · Mars: 2? · Jupiter: 4"),
    F("phobos.jpg", "Stickney crater, Phobos")],
7: [E(7, "The Crossword That Knew About D-Day", "England · 1944"),
    F("eisenhower.jpg", "Eisenhower with paratroopers, June 1944"),
    [F("crossword.jpg", "Daily Telegraph crossword, May 1944"), N("UTAH", "a landing beach")],
    [N("OMAHA", "a landing beach"), F("omaha.jpg", "Omaha Beach, 6 June 1944")],
    [N("OVERLORD", "the whole invasion"), F("mulberry.jpg", "Mulberry harbour, Arromanches"), N("NEPTUNE", "the naval plan")],
    L("Leonard Dawe · headmaster"),
    L("Verdict: coincidence"),
    F("dday_british.jpg", "British troops, 6 June 1944"),
    F("utah.jpg", "Utah Beach, 6 June 1944", big="Known by schoolboys?")],
8: [E(8, "The First and the Last", "Mons, Belgium · 1914-1918"),
    [F("mons_1914.jpg", "British cavalry near Mons, August 1914"), N("21 Aug 1914", "Private John Parr")],
    L("Grave says 20 · really 17"),
    N("700,000+", "British servicemen killed"),
    [N("11 Nov 1918", "Private George Ellison"), F("mons_1914.jpg", "Mons", 0.5, 0.5, 1.4)],
    [F("armistice_london.jpg", "London, 11 November 1918"), F("armistice_us.jpg", "The Armistice, 11 November 1918")],
    [F("mons_town.jpg", "British soldiers in Mons, 22 August 1914"), L("St Symphorien Military Cemetery")],
    L("Parr and Ellison: a few steps apart")],
9: [E(9, "The Tomb That Should Have Stayed Shut", "Samarkand · 1941"),
    [F("timur.jpg", "Timur (Tamerlane)", 0.5, 0.35, 1.0), F("timur_tomb.jpg", "Timur's tomb, Gur-e-Amir, Samarkand")],
    [N("June 1941", "Soviet team opens the tomb"), F("timur_crypt.jpg", "The crypt under the Gur-e-Amir")],
    L("The skeleton was lame."),
    [N("22 June 1941", "Germany invades the Soviet Union"), F("barbarossa.jpg", "The German invasion, 1941"), F("barbarossa_tank.jpg", "")],
    F("stalingrad.jpg", "German prisoners at Stalingrad, 1943"),
    L("No proof of a written curse."),
    F("timur_tomb.jpg", "", 0.5, 0.5, 1.3)],
10: [E(10, "The Number Plate", "Sarajevo · 1914"),
     F("ff_sarajevo.jpg", "Franz Ferdinand in Sarajevo, 28 June 1914"),
     F("ff_car.jpg", "Leaving the town hall, minutes before the shooting"),
     [F("ff_assassination.jpg", "The shooting, as a French paper drew it"), F("princip.jpg", "Gavrilo Princip", 0.5, 0.35, 1.1)],
     L("Within weeks: war"),
     [F("ffcar.jpg", "The Archduke's car, Sarajevo, 28 June 1914"), N("A III 118", "the number plate")],
     N("A · 11 · 11 · 18", "Armistice · 11 November 1918"),
     F("armistice_paris.jpg", "Paris, 11 November 1918")],
11: [E(11, "The Name in the Lifeboat", "1838 / 1884"),
     F("poe.jpg", "Edgar Allan Poe", 0.5, 0.3, 1.1),
     [F("pym.jpg", "The Narrative of Arthur Gordon Pym"), L("Richard Parker")],
     [F("openboat.jpg", "A small boat in a storm (painting)"), N("1884", "the Mignonette sinks")],
     L("The youngest was seventeen."),
     N("RICHARD PARKER", "cabin boy, aged 17"),
     F("openboat.jpg", "", 0.3, 0.5, 1.5),
     L("Necessity is no defence to murder."),
     L("Life of Pi: the tiger's name")],
12: [E(12, "The Novel That Sank the Titanic", "1898 / 1912"),
     [F("robertson.jpg", "Morgan Robertson", 0.5, 0.3, 1.1), F("futility.jpg", "Futility, 1898")],
     F("iceberg.jpg", "\"Unsinkable\" · April · North Atlantic"),
     N("TITAN", "the ship in the novel"),
     [F("titanic.jpg", "RMS Titanic, April 1912"), F("titanic_sinking.jpg", "Titanic sinking, painting by Willy Stöwer")],
     [N("800 ft", "Titan"), N("882 ft", "Titanic")],
     L("Titan: 13 survivors · 1912 reissue changed details"),
     F("robertson.jpg", "Morgan Robertson", 0.5, 0.3, 1.3)],
13: [E(13, "The Fourth of July", "Massachusetts & Virginia · 1826"),
     [F("adams.jpg", "John Adams", 0.5, 0.35, 1.1), F("jefferson.jpg", "Thomas Jefferson", 0.5, 0.35, 1.1)],
     L("1812-1826: 150+ letters"),
     F("declaration.jpg", "The Declaration of Independence, by John Trumbull"),
     [N("4 July 1826", "Jefferson dies"), F("jefferson.jpg", "", 0.5, 0.35, 1.3)],
     [F("adams.jpg", "", 0.5, 0.35, 1.3), Q("Thomas Jefferson survives.", "John Adams, 4 July 1826")],
     F("declaration.jpg", "", 0.5, 0.5, 1.3, big="Fifty years to the day"),
     [F("monroe.jpg", "James Monroe", 0.5, 0.35, 1.1), N("4 July 1831", "Monroe dies")]],
14: [E(14, "The Man Who Went Home", "Hiroshima & Nagasaki · 1945"),
     [L("Tsutomu Yamaguchi · engineer"), N("6 Aug 1945", "Hiroshima")],
     F("hiroshima_cloud.jpg", "Hiroshima, 6 August 1945"),
     F("hiroshima_ruins.jpg", "Hiroshima, 1945"),
     F("nagasaki_yard.jpg", "Mitsubishi shipyard, Nagasaki", big="Home was Nagasaki"),
     [N("9 Aug 1945", "Nagasaki"), F("nagasaki_cloud.jpg", "Nagasaki, 9 August 1945")],
     F("two_clouds.jpg", "Hiroshima (left) and Nagasaki (right)"),
     [F("nagasaki_ruins.jpg", "Nagasaki, 1945"), L("Officially recognised for both: 2009")],
     L("Died 2010, aged 93")],
15: [E(15, "Lincoln, and Booth", "Jersey City · 1863-64"),
     [F("nyc_map_1862.jpg", "Jersey City, across the river from New York (1862 map)"), L("Jersey City · 1863 or 1864")],
     F("robert_lincoln.jpg", "Robert Todd Lincoln", 0.5, 0.3, 1.1),
     L("Between the platform and the train"),
     F("edwin_hamlet.jpg", "Edwin Booth as Hamlet"),
     Q("That was a narrow escape, Mr. Booth.", "Robert Lincoln"),
     [F("edwin_booth.jpg", "Edwin Booth", 0.5, 0.3, 1.1), F("jw_booth.jpg", "John Wilkes Booth, his brother", 0.5, 0.3, 1.1)],
     [F("fords.jpg", "Ford's Theatre, 14 April 1865"), F("abraham_lincoln.jpg", "Abraham Lincoln, 1863", 0.5, 0.3, 1.1)],
     [N("1881", "Garfield is shot"), F("mckinley_shot.jpg", "Plaque where McKinley was shot, Buffalo, 1901")],
     F("rtl_1922.jpg", "Robert Lincoln (right), 1922")],
}

VIS_OUTRO = [L("15 coincidences."), L("Which one was more than a coincidence?"), ("title", "New strange true history every week")]


def _pair(texts, vis, where):
    assert len(texts) == len(vis), (where, len(texts), len(vis))
    return list(zip(texts, vis))


INTRO = _pair(T.INTRO, VIS_INTRO, "intro")
ENTRIES = [_pair(T.ENTRIES[n], VIS[n], n) for n in range(1, 16)]
OUTRO = _pair(T.OUTRO, VIS_OUTRO, "outro")

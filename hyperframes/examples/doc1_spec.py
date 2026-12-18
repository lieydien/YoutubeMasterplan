"""Long-form #1: "17 Historical Events That Sound Fake (But Actually Happened)".

Each entry is a list of beats: (spoken text, visual). Visual kinds:
  ("entry", n, title, place_year)     numbered chapter card
  ("fact", big, label)                huge number + one-line label
  ("quote", text, who)                quotation card
  ("line", text)                      one key phrase, large
  ("image", file, caption, credit)    archive photo (falls back to "line" with the caption if missing)
Facts checked against standard references; disputed details are worded as disputed in the narration.
"""

TITLE = "17 Historical Events That Sound Fake (But Actually Happened)"
VOICE = "en-US-AndrewNeural"
RATE = "-4%"

INTRO = [
    ("In 1932, the Australian army went to war against a flock of birds. And the birds won.",
     ("image", "emu_war.jpg", "Western Australia, 1932", "Public domain")),
    ("That is not a joke. It is in the government's own records.",
     ("line", "It's in the official records.")),
    ("In the next twenty minutes you'll see a flood made of beer, a pope put on trial after he was dead, "
     "and a soldier who kept fighting the Second World War until 1974.",
     ("line", "A flood of beer. A dead pope on trial. A war that never ended.")),
    ("Seventeen events that sound completely made up. Every one of them really happened. "
     "And the last one is the hardest to believe.",
     ("title", TITLE)),
]

ENTRIES = [
  # 1 ---------------------------------------------------------------------------------------------
  [("Number one. The Great Emu War.", ("entry", 1, "The Great Emu War", "Western Australia · 1932")),
   ("After the First World War, Australia gave thousands of veterans land to farm wheat in the west. "
    "Then, in 1932, around twenty thousand emus arrived and started eating the crops.",
    ("image", "emu.jpg", "Emus coming to drink, Western Australia, 1932", "Public domain")),
   ("The farmers asked for help, and the government sent the army: Major Meredith, two soldiers, "
    "two machine guns, and ten thousand rounds of ammunition.",
    ("fact", "2 machine guns", "versus about 20,000 emus")),
   ("It did not go to plan. The emus split into small groups and ran in every direction. "
    "The guns jammed. When the soldiers mounted a gun on a truck, the truck couldn't keep up.",
    ("line", "The emus split up. The guns jammed.")),
   ("By the end, the army had fired nearly ten thousand rounds and counted fewer than a thousand birds. "
    "About ten bullets for every emu.",
    ("fact", "~10 bullets", "for every emu, by the army's own count")),
   ("Major Meredith said that if he had a division of soldiers who could take bullets like these birds, "
    "he could face any army in the world. The emus kept the wheat.",
    ("quote", "They can face machine guns with the invulnerability of tanks.", "Major G. P. W. Meredith, 1932"))],

  # 2 ---------------------------------------------------------------------------------------------
  [("Number two. The town that couldn't stop dancing.", ("entry", 2, "The Dancing Plague", "Strasbourg · 1518")),
   ("In July 1518, a woman stepped into a street in Strasbourg and began to dance. "
    "There was no music. She kept going for days.",
    ("image", "dancing_plague.jpg", "Pilgrimage to Molenbeek, after Pieter Bruegel", "Public domain")),
   ("Within weeks, dozens of people had joined her. Some accounts say hundreds.",
    ("fact", "Hundreds", "of people dancing in the streets, by some accounts")),
   ("The city's doctors decided the cause was hot blood, and that the cure was more dancing. "
    "So the council cleared out halls, built a stage, and hired musicians to keep them going.",
    ("line", "The cure? More dancing.")),
   ("It made things worse. Some chronicles say dancers collapsed from exhaustion, "
    "though historians still argue about how many, if any, actually died.",
    ("line", "Some collapsed. Historians still argue how many.")),
   ("In the end, the dancers were taken to a mountain shrine to pray, and slowly it stopped. "
    "Today, most historians think it was a mass panic, brought on by famine, disease and fear.",
    ("line", "A whole town, caught in a panic."))],

  # 3 ---------------------------------------------------------------------------------------------
  [("Number three. A wave of molasses.", ("entry", 3, "The Great Molasses Flood", "Boston · 1919")),
   ("On January 15th, 1919, in Boston's North End, a giant steel tank full of molasses burst open.",
    ("image", "molasses_flood.jpg", "The North End after the flood, January 1919", "Public domain")),
   ("It held about eight and a half million litres. The wave that came out was up to seven metres high, "
    "and moved faster than a person could run.",
    ("fact", "8.7 million litres", "of molasses, in one wave")),
   ("It knocked buildings off their foundations and bent the steel of an elevated railway. "
    "People and horses were caught in it, and the thick syrup made rescue almost impossible.",
    ("line", "Thick enough to trap anyone it caught.")),
   ("Twenty-one people died and around a hundred and fifty were hurt.",
    ("fact", "21", "people killed")),
   ("Later, a court found the tank had been badly built and never properly tested. It leaked so much "
    "that it was painted brown to hide the leaks. Locals said that on hot days, the North End smelled "
    "of molasses for decades.",
    ("line", "Painted brown, to hide the leaks."))],

  # 4 ---------------------------------------------------------------------------------------------
  [("Number four. Boston wasn't the first city to drown in something strange.",
    ("entry", 4, "The London Beer Flood", "London · 1814")),
   ("In October 1814, at the Horse Shoe Brewery near Tottenham Court Road, "
    "an enormous wooden vat full of beer gave way.",
    ("image", "beer_flood.jpg", "Meux's Horse Shoe Brewery, Tottenham Court Road", "Public domain")),
   ("It set off the vats beside it. More than a million litres of dark beer smashed through the brewery wall "
    "and into the crowded streets of St Giles, one of London's poorest neighbourhoods.",
    ("fact", "1,000,000+ litres", "of beer, through a brick wall")),
   ("Eight people died, most of them in homes that flooded from below.",
    ("fact", "8", "people killed")),
   ("Later stories say crowds rushed in to drink it. Newspapers at the time describe something quieter: "
    "a grieving street and a rescue. The court called it an act of God, and nobody was blamed.",
    ("line", "Ruled an act of God. Nobody was blamed."))],

  # 5 ---------------------------------------------------------------------------------------------
  [("Number five. The shortest war in history.", ("entry", 5, "The 38-Minute War", "Zanzibar · 1896")),
   ("On August 25th, 1896, the Sultan of Zanzibar died, and his cousin Khalid took the palace "
    "without Britain's approval.",
    ("image", "zanzibar.jpg", "The Sultan's palace after the bombardment", "Public domain")),
   ("Britain gave him an ultimatum: step down by nine o'clock on the morning of the 27th. He refused.",
    ("line", "Deadline: 9:00 a.m.")),
   ("At two minutes past nine, British warships opened fire on the palace. "
    "By around twenty to ten, the flag came down and it was over.",
    ("fact", "38 minutes", "from the first shot to the ceasefire")),
   ("It's often called the shortest war ever recorded: somewhere between thirty-eight and forty-five minutes. "
    "But it wasn't harmless. Around five hundred people on the Zanzibari side were killed or wounded.",
    ("fact", "~500", "Zanzibari casualties. One British sailor wounded.")),
   ("Khalid escaped to the German consulate and lived in exile. The war was over before most people's lunch.",
    ("line", "Over before lunch."))],

  # 6 ---------------------------------------------------------------------------------------------
  [("Number six. Two empires, one pig.", ("entry", 6, "The Pig War", "San Juan Island · 1859")),
   ("In 1859, both the United States and Britain claimed the San Juan Islands, between Washington and Canada.",
    ("image", "san_juan.jpg", "British troops leave San Juan Island, 1872", "Public domain")),
   ("One June morning, an American farmer named Lyman Cutlar found a pig eating his potatoes, and shot it. "
    "The pig belonged to an Irishman who worked for the British Hudson's Bay Company.",
    ("line", "A pig. A potato patch. A gunshot.")),
   ("It escalated fast. The Americans landed soldiers. The British sent warships. "
    "Within weeks, around four hundred and sixty American troops faced five British warships and over two thousand men.",
    ("fact", "2,000+", "British troops, over one pig")),
   ("The British admiral was ordered to land troops. He refused, saying he would not start a war "
    "between two great nations over a squabble about a pig.",
    ("quote", "…a squabble about a pig.", "Rear Admiral Robert Baynes, 1859")),
   ("Both armies then shared the island peacefully for twelve years, until the German Kaiser settled the border. "
    "The only casualty of the whole war was the pig.",
    ("fact", "1", "casualty: the pig"))],

  # 7 ---------------------------------------------------------------------------------------------
  [("Number seven. A trial with a dead defendant.", ("entry", 7, "The Cadaver Synod", "Rome · 897")),
   ("In January of the year 897, Pope Stephen the Sixth ordered the body of the previous pope, "
    "Formosus, to be dug up. He had been dead for months.",
    ("image", "cadaver_synod.jpg", "Pope Formosus and Stephen VI, Jean-Paul Laurens, 1870", "Public domain")),
   ("The corpse was dressed in papal robes, propped up on a throne, and put on trial. "
    "A young deacon stood beside it to answer the questions on the dead man's behalf.",
    ("line", "The defendant had been dead for months.")),
   ("Unsurprisingly, Formosus lost. The court declared his time as pope invalid, cut off the three fingers "
    "he had used to give blessings, and threw the body into the River Tiber.",
    ("fact", "3 fingers", "cut off the corpse as punishment")),
   ("The people of Rome were horrified. Within months, Stephen himself was thrown out, imprisoned, "
    "and strangled in his cell. The church later reversed the verdict.",
    ("line", "Within months, the judge was dead too."))],

  # 8 ---------------------------------------------------------------------------------------------
  [("Number eight. A laugh that spread like a virus.",
    ("entry", 8, "The Tanganyika Laughter Epidemic", "Tanganyika · 1962")),
   ("In January 1962, at a girls' boarding school near Lake Victoria, in what is now Tanzania, "
    "three students started laughing and couldn't stop.",
    ("line", "Three girls started laughing. They couldn't stop.")),
   ("Within weeks, ninety-five of the school's hundred and fifty-nine pupils had it. "
    "The attacks lasted hours, sometimes days, with crying and fainting between them.",
    ("fact", "95 of 159", "pupils affected")),
   ("The school had to close. The girls went home, and the laughter went with them, into nearby villages "
    "and other schools.",
    ("line", "The school closed. The laughter spread.")),
   ("Around a thousand people were affected, and more than a dozen schools shut down before it faded out, "
    "many months later. Doctors found no infection and no poison. "
    "Today it's studied as a classic case of mass psychogenic illness: stress, spreading from person to person.",
    ("fact", "~1,000", "people affected. No virus. No poison."))],

  # 9 ---------------------------------------------------------------------------------------------
  [("Number nine. The poet who took a bear to university.", ("entry", 9, "Lord Byron's Bear", "Cambridge · 1807")),
   ("When the poet Lord Byron studied at Trinity College, Cambridge, he wanted to keep his dog. "
    "The college said no. Dogs were not allowed.",
    ("image", "byron.jpg", "Lord Byron, portrait by Richard Westall, 1813", "Public domain")),
   ("So Byron read the rules carefully, noticed they said nothing at all about bears, and brought a tame bear instead.",
    ("line", "The rules banned dogs. Not bears.")),
   ("He wrote about it in a letter to a friend: asked what should be done with the bear, "
    "he said it should sit for a fellowship. In other words, the bear could become a professor.",
    ("quote", "…he should sit for a fellowship.", "Lord Byron, letter, 1807")),
   ("It's a strange little story. Remember Byron, though. He shows up again later in this list, "
    "in a much darker summer.",
    ("line", "Remember Byron. He comes back."))],

  # 10 --------------------------------------------------------------------------------------------
  [("Number ten. The day it rained meat.", ("entry", 10, "The Kentucky Meat Shower", "Kentucky · 1876")),
   ("On March 3rd, 1876, a woman in Bath County, Kentucky, was making soap outside when chunks of meat "
    "started falling from a clear sky.",
    ("line", "A clear sky. Then: meat.")),
   ("For several minutes, flakes of raw meat, some as big as a few centimetres across, "
    "covered an area about the size of a football pitch.",
    ("fact", "~100 metres", "of ground covered in meat")),
   ("Two local men were brave enough to taste it. One thought it was mutton. The other said venison.",
    ("line", "Two men tasted it.")),
   ("Scientists who examined samples found lung tissue and cartilage. "
    "The most popular explanation came from a local doctor: a flock of vultures overhead, "
    "throwing up their last meal all at once, as vultures sometimes do when startled.",
    ("line", "Best explanation: startled vultures."))],

  # 11 --------------------------------------------------------------------------------------------
  [("Number eleven. The chicken that lived without a head.",
    ("entry", 11, "Mike the Headless Chicken", "Colorado · 1945")),
   ("In September 1945, a farmer in Fruita, Colorado, named Lloyd Olsen went to prepare a chicken for dinner. "
    "He swung the axe, and the chicken walked away.",
    ("line", "The axe fell. The chicken walked away.")),
   ("The blade had missed the jugular vein and left most of the brain stem, which controls breathing and heartbeat. "
    "So Mike kept going: walking, balancing on a perch, even trying to crow.",
    ("line", "The brain stem survived. So did Mike.")),
   ("Olsen fed him with an eyedropper, straight into his throat. Mike became famous, toured the country "
    "and appeared in Life magazine.",
    ("fact", "18 months", "alive without a head")),
   ("He lived for eighteen months, until he choked one night in a motel in Arizona. "
    "Today, Fruita still holds a festival every year in his honour.",
    ("line", "His town still throws him a festival."))],

  # 12 --------------------------------------------------------------------------------------------
  [("Number twelve. An iron bar through the head.", ("entry", 12, "Phineas Gage", "Vermont · 1848")),
   ("In September 1848, Phineas Gage was a railway foreman in Vermont, packing explosives into a rock "
    "with an iron rod over a metre long.",
    ("image", "gage.jpg", "Phineas Gage holding the iron rod", "Public domain")),
   ("The powder went off. The rod shot up through his left cheek, behind his eye, and out the top of his skull. "
    "It landed about twenty-five metres away.",
    ("fact", "6 kg", "iron rod, straight through his skull")),
   ("Gage was knocked over, and then sat up and talked. He rode to town sitting upright in an ox cart, "
    "and told the doctor, by one account, that there was business enough for him.",
    ("line", "He sat up, and talked.")),
   ("He survived another eleven years, and even worked as a stagecoach driver in Chile. "
    "But friends said his personality changed. His case taught doctors that the front of the brain "
    "shapes who we are.",
    ("line", "His case changed how doctors see the brain."))],

  # 13 --------------------------------------------------------------------------------------------
  [("Number thirteen. The baboon who worked on the railway.",
    ("entry", 13, "Jack the Signalman", "South Africa · 1880s")),
   ("In the 1880s, James Wide worked for the railway in South Africa until an accident cost him both legs.",
    ("image", "jack.jpg", "James Wide and Jack", "Public domain")),
   ("To keep his job as a signalman, he bought a baboon named Jack and trained him to push his wheelchair "
    "and pull the signal levers for passing trains.",
    ("line", "He trained Jack to pull the signal levers.")),
   ("When railway officials found out, they were alarmed. So they tested Jack. "
    "He passed, and the railway gave him a job.",
    ("line", "Jack passed the test.")),
   ("The story goes that Jack was paid twenty cents a day, and half a bottle of beer every week. "
    "In nine years at the signal box, he never made a single mistake.",
    ("fact", "9 years", "on the job. Zero mistakes."))],

  # 14 --------------------------------------------------------------------------------------------
  [("Number fourteen. Life on the Moon, reported as news.",
    ("entry", 14, "The Great Moon Hoax", "New York · 1835")),
   ("In August 1835, the New York Sun newspaper ran a series of stories saying a famous astronomer, "
    "Sir John Herschel, had found life on the Moon.",
    ("image", "moon_hoax.jpg", "'Lunar animals and other objects', lithograph, 1835", "Public domain")),
   ("They described forests, beaches, blue unicorns, beavers that walked on two legs, "
    "and people with bat wings, flying over the lakes.",
    ("line", "Unicorns. Walking beavers. Bat-people.")),
   ("The articles claimed to come from a respected science journal. That journal had stopped publishing years earlier.",
    ("line", "The source didn't exist anymore.")),
   ("Herschel was real, and really was in South Africa with a giant telescope, but he had nothing to do with it. "
    "The Sun's sales shot up, and many readers believed every word.",
    ("line", "Many readers believed every word."))],

  # 15 --------------------------------------------------------------------------------------------
  [("Number fifteen. The woman who survived three ships.",
    ("entry", 15, "Violet Jessop", "The Atlantic · 1911 to 1916")),
   ("Violet Jessop worked as a stewardess on ocean liners. In 1911 she was aboard the Olympic "
    "when it collided with a British warship. The Olympic made it back to port.",
    ("image", "jessop.jpg", "Violet Jessop in her nursing uniform", "Public domain")),
   ("The next year, she took a job on the Olympic's sister ship. It was called the Titanic.",
    ("line", "Her next ship: the Titanic.")),
   ("She survived in lifeboat sixteen. Four years later, during the First World War, she was a nurse on a third sister ship, "
    "the Britannic, when it hit a mine and sank.",
    ("fact", "3 ships", "one collision, two sinkings. She survived all of them.")),
   ("As the Britannic went down, she jumped from her lifeboat to escape the ship's propellers and hit her head. "
    "She survived again, and kept working at sea for years afterwards.",
    ("line", "She went back to sea."))],

  # 16 --------------------------------------------------------------------------------------------
  [("Number sixteen. The year summer never came.",
    ("entry", 16, "The Year Without a Summer", "The Northern Hemisphere · 1816")),
   ("In April 1815, Mount Tambora in Indonesia exploded. It was the largest volcanic eruption in recorded history, "
    "and it threw so much ash into the sky that it dimmed the sun around the world.",
    ("image", "tambora.jpg", "Mount Tambora, Sumbawa, Indonesia", "Public domain")),
   ("The next year, 1816, it snowed in New England in June. There was frost in July and August. "
    "Crops failed across Europe, and there were food riots.",
    ("fact", "June 1816", "snow in New England")),
   ("And in Switzerland, endless rain kept a group of friends stuck inside a villa by a lake. "
    "One of them was Lord Byron. Yes, the bear owner.",
    ("image", "byron.jpg", "Lord Byron", "Public domain")),
   ("Byron challenged everyone to write a ghost story. An eighteen-year-old guest named Mary Shelley "
    "came up with a story about a scientist who builds a living man. She called it Frankenstein.",
    ("image", "frankenstein.jpg", "Frontispiece of Frankenstein, 1831", "Public domain"))],

  # 17 --------------------------------------------------------------------------------------------
  [("And number seventeen. The soldier who never stopped fighting.",
    ("entry", 17, "Hiroo Onoda", "Lubang Island, Philippines · 1944 to 1974")),
   ("In December 1944, Lieutenant Hiroo Onoda of the Japanese army was sent to a small island in the Philippines "
    "with one order: never surrender.",
    ("image", "onoda.jpg", "Hiroo Onoda as a young officer", "Public domain")),
   ("The war ended the next year. Leaflets announced it. Onoda decided they were enemy tricks, "
    "and stayed in the jungle with a few other soldiers.",
    ("line", "The war ended. He didn't believe it.")),
   ("Years turned into decades. One by one, his companions died or left. In that time, his group also "
    "killed around thirty people on the island, a part of the story that's often left out.",
    ("fact", "29 years", "in the jungle")),
   ("In 1974, a young Japanese traveller found him. Onoda said he would only surrender if his commanding officer "
    "ordered him to. So Japan flew his old commander to the island, who read him the order in person.",
    ("image", "onoda_surrender.jpg", "Onoda's surrender, March 1974", "Public domain")),
   ("Hiroo Onoda handed over his sword, almost thirty years after the war had ended.",
    ("fact", "1974", "his war finally ended"))],
]

OUTRO = [
    ("Seventeen events, and every one of them documented.",
     ("line", "Every one of them really happened.")),
    ("Which one did you not believe until the end? Tell me in the comments.",
     ("line", "Which one didn't you believe?")),
    ("There's a new list of strange true history on this channel every week. Subscribe, so you don't miss the next one.",
     ("title", "New strange history every week")),
]

# Extra depth (v2, 2026-12-18): first cut ran 14 min; the niche's outliers run 20-35 min.
# {entry number: [(insert before this beat index, text, visual), ...]}
EXTRA = {
 1: [(2, "Emus migrate to the coast after breeding season. That year they found something new waiting for them: "
         "cleared farmland, fresh water dug for the farms, and endless wheat.",
      ("line", "Cleared land. Fresh water. Endless wheat.")),
     (6, "The army pulled out after less than a week, came back when the farmers begged, and pulled out again in December. "
         "When the emus returned in later years, the government tried a bounty instead, paying farmers per bird. "
         "Tens of thousands were claimed. It worked far better than the machine guns.",
      ("line", "A bounty did what the army couldn't."))],
 2: [(5, "Strasbourg wasn't the only town this happened to. Outbreaks of dancing were reported in Europe for centuries, "
         "especially along the river Rhine. 1518 is just the best recorded, with doctors' notes and council records that still survive.",
      ("line", "It happened again and again, for centuries.")),
     (5, "One old theory blames ergot, a mould on rye bread that causes hallucinations. Most historians doubt it now. "
         "Ergot cuts off blood flow to the arms and legs, which would make dancing for days almost impossible.",
      ("line", "Poisoned bread? Probably not."))],
 3: [(1, "Why was there a tank of molasses that size in the middle of a city? It was turned into industrial alcohol, "
         "which was used to make explosives during the First World War.",
      ("image", "molasses_tank.jpg", "The molasses tank, before it burst", "Public domain")),
     (5, "The rescue went on for days. Fireboats sprayed the streets with salt water, "
         "and people said the harbour stayed brown into the summer. "
         "The court case that followed helped change the rules, so engineers had to check and sign off on structures like this.",
      ("line", "It changed the rules on who signs off a building."))],
 4: [(2, "About an hour before, a metal hoop around one of the vats had slipped off. "
         "The clerk who noticed was told it was nothing to worry about.",
      ("line", "An hour earlier, a hoop slipped off.")),
     (4, "Among the dead were a mother and her young daughter, who had been sitting down to tea.",
      ("line", "A mother and daughter, at tea."))],
 5: [(3, "Khalid had a few thousand defenders, some old cannons, and one royal yacht, the Glasgow. "
         "British shells sank it in the harbour, in front of the palace.",
      ("line", "One royal yacht. Sunk in minutes.")),
     (5, "Britain installed a sultan it preferred, and the next year, under British pressure, "
         "slavery was finally abolished in Zanzibar.",
      ("line", "A year later, slavery was abolished there."))],
 6: [(3, "The American officer in charge was Captain George Pickett. A few years later, "
         "he'd lead the most famous charge of the American Civil War, at Gettysburg.",
      ("line", "The officer: George Pickett, later of Gettysburg.")),
     (5, "Today the island is a national historical park. And at the old British camp, park rangers still raise "
         "the British flag every day, one of the very few places the US government does that.",
      ("line", "A US park that still raises the British flag."))],
 7: [(1, "Why would anyone do this? Politics. Formosus had crowned an emperor from a rival family, "
         "and Stephen was backed by the other side. Putting Formosus on trial wiped out everything he'd done.",
      ("line", "Not madness. Politics.")),
     (5, "The story goes that the body washed up on the riverbank and was hidden by a monk. "
         "It was later reburied in Saint Peter's, and a later pope banned putting dead people on trial.",
      ("line", "Afterwards, trials of the dead were banned."))],
 8: [(2, "This wasn't just giggling. Those affected cried, fainted, and had trouble breathing, "
         "and the attacks came back again and again. As far as we know, nobody died.",
      ("line", "Crying. Fainting. Then laughing again.")),
     (4, "Researchers later pointed to stress: strict schools, a country that had just become independent, "
         "and big changes at home. When people are under that kind of pressure, symptoms can spread like a rumour.",
      ("line", "Stress can spread like a rumour."))],
 9: [(4, "The bear was only the beginning. Years later in Italy, his friend Percy Shelley listed Byron's household: "
         "ten horses, eight enormous dogs, three monkeys, five cats, an eagle, a crow and a falcon. "
         "All of them, Shelley wrote, walked around the house as if they owned it.",
      ("line", "10 horses. 8 dogs. 3 monkeys. 5 cats. An eagle.")),
     (4, "And his favourite dog, Boatswain, got a marble monument at Byron's family home, "
         "bigger than most people's graves, with a poem Byron wrote for him.",
      ("line", "His dog got a marble monument."))],
 10: [(3, "At first, one scientist claimed it wasn't meat at all, but a kind of algae that swells up in the rain. "
          "That didn't last. Under the microscope, it was clearly animal tissue.",
       ("line", "Algae? No. Animal tissue.")),
      (5, "One of the samples is still kept in a jar at Transylvania University, in Kentucky. "
          "Yes, that's really its name.",
       ("line", "A sample is still kept in a jar."))],
 11: [(2, "Olsen took Mike to the University of Utah, where scientists examined him and worked out why he'd survived. "
          "A blood clot had stopped him bleeding to death.",
       ("line", "A blood clot saved his life.")),
      (4, "Other farmers tried to copy it with their own chickens. None of them are known to have lasted "
          "anywhere near as long as Mike.",
       ("line", "Copycats tried. None lasted."))],
 12: [(3, "His doctor, John Harlow, cleaned the wound. Weeks later it became infected and Gage nearly died, "
          "but he pulled through.",
       ("line", "An infection nearly killed him. He survived.")),
      (5, "Today, his skull and the iron rod sit side by side at Harvard's medical museum. "
          "And the only known photo of him wasn't identified until 2009.",
       ("line", "His skull and the rod are still on display."))],
 13: [(3, "Train drivers would blow the whistle a set number of times to ask for a track. "
          "Jack learned to count the whistles and pull the matching lever, often before Wide could tell him.",
       ("line", "He counted the whistles.")),
      (5, "Jack died of tuberculosis in 1890. His skull is kept at a museum in South Africa.",
       ("line", "His skull is still kept in a museum."))],
 14: [(4, "The writer was almost certainly a Sun reporter named Richard Adams Locke. "
          "Some think he meant it as a joke on the wild science writing of the time, "
          "which really had claimed the Moon might hold billions of people.",
       ("line", "A joke that a city believed.")),],
 15: [(3, "In her memoir, she said an officer handed her a baby to look after in the lifeboat. "
          "The next morning, on the rescue ship, a woman took the baby from her without a word.",
       ("line", "A stranger's baby, handed to her in the lifeboat.")),
      (5, "Newspapers later called her Miss Unsinkable.",
       ("line", "\u2018Miss Unsinkable\u2019"))],
 16: [(1, "Tens of thousands of people in Indonesia died, from the eruption itself and the famine afterwards. "
          "Estimates run from about seventy thousand to more than ninety thousand.",
       ("fact", "70,000+", "people killed by the eruption and the famine after it")),
      (5, "That same summer, Byron's doctor, John Polidori, wrote The Vampyre, the story that helped create "
          "the modern vampire. Two of fiction's biggest monsters, born because a volcano blocked the sun.",
       ("line", "Frankenstein and the vampire, born the same summer."))],
 17: [(3, "He lived on bananas and coconuts, and cattle taken from local farms. Search parties came looking. "
          "His family left letters and called to him with loudspeakers. He decided all of it was a trap.",
       ("line", "Letters. Loudspeakers. He called it a trap.")),
      (6, "He went home to a Japan he didn't recognise, later raised cattle in Brazil, "
          "and then ran a nature school for children. He died in 2014, at ninety-one.",
       ("line", "He died in 2014, aged 91."))],
}
for _n, _adds in EXTRA.items():
    _e = ENTRIES[_n - 1]
    for _k, (_pos, _t, _v) in sorted(enumerate(_adds), key=lambda a: (-a[1][0], -a[0])):
        _e.insert(_pos, (_t, _v))

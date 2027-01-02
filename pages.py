"""Page definitions for macaotube.org: URLs, titles, search descriptions and the
short written guides shown on each topic page.

Titles use "Macau" (the spelling most English speakers search for); body text
uses "Macao" (the official English spelling). Keep guide text factual and
check any new claim against an official source before adding it.
"""

SITE = 'https://macaotube.org'
NAME = 'MacaoTube'
TAGLINE = 'Discover and Visit Macao'

# Topic name (as produced by rerank.py) -> page
TOPICS = {
    'Travel & sights': {
        'slug': 'travel',
        'title': 'Macau Travel Videos: Things to Do, Sights and City Guides',
        'description': 'The most-watched Macau travel guides, walking tours and vlogs: what to see, where to go and how Macao feels, updated daily.',
        'intro': ("Macao packs a lot into about 33 square kilometres: a Portuguese-era old town on the peninsula, "
                  "the village lanes of Taipa and Coloane, and the resort towers of Cotai in between. These are the travel guides, "
                  "walking tours and first-impression vlogs people watch most, from the bungy jump off Macau Tower to a slow afternoon in Coloane."),
    },
    'Festivals & events': {
        'slug': 'festivals',
        'title': 'Macau Festivals and Events: Light Up Macao, Fireworks, Chinese New Year',
        'description': "Videos of Macao's festivals and big events: Chinese New Year, the International Fireworks Display Contest, the Food Festival, Light Up Macao and more.",
        'intro': ("Macao's year is full of celebrations. Chinese New Year opens it, temple festivals such as A-Ma's birthday and the "
                  "Feast of the Drunken Dragon follow in spring, the International Fireworks Display Contest lights up the harbour in early autumn, "
                  "and the Grand Prix, Food Festival and Light Up Macao close it out. In winter, Light Up Macao, Christmas lights and New Year's Eve "
                  "countdowns fill the calendar. Watch them here before you plan a trip around one."),
    },
    'Food': {
        'slug': 'food',
        'title': 'Macau Food Videos: Egg Tarts, Macanese Cuisine and Street Food',
        'description': 'Where and what to eat in Macao: Portuguese egg tarts, pork chop buns, Macanese cooking, street food and fine dining, in the videos people watch most.',
        'intro': ("Macao was named a UNESCO Creative City of Gastronomy in 2017, and its food is unlike anywhere else. Macanese cooking blends "
                  "Portuguese, Chinese, African and Southeast Asian flavours in dishes like minchi and African chicken. Add Portuguese egg tarts, "
                  "pork chop buns, almond cookies and serradura, plus street snacks and award-winning restaurants in the resorts."),
    },
    'Heritage & history': {
        'slug': 'heritage',
        'title': "Macau History and Heritage Videos: Ruins of St Paul's, Senado Square, A-Ma Temple",
        'description': "Videos on Macao's history and UNESCO-listed heritage: the Ruins of St Paul's, Senado Square, A-Ma Temple, Guia Fortress and the Portuguese era.",
        'intro': ("Portuguese traders settled in Macao in the 1550s, and the city stayed under Portuguese administration until it returned to China "
                  "in 1999. The Historic Centre of Macao, a UNESCO World Heritage Site since 2005, links more than 20 monuments and squares, "
                  "from the A-Ma Temple and Senado Square to the Ruins of St Paul's and the Guia Fortress and lighthouse."),
    },
    'Arts & music': {
        'slug': 'arts',
        'title': 'Macau Arts and Music: Arts Festival, Music Festival, Exhibitions and Opera',
        'description': "Macao's cultural life on video: the Macao Arts Festival, the International Music Festival, exhibitions, Cantonese opera and performances.",
        'intro': ("Macao's cultural calendar includes the Macao Arts Festival in spring and the Macao International Music Festival in autumn, "
                  "along with Cantonese opera, museum exhibitions and street performances. Many of these videos come from the city's own "
                  "cultural channels, so some are in Chinese or Portuguese."),
    },
    'Traditions & local life': {
        'slug': 'local-life',
        'title': 'Local Life in Macau: Taipa Village, Coloane, Temples and Traditions',
        'description': "Everyday Macao beyond the casinos: Taipa Village, Coloane, temples, markets, the Macanese community and local traditions.",
        'intro': ("Beyond the casinos, Macao is a small, close-knit city of temples, street markets, tea houses and old neighbourhoods. "
                  "Look here for Taipa Village and Coloane, the Macanese community and its Patuá language, and the everyday life that locals know best."),
    },
    'Casinos & shows': {
        'slug': 'casinos-shows',
        'title': 'Macau Casinos, Resorts and Shows: Cotai Strip and The House of Dancing Water',
        'description': "Inside Macao's casinos and integrated resorts on the Cotai Strip, plus the shows, from The House of Dancing Water to resort spectacles.",
        'intro': ("Macao is one of the biggest gaming centres in the world, and the integrated resorts of the Cotai Strip have made it an "
                  "entertainment capital too. These videos cover the resorts, the casino floors and shows such as The House of Dancing Water "
                  "at City of Dreams. You must be 21 or older to enter a casino in Macao."),
    },
    'Hotels': {
        'slug': 'hotels',
        'title': 'Macau Hotel Videos: Room Tours and Reviews',
        'description': 'Macau hotel room tours and reviews, from the big Cotai resorts to smaller hotels on the peninsula.',
        'intro': ("From the giant resorts of Cotai to smaller hotels on the peninsula, Macao has places to stay at every budget. "
                  "These room tours and reviews help you choose where to base yourself."),
    },
    'Grand Prix': {
        'slug': 'grand-prix',
        'title': 'Macau Grand Prix Videos: Guia Circuit Onboard Laps, Races and Crashes',
        'description': 'Macau Grand Prix videos: onboard laps of the Guia Circuit, classic races and crashes, the GT World Cup and the Motorcycle Grand Prix.',
        'intro': ("The Macau Grand Prix was first held in 1954 and is now raced each November on the Guia Circuit, a street track whose tight "
                  "corners and close walls make it one of motorsport's most famous. Watch onboard laps, classic moments and the Motorcycle Grand Prix, "
                  "which has been part of the weekend since 1967."),
    },
    'Getting there': {
        'slug': 'getting-there',
        'title': 'How to Get to Macau: Ferry and Bus from Hong Kong, the Bridge and Borders',
        'description': 'Step-by-step videos on getting to Macao: the ferry from Hong Kong, the bus over the Hong Kong-Zhuhai-Macao Bridge, the airport and the borders.',
        'intro': ("Most visitors arrive from Hong Kong, either by ferry, which takes about an hour, or by bus across the Hong Kong-Zhuhai-Macao Bridge, "
                  "which opened in 2018. Macao International Airport and the land borders with Zhuhai complete the picture. "
                  "These videos show each route step by step."),
    },
    'Living there': {
        'slug': 'living',
        'title': 'Living in Macau: Expat Life, Jobs and Cost of Living',
        'description': 'What it is like to live in Macao: expat and resident videos on jobs, housing, the cost of living and settling in.',
        'intro': ("What is daily life like for people who move to Macao? These videos from expats and residents cover jobs, housing, "
                  "the cost of living and what it takes to settle in."),
    },
}

# Section pages: path -> fixed filters and copy
SECTIONS = {
    'home': {
        'path': '/', 'base': {},
        'title': 'MacaoTube: Macao (Macau) on YouTube, Sorted by Topic',
        'h1': 'Macao on YouTube, sorted by topic',
        'description': 'Discover and visit Macao through its most-watched YouTube videos: travel guides, food, festivals, heritage and the Grand Prix, from official channels and independent creators. Updated daily.',
        'intro': 'The most-watched videos about Macao: travel guides, food, festivals, heritage and the Grand Prix, from official channels and independent creators. Updated every day.',
    },
    'videos': {
        'path': '/videos/', 'base': {'format': 'long'},
        'title': 'Macau Videos: Travel Guides, Documentaries and Vlogs',
        'h1': 'Videos', 'description': 'Long-form YouTube videos about Macao: travel guides, documentaries, walking tours and vlogs, ranked and updated daily.',
        'intro': 'Travel guides, documentaries, walking tours and vlogs longer than three minutes.',
    },
    'shorts': {
        'path': '/shorts/', 'base': {'format': 'short'},
        'title': 'Macau Shorts: Quick Videos of Macao',
        'h1': 'Shorts', 'description': 'The most-watched YouTube Shorts about Macao: quick looks at food, sights, shows and festivals.',
        'intro': 'Quick looks at Macao in three minutes or less.',
    },
    'official': {
        'path': '/official/', 'base': {'src': 'official'},
        'title': 'Official Macao Tourism and Culture Videos',
        'h1': 'Official channels', 'description': "Videos from Macao's official tourism and culture channels: festivals, events, heritage and promotional films.",
        'intro': "Festivals, events, heritage and promotional films from Macao's official tourism and culture channels.",
    },
    'creators': {
        'path': '/creators/', 'base': {'src': 'creators'},
        'title': 'Macau Travel Vlogs by Independent Creators',
        'h1': 'Independent creators', 'description': 'English-language Macau travel vlogs, food tours and guides from independent YouTube creators.',
        'intro': 'English-language travel vlogs, food tours and guides from YouTube creators outside government.',
    },
}


def topic_path(topic):
    return f"/topics/{TOPICS[topic]['slug']}/"


# What's on: upcoming events. Confirmed dates use start/end; others give the usual
# timing in `when` and a `sort` date for ordering. An event disappears from the
# site once `end` (or `sort` + 31 days for unconfirmed ones) has passed.
# Sources are kept so dates can be re-checked each year.
EVENTS = [
    {'name': 'Macao International Music Festival', 'start': '2026-10-02', 'end': '2026-11-29',
     'where': 'Venues across the city, including the Macao Cultural Centre',
     'what': 'Two months of classical concerts, opera and crossover performances, some of them free.',
     'link': '/topics/arts/', 'organizer': ('Cultural Affairs Bureau of Macao', 'https://www.icm.gov.mo'),
     'tickets': 'https://www.icm.gov.mo', 'source': 'https://www.thestandard.com.hk/news/article/345942'},
    {'name': '73rd Macau Grand Prix', 'start': '2026-11-19', 'end': '2026-11-22',
     'where': 'Guia Circuit',
     'what': 'Four days of street racing: the FIA FR, GT and F4 World Cups, the Guia Race and the Motorcycle Grand Prix. Hotels fill up and prices peak, so book early.',
     'link': '/grand-prix/', 'organizer': ('Macau Grand Prix Committee', 'https://www.macau.grandprix.gov.mo'),
     'tickets': 'https://www.macau.grandprix.gov.mo', 'price': 100, 'offer_from': '2026-10-09',
     'source': 'https://macaudailytimes.com.mo/organizers-confirm-program-for-the-73rd-edition.html'},
    {'name': '26th Macau Food Festival', 'start': '2026-11-20', 'end': '2026-12-06',
     'where': 'Sai Van Lake Square, beside Macau Tower',
     'what': 'Around 150 local food and drink vendors. Open 4pm to 11pm Monday to Thursday, and 3pm to midnight Friday to Sunday.',
     'link': '/food-festival/', 'organizer': ('The United Association of Food and Beverage Merchants of Macao', 'https://www.uafbmm.org.mo'),
     'free': True, 'source': 'https://www.macaotourism.gov.mo/en/events/whatson/14269'},
    {'name': 'Macau Food Festival 2027', 'when': 'Usually mid-November to early December', 'sort': '2027-11-20',
     'where': 'Sai Van Lake Square, beside Macau Tower',
     'what': 'The next edition of the free outdoor food festival. 2027 dates have not been announced; the 26th edition ran 20 November to 6 December 2026.',
     'link': '/food-festival/', 'organizer': ('The United Association of Food and Beverage Merchants of Macao', 'https://www.uafbmm.org.mo'),
     'free': True, 'source': 'https://www.macaotourism.gov.mo/en/events/whatson/14269'},
    {'name': 'Macao SAR Establishment Day', 'start': '2026-12-20', 'end': '2026-12-20',
     'where': 'Across the city',
     'what': 'Public holiday marking the return of Macao to China in 1999.',
     'link': '/topics/heritage/', 'organizer': ('Macao SAR Government', 'https://www.gov.mo'),
     'free': True, 'source': 'https://www.humanresourcesonline.net/macao-s-2027-public-holidays-and-rest-days-for-public-employees'},
    {'name': 'Chinese New Year (Year of the Goat)', 'start': '2027-02-06', 'end': '2027-02-08',
     'where': 'Senado Square, Sai Van Lake and the Macau Tower waterfront',
     'what': 'Public holidays from 6 to 8 February, with dragon parades, fireworks and drone shows usually spread over the first two weeks. Expect big crowds.',
     'link': '/?q=chinese+new+year', 'organizer': ('Macao Government Tourism Office', 'https://www.macaotourism.gov.mo'), 'free': True, 'source': 'https://www.humanresourcesonline.net/macao-s-2027-public-holidays-and-rest-days-for-public-employees'},
    {'name': 'A-Ma Festival', 'when': 'Usually April or May (23rd day of the third lunar month)', 'sort': '2027-04-28',
     'where': 'A-Ma Temple, Barra',
     'what': "Birthday of the sea goddess A-Ma, with Chinese opera, incense and lion dances at the temple which, by tradition, gave Macao its name.",
     'link': '/?q=a-ma', 'organizer': ('Chinese Opera Association of Terrestrial and Maritime Dwellers of Barra, Macau', 'https://www.macaotourism.gov.mo/en/events/whatson/13121/'),
     'tickets': 'https://www.macaotourism.gov.mo/en/events/whatson/13121/', 'source': 'https://www.macaotourism.gov.mo/en/events/whatson/13121/'},
    {'name': "Buddha's Birthday and the Feast of the Drunken Dragon", 'start': '2027-05-13', 'end': '2027-05-13',
     'where': 'Temples, and the Red Market and Inner Harbour area',
     'what': "Fishmongers parade a wooden dragon through the streets and share rice wine: a hallmark of Macao, listed as national intangible cultural heritage.",
     'link': '/topics/local-life/', 'organizer': ('Associação dos Comerciantes de Peixe Fresco de Macau', 'https://www.macaotourism.gov.mo/en/events/whatson/13120/'),
     'free': True, 'source': 'https://www.macaotourism.gov.mo/en/events/whatson/13120/'},
    {'name': 'Macao Arts Festival', 'when': 'Usually May to June', 'sort': '2027-05-08',
     'where': 'Theatres and outdoor venues',
     'what': "The city's flagship performing-arts festival: theatre, dance, music and street performances.",
     'link': '/topics/arts/', 'organizer': ('Cultural Affairs Bureau of Macao', 'https://www.icm.gov.mo'),
     'tickets': 'https://www.icm.gov.mo', 'source': 'https://www.icm.gov.mo'},
    {'name': 'Dragon Boat Festival races', 'when': 'Around 9 June 2027', 'sort': '2027-06-09',
     'where': 'Nam Van Lake',
     'what': 'International and local dragon boat races around the Tuen Ng festival.',
     'link': '/topics/festivals/', 'organizer': ('Culture and Sports Bureau of the Macao SAR', 'https://www.macaodragonboat.com'),
     'free': True, 'source': 'https://www.macaodragonboat.com/en/sites/dragonboat_sp/2027/id/974'},
    {'name': 'Macao International Fireworks Display Contest', 'when': 'Usually five nights, mid-September to early October', 'sort': '2027-09-15',
     'where': 'Macau Tower waterfront',
     'what': 'Fireworks teams from around the world compete over the water; free to watch from the waterfront.',
     'link': '/?q=fireworks', 'organizer': ('Macao Government Tourism Office', 'https://www.macaotourism.gov.mo'),
     'free': True, 'source': 'https://www.thestandard.com.hk/news/article/343374'},
    {'name': 'Mid-Autumn Festival', 'start': '2027-09-15', 'end': '2027-09-15',
     'where': 'Senado Square, Lou Lim Ieoc Garden',
     'what': 'Lantern displays and mooncakes; 16 September is a public holiday.',
     'link': '/topics/festivals/', 'organizer': ('Macao Government Tourism Office', 'https://www.macaotourism.gov.mo'),
     'free': True, 'source': 'https://www.humanresourcesonline.net/macao-s-2027-public-holidays-and-rest-days-for-public-employees'},
    {'name': 'Lusofonia Festival', 'when': 'Usually late October to early November', 'sort': '2027-10-24',
     'where': 'Taipa Houses and Largo do Carmo',
     'what': "Food, music and dance from the Portuguese-speaking world: the easiest way to see Macao's Portuguese heritage up close.",
     'link': '/topics/local-life/', 'organizer': ('Macao SAR Government', 'https://www.gov.mo'),
     'free': True, 'source': 'https://www.gov.mo/en/news/372814'},
    {'name': '74th Macau Grand Prix', 'when': 'Usually mid-to-late November', 'sort': '2027-11-18',
     'where': 'Guia Circuit',
     'what': 'The 74th Macau Grand Prix is expected in November 2027. The organiser has not confirmed the dates yet.',
     'link': '/grand-prix/', 'organizer': ('Macau Grand Prix Committee', 'https://www.macau.grandprix.gov.mo'),
     'tickets': 'https://www.macau.grandprix.gov.mo', 'source': 'https://51gt3.com'},
]


def meetmacao(url, campaign):
    sep = '&' if '?' in url else '?'
    return f'{url}{sep}utm_source=macaotube&utm_medium=referral&utm_campaign={campaign}'


# Traveler guide pages. Direct answers are written so search and AI systems can quote them.
START_HERE = {
    'path': '/start-here/',
    'title': 'First Time in Macao? Start Here: Ferries, Money and Practical Tips',
    'h1': 'First Time in Macao? Start Here',
    'description': 'A first-timer video guide to Macao: how to get here from Hong Kong, HKD and patacas, free resort shuttles, and the sights most visitors see first.',
    'answer': ('Macao is a compact city on China\'s south coast, about an hour from Hong Kong by ferry or bridge bus. '
               'First-time visitors usually walk the UNESCO Historic Centre, try Macanese food and egg tarts, and get around on free resort shuttles, buses or taxis. '
               'Bring your passport, because Hong Kong and Macao are separate borders.'),
    'local': [
        'If you are coming from Hong Kong, pick the arrival point before you pick the ticket. Ferries from Sheung Wan take about an hour: Outer Harbour is the peninsula terminal, closer to the Historic Centre, and Taipa is the practical choice for many Cotai hotels. The Hong Kong-Zhuhai-Macao Bridge bus is the other common route; it arrives at Macao Port, not in the old town. Carry your passport. This is a real border.',
        'Macao uses the pataca (MOP). Hong Kong dollars are widely accepted, often at a simple one-to-one checkout convention, but that is not the official rate: the pataca is linked at HK$1 to MOP 1.03. Change may come back in patacas. Keep some MOP for buses and small shops.',
        'The big resorts run free shuttle buses between hotels, the airport and the ferry terminals. You do not need to gamble to ride them. They will not replace walking the old town, and a taxi is the practical way to cross between Cotai and the peninsula. Casino floors are 21+; lobbies, shops and restaurants are open to everyone.',
        'The usual first-timer mistakes are landing at the wrong ferry terminal, assuming Cotai is a short walk from Senado Square, and forgetting to leave time for immigration. Check the terminal on your booking, then start with the old city if this is your first day.',
    ],
    'sections': [
        {'heading': 'Getting to Macao from Hong Kong',
         'blurb': 'Ferry rides, the bridge bus, and what the crossing actually looks like.',
         'ids': ['gdqxqxGbTzM', 'whYBITIHTpU', 'xmUDdFgfXTY', 'emjI3ytqDPY', '6Mr2O2hgBQU', 'tZxu5MddyKg'],
         'fallback': r'ferry|hong kong to macau|hong kong to macao|hzmb|bridge bus'},
        {'heading': 'Getting Around & Money Tips',
         'blurb': 'Free resort shuttles, local buses and the practical money questions first-timers ask.',
         'ids': ['ouJ2c5VD5dc', 'OGxQgqKXmyY', 'meum_dtsYjM', '0yYFHTyW79M', 'bNGcuBxaqKA', 'CdZ50qCuy-4'],
         'fallback': r'free shuttle|getting around|travel tips|how expensive'},
        {'heading': 'First-Timer Highlights & Practical Tips',
         'blurb': 'The old town, a first walk through the sights, and the clips people watch before they go.',
         'ids': ['0gVjKW3xUOg', 'V0Ehlo1QG7I', 'Ham0cx8gS9s', 'xnybGgcArSU', '72OvShkMqFs', 'm3dtYSxZo14'],
         'fallback': r'first time|things to know|historic cent|senado|ruins of st|travel guide'},
    ],
    'read': [
        ('https://www.meetmacao.com/macau-qa/hong-kong-macau-ferry-time.html', 'How long does the ferry from Hong Kong to Macau take?'),
        ('https://www.meetmacao.com/macau-qa/macau-currency.html', 'What currency does Macau use? Is the pataca the same as HKD?'),
        ('https://www.meetmacao.com/macau-qa/macau-visa-free-countries.html', 'Which countries can visit Macau without a visa?'),
        ('https://www.meetmacao.com/macau-qa/macau-esim-local-sim.html', 'Can I use an eSIM in Macau, or should I buy a local SIM?'),
        ('https://www.meetmacao.com/where-to-stay.html', 'Where to stay in Macao'),
    ],
    'campaign': 'start_here',
}

ITINERARIES = {
    'path': '/itineraries/',
    'title': 'Macao in 1, 2 & 3 Days: Video Itineraries for First-Time Visitors',
    'h1': 'Macao in 1, 2 & 3 Days — Video Itineraries',
    'description': 'Video itineraries for one, two and three days in Macao: the Historic Centre, Cotai and shows, then Coloane, food walks and quieter streets.',
    'answer': ('One day in Macao covers the Historic Centre and the peninsula. Two days add Cotai, the big resorts and an evening show. '
               'Three days leave time for Coloane, a local food walk and quieter streets. Use the videos below to picture each pace, then open the matching Meet Macao itinerary if you prefer a written plan.'),
    'local': ('If you only have one day, stay on the peninsula: A-Ma Temple, Senado Square, the Ruins of St Paul\'s and a proper lunch. '
              'A second day is when Cotai makes sense, with the resort walkways and a show such as the House of Dancing Water. '
              'On a third day, slow down in Coloane, follow an egg-tart and street-food walk, and leave room for a quieter lane or a hillside view. Wear comfortable shoes: the old city is hills and steps.'),
    'sections': [
        {'heading': '1 Day: Historic Centre & Peninsula',
         'blurb': 'A first day on the peninsula, from the ferry or bridge through the old town.',
         'ids': ['NfR_cGjNbME', '6Mr2O2hgBQU', 'xmUDdFgfXTY', 'Ham0cx8gS9s', 'xnybGgcArSU', '72OvShkMqFs'],
         'fallback': r'one day|1[- ]day|day trip|historic cent|senado|ruins of st'},
        {'heading': '2 Days: Adding Cotai & Shows',
         'blurb': 'A second day for Cotai, the resorts and an evening show.',
         'ids': ['ClOzj6WBDMY', '4p6Zqcv22xE', 'GKtWhiz85EM', 'OIaYOjg9vrw', 'BTAo52FQxDk', 'APbzYIKsDjA'],
         'fallback': r'2 days|two days|dancing water|cotai strip'},
        {'heading': '3 Days: Coloane, Food Walks & Hidden Gems',
         'blurb': 'A slower third day for Coloane, egg tarts, street food and the quieter side of Macao.',
         'ids': ['eZ3nWhT7f9A', 'xXudB1bKpgY', 'iP4brwFJgNk', 'Qf5YQN7bq1k', 'YHTWU4nhSIU', 'urPBN6XhAYc'],
         'fallback': r'3 days|three days|coloane|street food|egg tart|hidden'},
    ],
    'read': [
        ('https://www.meetmacao.com/itineraries/macao-in-1-day.html', 'Macao in 1 Day'),
        ('https://www.meetmacao.com/itineraries/macao-in-2-days.html', 'Macao in 2 Days'),
        ('https://www.meetmacao.com/itineraries/macao-in-3-days.html', 'Macao in 3 Days'),
        ('https://www.meetmacao.com/itineraries/world-heritage-walk.html', 'World Heritage Walk'),
        ('https://www.meetmacao.com/itineraries/egg-tart-and-street-food-crawl.html', 'Egg Tart & Street Food Crawl'),
    ],
    'campaign': 'video_itineraries',
}


# Year-round What's on calendar. Confirmed 2027 dates are labelled as confirmed.
# Unannounced parade, fireworks, Grand Prix and Food Festival dates stay TBA.
WHATS_ON = {
    'path': '/whats-on/',
    'title': 'Macao 12-Month Event Calendar & What\'s On (2027)',
    'h1': 'Macao 12-Month Event Calendar & What\'s On (2027)',
    'description': 'A year-round Macao events calendar for 2027: Light Up Macao, Chinese New Year, temple feasts, dragon boat races, fireworks, the Grand Prix and the Food Festival, with videos for each month.',
    'answer': ('Macao hosts festivals, cultural parades, food events, fireworks and motorsport in every month of the year. '
               'Winter brings Light Up Macao and Chinese New Year, spring adds temple feasts, summer has dragon boat races, '
               'and autumn brings fireworks, the Music Festival, the Grand Prix and the Food Festival. '
               'Check organisers first, because some 2027 dates are still unannounced.'),
    'now_next': {
        'heading': 'Now & Next: January & February 2027',
        'intro': 'Confirmed January listings from the Macao Government Tourism Office, plus a February preview. Chinese New Year parade and fireworks dates for 2027 have not been announced.',
        'january': [
            ('Light Up Macao 2026 finale', 'Through 10 January 2027. Free light installations, 6:00 PM to 10:00 PM, across Nam Van, the Northern District, NAPE, ZAPE and Barra. MGTO listing.'),
            ('Luminescent Night at Travessa do Armazém Velho', 'Through 10 January 2027. Street installations, workshops and a themed market in the old town around Rua dos Ervanários. Free admission. MGTO listing.'),
            ('Sinulog Festival Macau 2027', '17 January 2027, parade at 2:00 PM from Praça da Amizade. Free admission. MGTO listing.'),
            ('Marvelous Macao', 'Original comedy drama at Dom Pedro V Theatre on selected dates through 14 February 2027. Performed in Mandarin. Tickets from MOP 240.'),
        ],
        'february': [
            ('Chinese New Year 2027', 'Lunar New Year falls on 6 February 2027, with public holidays from 6 to 8 February. Expect dragon dances, a golden dragon parade, float parades and fireworks or drone shows. Exact 2027 MGTO parade and fireworks dates are still to be announced; do not reuse 2026 dates.'),
        ],
    },
    'months': [
        {'id': 'jan', 'name': 'January',
         'events': [
             'Light Up Macao 2026 finale, confirmed through 10 January 2027.',
             'Sinulog Festival Macau, confirmed 17 January 2027.',
             'Winter exhibitions and concerts, including Marvelous Macao on selected dates.',
         ],
         'local': 'Early January is still light-festival season, so evenings are the point of the visit. Book Marvelous Macao ahead if a theatre night matters, and leave the last Light Up weekend unhurried.',
         'ids': ['YppQgmfIfss', 'oN4xdi2XaLc', 'ExP3Noawm4I'],
         'fallback': r'light up macao|light up macau|christmas lights|sinulog'},
        {'id': 'feb', 'name': 'February',
         'events': [
             'Chinese New Year 2027: public holidays 6–8 February. Parade, float and fireworks dates TBA by MGTO.',
             'Traditional dragon dance, floats and fireworks usually fill the first half of the month.',
             'Marvelous Macao continues on selected dates through 14 February 2027.',
         ],
         'local': 'Chinese New Year is festive and crowded. Book hotels and the meals you care about early, and treat any parade timetable as provisional until MGTO publishes the 2027 programme.',
         'ids': ['GApG3xa4elE', '_gcaETOQXcU', 'M8-3UoVkCGA'],
         'fallback': r'chinese new year|lunar new year|golden dragon'},
        {'id': 'mar', 'name': 'March',
         'events': [
             'International Cities of Gastronomy Fest, Macao: 12–21 March 2027 on MGTO\'s 2027 calendar. Confirm the venue and programme with MGTO.',
             'Macao International Parade, organised by the Cultural Affairs Bureau, usually late March. 2027 date TBA.',
             'Feast of the God Tou Tei, traditionally the second day of the second lunar month.',
             'Easter 2027 falls on 26–27 March.',
         ],
         'local': 'March is a good month for food and street festivals, but Easter weekend can fill hotels. Check the parade route only after ICM publishes it.',
         'ids': ['PkRuq0V1_p4', 'PPvi5O5kIKA', 'Ham0cx8gS9s'],
         'fallback': r'gastronomy fest|international parade|historic cent'},
        {'id': 'apr', 'name': 'April',
         'events': [
             '15th Macao International Travel (Industry) Expo, 23–25 April 2027, Cotai Expo at The Venetian Macao.',
             'Ching Ming Festival, 5 April 2027.',
             'Feast of Pak Tai, usually April.',
             'A-Ma\'s traditional birthday falls on 29 April 2027; ceremony details TBA.',
         ],
         'local': 'April is milder walking weather. If you are in town for A-Ma\'s birthday, start at the Barra temple early, before the lanes fill.',
         'ids': ['-pV7N5tdFq8', '1kjioXGc98E', 'ag95yOwXsgI'],
         'fallback': r'a-ma|ama temple|pak tai|travel expo|mite'},
        {'id': 'may', 'name': 'May',
         'events': [
             'Macao Arts Festival, usually May to June. 2027 dates TBA.',
             'Procession of Our Lady of Fátima, usually May.',
             'Buddha\'s Birthday and the Feast of the Drunken Dragon, 13 May 2027.',
             'Tam Kong Festival, usually the same season as the Drunken Dragon feast.',
         ],
         'local': 'May mixes theatre with neighbourhood feasts. The Drunken Dragon procession is a local ritual, not a ticketed show: watch from the pavement and leave space for the fishmongers.',
         'ids': ['TgYl3b8hl-w', 'OoYEdzXo7dY', '-pV7N5tdFq8'],
         'fallback': r'arts festival|drunken dragon|fatima|a-ma'},
        {'id': 'jun', 'name': 'June',
         'events': [
             'Tun Ng (Dragon Boat) Festival, 9 June 2027.',
             'Macao International Dragon Boat Races, usually around the festival. 2027 race dates TBA.',
         ],
         'local': 'June is hot and humid. Watch the races from Nam Van in the morning if you can, and keep the afternoon for an indoor museum or a long lunch.',
         'ids': ['cfzAD5XOAbE', 'EJeNYiuYP1Q', '3gDpAD0tbmw'],
         'fallback': r'dragon boat'},
        {'id': 'jul', 'name': 'July',
         'events': [
             'Feast of Na Tcha, usually July.',
             'Summer indoor shows and family exhibitions at the resorts and museums.',
         ],
         'local': 'July is peak heat. Plan outdoor walks for early morning, and use Cotai\'s indoor streets and museums when the afternoon turns sticky.',
         'ids': ['8OyBzkNLhBo', 'buq4D1jEd5w', 'y1DSwndFLQQ'],
         'fallback': r'family|science center|macau at night|na tcha'},
        {'id': 'aug', 'name': 'August',
         'events': [
             'Feast of Kuan Tai, usually August.',
             'Qixi, the Feast of Maidens, usually August.',
             'Hungry Ghosts Festival, usually August.',
         ],
         'local': 'August is festival weather rather than sightseeing weather. Keep plans flexible, carry water, and treat temple visits as short stops rather than a full walking day.',
         'ids': ['-pV7N5tdFq8', 'UrMYALuah5g', 'Ham0cx8gS9s'],
         'fallback': r'temple|historic cent|macau at night'},
        {'id': 'sep', 'name': 'September',
         'events': [
             'Macao International Fireworks Display Contest, usually mid-September to early October. 2027 nights TBA.',
             'Mid-Autumn Festival, 15 September 2027; 16 September is a public holiday.',
             'World Tourism Day, usually 27 September.',
         ],
         'local': 'Fireworks nights draw crowds to the Macau Tower waterfront. Arrive early if you want a rail spot, and check MGTO for the confirmed 2027 nights before you book.',
         'ids': ['xRa8WIkNHmg', 'B-RSQn_wiMg', 'RXJPu0-s0no'],
         'fallback': r'fireworks|mid-autumn|mid autumn'},
        {'id': 'oct', 'name': 'October',
         'events': [
             'Fireworks Contest finale, usually early October. 2027 date TBA.',
             'Macao International Music Festival, usually October to November. 2027 programme TBA.',
             'Chung Yeung Festival, 8 October 2027.',
             'Lusofonia Festival, usually late October.',
         ],
         'local': 'October is one of the easier months to walk the city. If a concert matters, wait for ICM\'s programme rather than assuming last year\'s dates.',
         'ids': ['w6FpOYlizvo', 'xRa8WIkNHmg', 'dtFCn7AnJ3o'],
         'fallback': r'music festival|fireworks|lusofonia'},
        {'id': 'nov', 'name': 'November',
         'events': [
             '74th Macau Grand Prix: expected in November 2027. Exact dates TBA; traditionally mid-to-late November.',
             'Macau Food Festival: expected in November 2027. Exact dates TBA.',
         ],
         'local': 'Race week fills hotels and pushes prices up. If you want the Grand Prix or the Food Festival, book as soon as dates are confirmed, and use the peninsula early before the streets close.',
         'ids': ['Bgxe0vPCU9o', 'FJIcEnI0_Yk', '-hpukqTK4yk'],
         'fallback': r'grand prix|food festival'},
        {'id': 'dec', 'name': 'December',
         'events': [
             'Light Up Macao usually starts in December and runs into January. 2027 dates TBA.',
             'Christmas markets and winter displays, including the Tap Seac Square Christmas Market in recent years.',
             'Winter Solstice, 22 December 2027.',
         ],
         'local': 'December evenings are for lights, not a packed sightseeing list. Pick one light trail and one market, and leave the rest of the night for dinner.',
         'ids': ['ExP3Noawm4I', 'z8rUt9uDoqw', 'YppQgmfIfss'],
         'fallback': r'christmas|light up macao|winter'},
    ],
    'read': [
        ('https://www.meetmacao.com/macau-qa/macau-chinese-new-year.html', 'When is Chinese New Year in Macau, and is it a good time to visit?'),
        ('https://www.meetmacao.com/macau-qa/macau-grand-prix-tickets.html', 'How can I watch the Macau Grand Prix? Tickets and best viewing spots'),
        ('https://www.meetmacao.com/macau-qa/topic-festivals.html', 'What\'s on in Macao'),
    ],
    'campaign': 'calendar_whats_on',
}


# Seasonal listings sit beside the annual calendar so a winter (or later season)
# can be refreshed in one block. Confirmed dates use start/end; hours and
# admission are shown on What's on. price is included only when an official
# listing states a lowest ticket amount.
SEASON = {
    'id': 'winter-2026-27',
    'heading': 'Happening Now & Coming Up (Winter 2026–2027)',
    'intro': ('Confirmed winter dates, hours and venues for Light Up Macao, the Christmas market, '
              'New Year\'s Eve countdowns and January concerts. Always check the organiser before you travel.'),
}

SEASONAL_EVENTS = [
    {'season': 'winter-2026-27', 'name': 'Light Up Macao 2026 (幻彩耀濠江 2026)',
     'start': '2026-12-05', 'end': '2027-01-10', 'start_time': '18:00', 'end_time': '22:00',
     'hours': '6:00 PM – 10:00 PM daily',
     'where': 'Nam Van, Northern District, NAPE, ZAPE and Barra',
     'what': ('Theme: "Starlight‧Transformation: The Light Journey in Macao". More than 30 light installations '
              'across four districts, an 8-minute 3D projection mapping show at Macao Science Center '
              '("Mak Mak: Where Imagination Begins", every 15 minutes), a laser show in the Barra District, '
              'and Tipsy Glow at Macao Science Center on weekends and designated festive nights.'),
     'link': '/?q=light+up+macao',
     'organizer': ('Macao Government Tourism Office', 'https://www.macaotourism.gov.mo'),
     'free': True, 'source': 'https://lum.macaotourism.gov.mo/'},
    {'season': 'winter-2026-27',
     'name': 'Tap Seac Square Christmas Market & Citywide Festive Illuminations (塔石廣場聖誕市集)',
     'start': '2026-12-18', 'end': '2027-01-02', 'start_time': '14:00', 'end_time': '23:00',
     'hours': '2:00 PM – 11:00 PM; until midnight on 24, 25 and 31 December',
     'where': 'Tap Seac Square (塔石廣場), with festive lights at 93 locations across the city',
     'what': ('Free Christmas market with wooden chalets, gifts, snacks and family rides. Citywide festive '
              'illuminations stay up through early January 2027.'),
     'link': '/?q=christmas',
     'organizer': ('Municipal Affairs Bureau', 'https://www.iam.gov.mo'),
     'free': True, 'source': 'https://www.macaotourism.gov.mo/en/events/whatson/14266'},
    {'season': 'winter-2026-27', 'name': 'Marvelous Macao (崗頂望角)',
     'start': '2026-12-19', 'end': '2027-02-14',
     'hours': 'Selected Fridays, weekends and Chinese New Year dates; usually 3:00 PM and 8:00 PM',
     'where': 'Dom Pedro V Theatre (崗頂劇院), a UNESCO World Heritage site',
     'what': ('Original Macao heritage immersive comedy-theatre featuring the city\'s history and intangible '
              'cultural heritage. Performed in Mandarin. Tickets from MOP 240.'),
     'link': '/topics/arts/',
     'organizer': ('Culture and Sports Bureau of the Macao SAR', 'https://www.dscd.gov.mo'),
     'tickets': 'https://www.gov.mo/en/event/413393/', 'price': 240, 'offer_from': '2026-12-11',
     'source': 'https://www.gov.mo/en/event/413393/'},
    {'season': 'winter-2026-27', 'name': '2026 Macao Countdown Concert',
     'start': '2026-12-31', 'end': '2026-12-31', 'start_time': '22:00',
     'hours': '10:00 PM',
     'where': 'Sai Van Lake Square (西灣湖廣場)',
     'what': 'Free New Year\'s Eve countdown concert with Bibi Zhou (周筆暢) and Janice Vidal (衛蘭), plus local singers and bands.',
     'link': '/?q=countdown',
     'organizer': ('Culture and Sports Bureau of the Macao SAR', 'https://www.dscd.gov.mo'),
     'free': True, 'source': 'https://www.gov.mo/en/news/415509/'},
    {'season': 'winter-2026-27', 'name': '2026 Taipa Countdown Show',
     'start': '2026-12-31', 'end': '2027-01-01', 'start_time': '21:00', 'end_time': '00:15',
     'hours': '9:00 PM – 12:15 AM',
     'where': 'Taipa Houses (龍環葡韻)',
     'what': 'Free multicultural countdown show with Amanda Lee (李幸倪) as the closing guest, plus local and community performances.',
     'link': '/?q=countdown',
     'organizer': ('Culture and Sports Bureau of the Macao SAR', 'https://www.dscd.gov.mo'),
     'free': True, 'source': 'https://www.gov.mo/en/news/415509/'},
    {'season': 'winter-2026-27', 'name': 'Sands China Cotai Strip Fireworks & Drone Countdown Show',
     'start': '2026-12-31', 'end': '2027-01-01', 'start_time': '23:55',
     'hours': 'Countdown from 11:55 PM; fireworks and drones at midnight',
     'where': 'Cotai Strip: The Parisian Macao, The Venetian Macao and The Londoner Macao',
     'what': ('Sound and light countdown from 11:55 PM, then fireworks and a drone show at midnight over the three '
              'Sands China resorts. Free public viewing along the Cotai Strip. Road closures apply from 9:00 PM.'),
     'link': '/?q=fireworks',
     'organizer': ('Sands China Ltd.', 'https://en.sandsresortsmacao.com/sands-lifestyle/events/NYE-countdown-2026.html'),
     'free': True, 'source': 'https://en.sandsresortsmacao.com/sands-lifestyle/events/NYE-countdown-2026.html'},
    {'season': 'winter-2026-27', 'name': 'Macao Orchestra × TAO Dance Theater 2027 New Year Concert',
     'start': '2026-12-31', 'end': '2026-12-31', 'start_time': '20:00',
     'hours': '8:00 PM',
     'where': 'Grand Auditorium, Macao Cultural Centre (澳門文化中心)',
     'what': 'Ticketed New Year concert pairing the Macao Orchestra with TAO Dance Theater. Tickets from MOP 180.',
     'link': '/topics/arts/',
     'organizer': ('Culture and Sports Bureau of the Macao SAR', 'https://www.dscd.gov.mo'),
     'tickets': 'https://www.macaotourism.gov.mo/en/events/whatson/14286', 'price': 180,
     'source': 'https://www.macaotourism.gov.mo/en/events/whatson/14286'},
    {'season': 'winter-2026-27', 'name': 'Jiangsu TV 2027 New Year\'s Eve Concert',
     'start': '2026-12-31', 'end': '2026-12-31', 'start_time': '19:30',
     'hours': '7:30 PM',
     'where': 'Galaxy Arena, Galaxy Macau',
     'what': 'Ticketed New Year\'s Eve concert broadcast by Jiangsu TV.',
     'link': '/topics/arts/',
     'organizer': ('Galaxy Macau', 'https://www.gmicc.com/offers/entertainment/better-2027-jstv-new-years-eve-concert/'),
     'tickets': 'https://www.gmicc.com/offers/entertainment/better-2027-jstv-new-years-eve-concert/',
     'source': 'https://www.gmicc.com/offers/entertainment/better-2027-jstv-new-years-eve-concert/'},
    {'season': 'winter-2026-27', 'name': 'Hins Cheung x Macao Chinese Orchestra',
     'start': '2026-12-31', 'end': '2027-01-10',
     'hours': '9:30 PM on 31 December; 8:00 PM on 1–3 and 9–10 January 2027',
     'where': 'The Londoner Arena, The Londoner Macao',
     'what': ('Cantopop singer Hins Cheung (張敬軒) with the Macao Chinese Orchestra. Remaining winter dates: '
              '31 December 2026 and 1–3 and 9–10 January 2027. Tickets from MOP 780.'),
     'link': '/topics/arts/',
     'organizer': ('The Londoner Macao', 'https://www.macaotourism.gov.mo/en/events/whatson/14313'),
     'tickets': 'https://www.macaotourism.gov.mo/en/events/whatson/14313', 'price': 780,
     'source': 'https://www.macaotourism.gov.mo/en/events/whatson/14313'},
    {'season': 'winter-2026-27', 'name': 'Leon Lai ROBBABA Concert 2027',
     'start': '2027-01-23', 'end': '2027-01-24',
     'where': 'Macao',
     'what': 'Ticketed Leon Lai (黎明) ROBBABA concert dates in Macao.',
     'link': '/topics/arts/',
     'organizer': ('Macao Government Tourism Office', 'https://www.macaotourism.gov.mo'),
     'tickets': 'https://www.macaotourism.gov.mo/en/whatson',
     'source': 'https://www.macaotourism.gov.mo/en/whatson'},
]

WINTER_FACTS = [
    ('Light Up Macao 2026',
     '5 December 2026 to 10 January 2027, 6:00 PM to 10:00 PM daily, free. Nam Van, Northern District, NAPE and ZAPE, plus Barra. Official site: lum.macaotourism.gov.mo.'),
    ('Christmas market',
     'Tap Seac Square, 18 December 2026 to 2 January 2027, 2:00 PM to 11:00 PM (until midnight on 24, 25 and 31 December). Free. Organised by the Municipal Affairs Bureau. Festive lights at 93 locations.'),
    ('New Year\'s Eve',
     'Free concerts at Sai Van Lake Square (10:00 PM) and Taipa Houses (9:00 PM to 12:15 AM). Sands China countdown from 11:55 PM, then fireworks and drones over Cotai at midnight.'),
    ('Free this winter',
     'Light Up Macao, the Tap Seac Christmas Market, city festive lights, the Macao and Taipa countdown shows, and Cotai Strip fireworks viewing.'),
    ('Chinese New Year 2027',
     'Year of the Goat. Public holidays 6 to 8 February 2027, with parades, fireworks and drone shows usually spread over the first two weeks.'),
]

WINTER_FAQ = [
    ('When is Light Up Macao 2026, and where is it held?',
     'Light Up Macao 2026 (幻彩耀濠江 2026) runs from 5 December 2026 to 10 January 2027, 6:00 PM to 10:00 PM daily, with free admission. Installations are in Nam Van, the Northern District, NAPE and ZAPE. An 8-minute 3D mapping show, "Mak Mak: Where Imagination Begins", plays every 15 minutes at Macao Science Center, and a laser show lights the Barra District. The organiser is the Macao Government Tourism Office.'),
    ('Where can I watch New Year\'s Eve fireworks and countdowns in Macao?',
     'On 31 December 2026 the free Macao Countdown Concert starts at 10:00 PM at Sai Van Lake Square, and the free Taipa Countdown Show runs from 9:00 PM to 12:15 AM at Taipa Houses. On the Cotai Strip, Sands China starts its countdown at 11:55 PM, followed at midnight by fireworks and a drone show over The Parisian Macao, The Venetian Macao and The Londoner Macao, with free public viewing along the strip.'),
    ('What is free in Macao this winter?',
     'Free events include Light Up Macao 2026, the Tap Seac Square Christmas Market, citywide festive illuminations, the Macao Countdown Concert, the Taipa Countdown Show, and watching the Cotai Strip fireworks and drone show from public areas. Ticketed winter shows include Marvelous Macao at Dom Pedro V Theatre, the Macao Orchestra New Year concert, and arena concerts.'),
    ('When is the Tap Seac Square Christmas Market?',
     'The Tap Seac Square Christmas Market (塔石廣場聖誕市集) runs from 18 December 2026 to 2 January 2027. Hours are 2:00 PM to 11:00 PM, extended until midnight on 24, 25 and 31 December. Admission is free. The Municipal Affairs Bureau also lights 93 locations across Macao through early January 2027.'),
    ('When is Chinese New Year 2027 in Macao?',
     'Chinese New Year 2027 is the Year of the Goat. Public holidays run from 6 to 8 February 2027. Dragon or float parades, fireworks and drone shows are usually spread over the first two weeks, with crowds around Senado Square, Sai Van Lake and the Macau Tower waterfront.'),
]


# Partner programme. Prices in MOP (US$1 ≈ MOP 8). Contact goes live once the inbox is verified.
PARTNER_EMAIL = 'partners@macaotube.org'
PACKAGES = [
    {'name': 'Founding partner', 'price': 'MOP 2,400', 'per': 'for 3 months (≈ US$300)', 'note': 'Only three founding places',
     'gets': ['"Presented by" on one topic page of your choice', 'Your logo and link on the About page',
              'A mention in the MacaoTube email once it launches', 'The founding rate if you renew']},
    {'name': 'Season sponsor', 'price': 'MOP 800', 'per': 'for the 2026 season (≈ US$100)', 'note': 'Grand Prix or Food Festival',
     'gets': ['"Presented by" on the Grand Prix or Food Festival page', 'A line on What\'s on beside the event',
              'Runs until 6 December 2026']},
    {'name': 'Business video page', 'price': 'from MOP 1,500', 'per': 'setup, then MOP 300 a month', 'note': 'For hotels, shops and restaurants',
     'gets': ['A page of the most-watched videos about the streets around your business, updated daily',
              'A QR code for your front desk, menus or windows', 'A link you can put on your own website']},
]

# Live sponsorships: page path -> sponsor. Shown as a labelled "Presented by" line.
# Example: '/topics/food/': {'name': 'Example Café', 'url': 'https://example.com', 'line': 'Macanese food since 1990'}
SPONSORS = {}


# Grand Prix race-week hub (/grand-prix/). Facts checked 2026-11-05 (ticket prices re-checked 2026-11-12 via moefriends.com and heatalk.com, both citing the organiser) against:
#   https://macaudailytimes.com.mo/organizers-confirm-program-for-the-73rd-edition.html (12 Oct 2026: dates, seven races, ticket channels, on-site booths)
#   https://www.macaupostdaily.com/news/29720 (20 Oct 2026: dates, Guia Circuit, race names, 58th Motorcycle GP)
#   https://en.wikipedia.org/wiki/Guia_Circuit (6.12 km, opened 1954, Melco Hairpin 7 m wide)
#   https://macaudailytimes.com.mo/gp-tickets-go-on-sale-with-a-sharp-price-increase.html (2023 prices: race days MOP 400-1,000, practice MOP 100)
GP_OFFICIAL = 'https://www.macau.grandprix.gov.mo/'
GP_HUB = {
    'path': '/grand-prix/',
    'title': 'Macau Grand Prix 2027: Provisional Dates, Tickets and the Best Videos',
    'description': 'The 74th Macau Grand Prix is expected in November 2027 (reports point to 19-22 November; not yet confirmed by the organiser). How to plan: tickets, seats, the Guia Circuit, and the best onboard laps and race videos.',
    'intro': ('Every November, the streets of Macao turn into the Guia Circuit, a 6.1 km track with walls inches from the cars '
              'and a hairpin so tight that drivers queue to get round it. Here is what to expect in 2027, how to go, '
              'and the videos to watch before race week.'),
    'facts': [
        ('When', '2027: the 74th Macau Grand Prix is expected in November 2027; reports point to 19-22 November, but the organiser has not confirmed yet. '
                 'The last edition ran 19-22 November 2026. Thursday and Friday are practice and qualifying; Saturday and Sunday are race days.'),
        ('Where', 'Guia Circuit, a 6.1 km street track around the Macao peninsula, first raced in 1954.'),
        ('Edition', 'The 2027 race is the 74th Macau Grand Prix. The last edition (2026) was the 73rd, with the 58th Macau Motorcycle Grand Prix.'),
        ('Races', 'Macau Grand Prix (FIA FR World Cup), Macau GT Cup (FIA GT World Cup), Macau Guia Race (FIA TCR World Tour), '
                  'FIA F4 World Cup, Macau Motorcycle Grand Prix, Greater Bay Area GT Cup (GT4) and Macau Roadsport Challenge.'),
        ('Tickets', '2027 tickets and prices have not been announced. Last edition (2026): on sale from 9 October through Macau Ticket, '
                    'Kwong Sing stores, Trip.com, Ctrip and Damai, plus booths by the stands with counters and self-service machines. '
                    'Practice and qualifying days (19-20 Nov 2026) cost MOP 100 for any stand; race days (21-22 Nov 2026) '
                    'cost MOP 400 at the Reservoir Stand, MOP 750 at the Grandstand and MOP 1,200 for a reserved seat at the Lisboa Bend. Everyone aged 2 or over needed a ticket.'),
    ],
    'faq': [
        ('When is the Macau Grand Prix 2027?',
         'The 74th Macau Grand Prix is expected in November 2027. Reports point to 19-22 November 2027, but the organiser has not confirmed the dates yet. '
         'The 2026 edition ran 19-22 November, so Thursday and Friday would be practice and qualifying days and the races would be at the weekend.'),
        ('Where is the Macau Grand Prix held?',
         'On the Guia Circuit, a 6.1 km street circuit on the Macao peninsula that has hosted racing since 1954. Its Melco Hairpin is only '
         'about 7 metres wide, one of the tightest corners in international motorsport.'),
        ('What races are on at the 2027 Macau Grand Prix?',
         'The 2027 race programme has not been confirmed. The last edition (2026) had seven races: the Macau Grand Prix for the FIA FR World Cup, '
         'the Macau GT Cup for the FIA GT World Cup, the Macau Guia Race for the FIA TCR World Tour, the FIA F4 World Cup, '
         'the 58th Macau Motorcycle Grand Prix, the Greater Bay Area GT Cup and the Macau Roadsport Challenge.'),
        ('How do I buy Macau Grand Prix tickets?',
         'Through Macau Ticket (macauticket.com), Kong Seng stores in Macao, outlets in Hong Kong and mainland China, the Trip.com, Ctrip and Damai apps, '
         'and the EGL Tours website. During the event there are ticket booths at the circuit with counters and self-service machines.'),
        ('How much are Macau Grand Prix tickets?',
         '2027 prices have not been announced. For the last edition (2026), practice and qualifying days (19 and 20 November) cost MOP 100 a day at any stand. '
         'On race days (21 and 22 November) the Reservoir Stand cost MOP 400, the Grandstand MOP 750 and a reserved seat at the Lisboa Bend MOP 1,200, per person per day. '
         'Macao residents with a student card, aged 65 or over or with a disability card could buy a MOP 150 Reservoir Stand ticket on race days.'),
        ('Can I watch the Macau Grand Prix for free?',
         'From 2023 to 2025 the FIA streamed the FR, F3, F4 and GT World Cup races at Macau live on its YouTube channel, and the full replays '
         'are still online; you will find them in the rows above. Check the FIA channel nearer race week to see whether 2027 is streamed too.'),
    ],
    # Each video joins the first row whose pattern matches its title; rows under 3 videos are hidden.
    'skip': r'disney|assetto|game vs|gran turismo|iracing|f1 2026|karting',
    'rows': [
        ('Onboard laps', r'\bon-?board\b|\bhot lap\b|\blap (?:around|of)\b|\bdrive around\b|driver.s eye|in car camera'),
        ('Crashes and drama', r'\bcrash|pile ?-?up|\bfails\b|\bwtf\b|\binsan|\bcraz|\bhorror\b|\bairborne\b|\bflip\b|wild finish|incredible finish'),
        ('Motorcycle Grand Prix', r'motorcycle|\bbikes?\b|電單車|schwantz|hickman|\bsbk\b|road ?racing|king of the roads|motogp'),
        ('GT World Cup', r'\bgt\b|\bgt[34]\b|gt cup|gt world cup'),
        ('Formula races: FR, F3 and F4', r'\bf[34]\b|formula (?:3|4|regional)|\bfr world cup\b'),
        ('Fan trips, vlogs and the museum', r'vlog|museum|博物館|\bday \d|final day|tsingtao|everything you need|visiting|review|explained|what its like|明星'),
    ],
}

# Food Festival hub (/food-festival/). Facts checked 2026-11-12 against
#   https://thebeat.asia/hong-kong/delish/happenings/26th-macau-food-festival (dates, venue, ~150 vendors, opening hours)
FF_HUB = {
    'path': '/food-festival/',
    'title': 'Macau Food Festival 2027: Provisional Dates, Hours and the Best Videos',
    'description': 'The Macau Food Festival is expected in November 2027 at Sai Van Lake Square beside Macau Tower; 2027 dates are not yet confirmed. The last edition, the 26th, ran 20 November to 6 December 2026. Hours, how to get there, and videos from past years.',
    'intro': ('Every winter, Sai Van Lake Square beside Macau Tower fills with food and drink stalls. '
              'Entry is free; you pay for what you eat. Here is what to expect in 2027, and videos from past festivals to see what it is like.'),
    'facts': [
        ('When', '2027: the Macau Food Festival is expected in November 2027; the organiser has not confirmed the dates yet. '
                 'The last edition, the 26th, ran 20 November to 6 December 2026.'),
        ('Opening hours', '2027 hours have not been announced. Last edition (2026): 4pm to 11pm Monday to Thursday; 3pm to midnight Friday to Sunday.'),
        ('Where', 'Sai Van Lake Square, on the waterfront beside Macau Tower, on the Macao peninsula.'),
        ('What', 'Around 150 local food and drink vendors at the last edition (2026).'),
        ('Entry', 'Free. Stalls take payment for food and drink.'),
        ('Same week', 'The Macau Grand Prix is also expected in November 2027, so the festival\'s opening weekend may again overlap race week: book hotels early.'),
    ],
    'faq': [
        ('When is the Macau Food Festival 2027?',
         'The Macau Food Festival is expected in November 2027. The organiser has not confirmed the dates yet. '
         'The last edition, the 26th Macau Food Festival, ran from 20 November to 6 December 2026.'),
        ('Where is the Macau Food Festival held?',
         'At Sai Van Lake Square, on the waterfront beside Macau Tower on the Macao peninsula.'),
        ('What are the opening hours?',
         '2027 hours have not been announced. At the last edition (2026), stalls opened from 4pm to 11pm Monday to Thursday, and from 3pm to midnight Friday to Sunday.'),
        ('Is the Macau Food Festival free?',
         'Entry is free. You pay the stalls for what you eat and drink.'),
        ('How many stalls are there?',
         'The 2027 stall count has not been announced. Around 150 local food and drink vendors took part in the last edition (2026).'),
    ],
    'skip': r'jichangwook|kdrama|wookie|ice cube|2nd biggest|international cities',
    'rows': [
        ('Recent festivals (2023-2026)', r'2023|2024|2025|2026|23rd|24th|25th|26th'),
        ('Walk-throughs and food trips', r'.'),
    ],
}

# Official MacaoTube social accounts.
SOCIAL = [
    ('Instagram', 'https://www.instagram.com/macaotube/'),
    ('Threads', 'https://www.threads.com/@macaotube'),
    ('X', 'https://x.com/MacaoTube'),
    ('YouTube', 'https://www.youtube.com/@macaotube_org'),
    ('TikTok', 'https://www.tiktok.com/@macaotube'),
    ('Meet Macao', 'https://www.meetmacao.com/'),
]

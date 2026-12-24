"""Hand-maintained Missouri content used by the generator: regions, utilities, transit,
state-wide links and facts, and extra detail for the larger towns.

Keep facts here evergreen (no years in titles) and only add a figure when it has a source."""

# ---------------------------------------------------------------- regions
# Eight regions built from whole counties (114 counties plus the independent City of St. Louis). Order = display order.
REGIONS = {
    'Greater St. Louis': {
        'slug': 'greater-st-louis',
        'counties': ['St. Louis City', 'St. Louis', 'St. Charles', 'Jefferson', 'Franklin', 'Warren', 'Lincoln'],
        'desc': ('The St. Louis area holds more Missourians than any other region: the independent City of St. Louis on the '
                 'Mississippi River, the dozens of small municipalities of St. Louis County, fast-growing St. Charles County '
                 'across the Missouri River, and the river towns and wine country of Franklin, Jefferson, Warren and Lincoln '
                 'counties. Summers are hot and humid, and winters bring a few snowfalls a year.'),
        'living': 'A large job market in health care, finance, aerospace and universities, MetroLink light rail and buses in the city and county, and older brick neighborhoods next to newer suburbs.',
        'visit': 'The Gateway Arch, Forest Park and its free museums and zoo, the Missouri Botanical Garden, historic St. Charles and the Missouri River wineries.',
    },
    'Kansas City Metro': {
        'slug': 'kansas-city-metro',
        'counties': ['Jackson', 'Clay', 'Platte', 'Cass', 'Ray', 'Lafayette', 'Clinton', 'Caldwell', 'Bates'],
        'desc': ('Kansas City spreads across Jackson, Clay and Platte counties where the Missouri and Kansas rivers meet, with '
                 'Independence, Lee\'s Summit, Blue Springs and Liberty among its Missouri suburbs and Kansas City, Kansas, just '
                 'across the state line. Farther out, Cass, Ray, Lafayette, Clinton, Caldwell and Bates counties mix commuter '
                 'towns with farmland and orchards.'),
        'living': 'A broad job market (government, engineering, logistics, health care and greeting cards), the RideKC streetcar and buses, and a lower cost of living than most big metro areas.',
        'visit': 'The National WWI Museum and Memorial, the Nelson-Atkins Museum of Art, the 18th and Vine Jazz District, barbecue, and Harry Truman\'s Independence.',
    },
    'Northwest Missouri': {
        'slug': 'northwest-missouri',
        'counties': ['Buchanan', 'Andrew', 'Nodaway', 'Atchison', 'Holt', 'Worth', 'Gentry', 'DeKalb', 'Harrison',
                     'Daviess', 'Grundy', 'Mercer', 'Livingston', 'Carroll'],
        'desc': ('Rolling farm country of corn, soybeans and cattle between the Missouri River bluffs and the Iowa line. St. Joseph, '
                 'where the Pony Express began, is the regional city; Maryville, home of Northwest Missouri State University, '
                 'Chillicothe, Trenton and Bethany are the other main towns.'),
        'living': 'Agriculture, food processing and manufacturing jobs, small-town schools and some of the lowest housing costs in the state.',
        'visit': 'The Pony Express National Museum and Jesse James Home in St. Joseph, the Amish community around Jamesport, the Loess Hills bluffs and Loess Bluffs National Wildlife Refuge (formerly Squaw Creek) for migrating birds.',
    },
    'Northeast Missouri': {
        'slug': 'northeast-missouri',
        'counties': ['Adair', 'Putnam', 'Schuyler', 'Scotland', 'Clark', 'Sullivan', 'Knox', 'Lewis', 'Linn', 'Macon',
                     'Shelby', 'Marion', 'Chariton', 'Randolph', 'Monroe', 'Ralls', 'Audrain', 'Pike', 'Montgomery'],
        'desc': ('Northeast Missouri runs from the Mississippi River towns of Hannibal and Louisiana west across prairie and '
                 'farmland to Kirksville, home of Truman State University and A.T. Still University. Moberly, Mexico and '
                 'Macon are the other regional towns, and Mark Twain Lake fills a valley of the Salt River.'),
        'living': 'Farming, small manufacturers, universities and hospitals in Kirksville and Hannibal, and a quiet, rural pace.',
        'visit': 'Mark Twain\'s boyhood home in Hannibal, Mark Twain Lake, the Great River Road along the Mississippi and the Amish community around Clark.',
    },
    'Central Missouri': {
        'slug': 'central-missouri',
        'counties': ['Boone', 'Cole', 'Callaway', 'Howard', 'Cooper', 'Moniteau', 'Osage', 'Gasconade', 'Maries', 'Saline',
                     'Pettis', 'Johnson', 'Henry', 'Benton', 'Morgan', 'Miller', 'Camden'],
        'desc': ('The middle of the state follows the Missouri River past Columbia, home of the University of Missouri, and '
                 'Jefferson City, the capital, with the German river towns of Hermann and Washington downstream. To the '
                 'southwest lie Sedalia, Warrensburg and the Lake of the Ozarks, the state\'s best-known lake resort area.'),
        'living': 'State government, the university and hospitals in Columbia and Jefferson City, Whiteman Air Force Base near Knob Noster, and lake-area tourism.',
        'visit': 'The Katy Trail along the Missouri River, the State Capitol, Hermann\'s wineries, the Missouri State Fair in Sedalia and the Lake of the Ozarks.',
    },
    'Southwest Missouri': {
        'slug': 'southwest-missouri',
        'counties': ['Greene', 'Christian', 'Webster', 'Polk', 'Dallas', 'Hickory', 'St. Clair', 'Cedar', 'Vernon', 'Barton',
                     'Dade', 'Jasper', 'Lawrence', 'Newton', 'McDonald', 'Barry'],
        'desc': ('Springfield, Missouri\'s third-largest city, anchors the southwest along Interstate 44 and old Route 66, with '
                 'Nixa, Ozark and Republic growing around it. Joplin and Carthage sit near the Kansas and Oklahoma lines, and '
                 'Truman Lake and Stockton Lake spread across the northern counties.'),
        'living': 'Health care, universities, trucking and the Bass Pro Shops headquarters in Springfield, plus manufacturing and agriculture around Joplin.',
        'visit': 'Wonders of Wildlife in Springfield, George Washington Carver National Monument near Diamond, Route 66 towns and the lakes of the Ozark border.',
    },
    'Ozarks': {
        'slug': 'ozarks',
        'counties': ['Taney', 'Stone', 'Ozark', 'Douglas', 'Wright', 'Laclede', 'Texas', 'Howell', 'Oregon', 'Shannon',
                     'Pulaski', 'Phelps', 'Dent', 'Crawford', 'Carter', 'Ripley', 'Reynolds'],
        'desc': ('The Ozark Plateau covers south-central Missouri with forested hills, springs and clear rivers. Branson and Table '
                 'Rock Lake draw millions of visitors, Rolla is home to Missouri University of Science and Technology, Fort '
                 'Leonard Wood trains soldiers near Waynesville, and West Plains, Lebanon and Houston are the regional towns.'),
        'living': 'Tourism around Branson, the Army at Fort Leonard Wood, health care and small manufacturers, with long drives between larger towns.',
        'visit': 'Branson\'s shows and Silver Dollar City, Table Rock Lake, the Ozark National Scenic Riverways on the Current and Jacks Fork, and big springs such as Alley Spring.',
    },
    'Southeast Missouri': {
        'slug': 'southeast-missouri',
        'counties': ['Cape Girardeau', 'Scott', 'Mississippi', 'New Madrid', 'Pemiscot', 'Dunklin', 'Stoddard', 'Butler',
                     'Wayne', 'Bollinger', 'Perry', 'Ste. Genevieve', 'St. Francois', 'Madison', 'Iron', 'Washington'],
        'desc': ('Southeast Missouri runs from the old lead-mining hills of St. Francois and Washington counties and the French '
                 'colonial town of Ste. Genevieve down to Cape Girardeau on the Mississippi and the flat cotton and rice fields '
                 'of the Bootheel. Farmington, Sikeston, Poplar Bluff and Kennett are the main regional towns.'),
        'living': 'Agriculture, health care, Southeast Missouri State University in Cape Girardeau and manufacturing, with low housing costs.',
        'visit': 'Ste. Genevieve National Historical Park, Elephant Rocks and Johnson\'s Shut-Ins state parks, Taum Sauk Mountain and the Cape Girardeau riverfront.',
    },
}
REGION_OF = {c: r for r, v in REGIONS.items() for c in v['counties']}

# ---------------------------------------------------------------- utilities (approximate; pages say "confirm by address")
AMEREN = ('Ameren Missouri', 'https://www.ameren.com/missouri')
EVERGY = ('Evergy', 'https://www.evergy.com/')
LIBERTY = ('Liberty Utilities', 'https://libertyenergyandwater.com/')
COOP = ('a rural electric cooperative', 'https://www.amec.org/')
# Ameren Missouri: counties with a service-area sheet in its electric tariff ("Service areas by county", sheets A-H, I-N, O-Z, ameren.com).
_AMEREN_CO = ['Adair', 'Audrain', 'Bollinger', 'Boone', 'Caldwell', 'Callaway', 'Camden', 'Cape Girardeau', 'Carroll', 'Chariton', 'Clark',
              'Clay', 'Clinton', 'Cole', 'Cooper', 'Crawford', 'Daviess', 'DeKalb', 'Dunklin', 'Franklin', 'Gasconade', 'Gentry', 'Howard',
              'Iron', 'Jefferson', 'Knox', 'Lewis', 'Lincoln', 'Linn', 'Livingston', 'Madison', 'Maries', 'Marion', 'Miller', 'Mississippi',
              'Moniteau', 'Monroe', 'Montgomery', 'Morgan', 'New Madrid', 'Osage', 'Pemiscot', 'Pettis', 'Pike', 'Ralls', 'Randolph', 'Ray',
              'Reynolds', 'Saline', 'Schuyler', 'Scotland', 'Scott', 'St. Charles', 'St. Francois', 'St. Louis', 'St. Louis City',
              'Ste. Genevieve', 'Stoddard', 'Sullivan', 'Warren', 'Washington']
# Evergy is listed first where it is the main utility (Kansas City, St. Joseph and west-central Missouri).
_EVERGY_CO = ['Jackson', 'Clay', 'Platte', 'Cass', 'Ray', 'Lafayette', 'Clinton', 'Caldwell', 'Bates', 'Johnson', 'Pettis',
              'Saline', 'Henry', 'Buchanan', 'Andrew', 'Nodaway', 'Holt', 'Atchison', 'Carroll', 'Livingston', 'Benton', 'St. Clair', 'DeKalb',
              'Grundy', 'Vernon']
_LIBERTY_CO = ['Jasper', 'Newton', 'McDonald', 'Barry', 'Lawrence', 'Barton', 'Dade', 'Stone', 'Taney', 'Christian', 'Vernon',
               'Cedar', 'Polk', 'Greene', 'Webster', 'Dallas', 'Hickory', 'St. Clair']
ELECTRIC_COUNTY = {}
for _c in sorted(set(_AMEREN_CO) | set(_EVERGY_CO) | set(_LIBERTY_CO)):
    ELECTRIC_COUNTY[_c] = ([EVERGY] if _c in _EVERGY_CO else []) + ([AMEREN] if _c in _AMEREN_CO else []) \
        + ([LIBERTY] if _c in _LIBERTY_CO else []) + [COOP]
DEFAULT_ELECTRIC = [COOP]
# Cities that run their own electric utility (American Public Power Association member list for Missouri), shown as
# "City of X municipal electric utility" with the city's own website.
MUNICIPAL_ELECTRIC = {'Springfield': ('City Utilities of Springfield', 'https://www.cityutilities.net/'),
                      **{c: 'muni' for c in ('Albany', 'Ava', 'Bethany', 'Butler', 'Cabool', 'California', 'Cameron', 'Carrollton', 'Carthage', 'Centralia', 'Chillicothe', 'Columbia', 'Crane', 'Cuba', 'Easton', 'El Dorado Springs', 'Farmington', 'Fayette', 'Fredericktown', 'Fulton', 'Gallatin', 'Gilman City', 'Hannibal', 'Harrisonville', 'Hermann', 'Higginsville', 'Houston', 'Hunnewell', 'Independence', 'Jackson', 'Kahoka', 'Kennett', 'Kirkwood', 'La Plata', 'Lamar', 'Lebanon', 'Liberal', 'Linneus', 'Lockwood', 'Macon', 'Malden', 'Mansfield', 'Marceline', 'Marshall', 'Meadville', 'Memphis', 'Milan', 'Mindenmines', 'Monett', 'Monroe City', 'Mount Vernon', 'Mountain View', 'New Madrid', 'Newburg', 'Nixa', 'Odessa', 'Osceola', 'Palmyra', 'Paris', 'Perry', 'Poplar Bluff', 'Richland', 'Rock Port', 'Rolla', 'Salem', 'Salisbury', 'Seymour', 'Shelbina', 'Sikeston', 'Slater', 'St. James', 'St. Robert', 'Stanberry', 'Steelville', 'Sullivan', 'Thayer', 'Trenton', 'Unionville', 'Vandalia', 'Waynesville', 'West Plains', 'Willow Springs', 'Winona')}}

SPIRE = ('Spire', 'https://www.spireenergy.com/')
CU_SPRINGFIELD = ('City Utilities of Springfield', 'https://www.cityutilities.net/')
SUMMIT = ('Summit Natural Gas of Missouri', 'https://www.summitnaturalgas.com/')
# Spire: its Eastern and Western Missouri service-area pages (spireenergy.com) list these counties.
_SPIRE_GAS = ['St. Louis City', 'St. Louis', 'St. Charles', 'Jefferson', 'Franklin', 'Crawford', 'Butler', 'Iron', 'Madison', 'St. Francois',
              'Ste. Genevieve', 'Andrew', 'Barry', 'Barton', 'Buchanan', 'Carroll', 'Cass', 'Cedar', 'Christian', 'Clay', 'Clinton', 'Cooper',
              'Dade', 'DeKalb', 'Greene', 'Henry', 'Howard', 'Jackson', 'Jasper', 'Johnson', 'Lafayette', 'Lawrence', 'McDonald', 'Moniteau',
              'Newton', 'Pettis', 'Platte', 'Ray', 'Saline', 'Stone', 'Vernon']
_GAS_FIRST = {**{c: [CU_SPRINGFIELD] for c in ('Greene',)},
              **{c: [AMEREN] for c in ('Boone', 'Cole', 'Callaway', 'Cape Girardeau', 'Audrain', 'Scott', 'Moniteau', 'Osage')},
              **{c: [LIBERTY] for c in ('Adair', 'Marion', 'Ralls', 'Dunklin', 'Butler', 'New Madrid', 'Pemiscot', 'Stoddard')},
              **{c: [SUMMIT] for c in ('Taney', 'Stone', 'Camden', 'Miller')}}
GAS_COUNTY = {c: _GAS_FIRST.get(c, []) + ([SPIRE] if c in _SPIRE_GAS else []) for c in set(_GAS_FIRST) | set(_SPIRE_GAS)}

# ---------------------------------------------------------------- transit
TRANSIT = {
    'St. Louis City': ('Metro Transit St. Louis (MetroLink and MetroBus)', 'https://www.metrostlouis.org/'),
    'St. Louis': ('Metro Transit St. Louis (MetroLink and MetroBus)', 'https://www.metrostlouis.org/'),
    'Jackson': ('RideKC buses and streetcar', 'https://ridekc.org/'),
    'Clay': ('RideKC', 'https://ridekc.org/'),
    'Platte': ('RideKC', 'https://ridekc.org/'),
}

# ---------------------------------------------------------------- area codes (most of each county; overlays need 10-digit dialing)
AREA_CODE_COUNTY = {}
for c in ('St. Louis City',): AREA_CODE_COUNTY[c] = ['314', '557']
AREA_CODE_COUNTY['St. Louis'] = ['314', '557', '636']
for c in ('St. Charles', 'Jefferson', 'Franklin', 'Warren', 'Lincoln'): AREA_CODE_COUNTY[c] = ['636']
for c in ('Jackson', 'Clay', 'Platte', 'Cass', 'Buchanan', 'Ray', 'Clinton', 'Andrew', 'Caldwell', 'DeKalb'): AREA_CODE_COUNTY[c] = ['816', '975']
for c in ('Lafayette', 'Bates', 'Johnson', 'Pettis', 'Saline', 'Henry', 'Benton', 'Nodaway', 'Atchison', 'Holt', 'Worth', 'Gentry',
          'Harrison', 'Daviess', 'Grundy', 'Mercer', 'Livingston', 'Carroll', 'Putnam', 'Schuyler', 'Sullivan', 'Adair',
          'Linn', 'Macon', 'Chariton', 'Randolph', 'Howard', 'Cooper', 'Scotland', 'Knox', 'Clark'): AREA_CODE_COUNTY[c] = ['660']
for c in ('Greene', 'Christian', 'Webster', 'Polk', 'Dallas', 'Hickory', 'Cedar', 'Barton', 'Dade', 'Jasper', 'Lawrence', 'Newton',
          'McDonald', 'Barry', 'Taney', 'Stone', 'Ozark', 'Douglas', 'Wright', 'Laclede', 'Texas', 'Howell', 'Oregon', 'Vernon',
          'St. Clair'): AREA_CODE_COUNTY[c] = ['417']
DEFAULT_AREA = ['573', '235']   # the rest of eastern, central and southeastern Missouri

# ---------------------------------------------------------------- statewide links
L = {
    'dor': 'https://dor.mo.gov/',
    'dor_mv': 'https://dor.mo.gov/motor-vehicle/',
    'dor_new': 'https://dor.mo.gov/forms/Title-and-Registration-for-New-Resident.pdf',
    'dor_dl': 'https://dor.mo.gov/driver-license/',
    'dor_tax': 'https://dor.mo.gov/taxation/',
    'sos_elections': 'https://www.sos.mo.gov/elections',
    'register': 'https://s1.sos.mo.gov/elections/voterregistration/',
    'jobs': 'https://jobs.mo.gov/',
    'mydss': 'https://mydss.mo.gov/',
    'mo211': 'https://www.211helps.org/',
    'healthcare': 'https://www.healthcare.gov/',
    'dese': 'https://dese.mo.gov/',
    'nces': 'https://nces.ed.gov/ccd/schoolsearch/',
    'nces_district': 'https://nces.ed.gov/ccd/districtsearch/district_detail.asp?ID2=',
    'fcc': 'https://broadbandmap.fcc.gov/',
    'modot': 'https://traveler.modot.org/map/',
    'parks': 'https://mostateparks.com/',
    'travel': 'https://www.visitmo.com/',
    'mdc': 'https://mdc.mo.gov/',
    'mo_gov': 'https://mo.gov/',
    'weather': 'https://forecast.weather.gov/',
    'katy': 'https://mostateparks.com/park/katy-trail-state-park',
}

STATE_LINKS = [
    ('Missouri Department of Revenue &mdash; driver licenses, titles and plates', L['dor_mv']),
    ('Register to vote in Missouri', L['register']),
    ('MoJobs &mdash; state job center', L['jobs']),
    ('myDSS &mdash; SNAP, MO HealthNet and child care help', L['mydss']),
    ('Missouri 211 &mdash; local help by phone or online', L['mo211']),
    ('MoDOT Traveler Information Map &mdash; road conditions', L['modot']),
    ('Missouri State Parks', L['parks']),
    ('Visit Missouri', L['travel']),
]

# ---------------------------------------------------------------- extra detail for larger and better-known towns
CUSTOM = {
    'Kansas City': {
        'tagline': 'Missouri\'s largest city, known for jazz, barbecue and fountains',
        'employers': 'Federal government agencies, Cerner (Oracle Health), Hallmark, H&R Block, Saint Luke\'s and University Health hospitals, Burns & McDonnell',
        'attractions': [
            ('National WWI Museum and Memorial', 'https://www.theworldwar.org/', 'America\'s official World War I museum, beneath the Liberty Memorial tower'),
            ('Nelson-Atkins Museum of Art', 'https://nelson-atkins.org/', 'A major art museum with free general admission and a sculpture park with giant shuttlecocks'),
            ('Negro Leagues Baseball Museum', 'https://nlbm.com/', 'The story of Black professional baseball, in the 18th and Vine Jazz District'),
            ('American Jazz Museum', 'https://americanjazzmuseum.org/', 'Kansas City jazz history and the Blue Room club'),
            ('Country Club Plaza', None, 'A 1920s shopping district built in Spanish style, lit up for the holidays each year'),
        ],
    },
    'St. Louis': {
        'tagline': 'The Gateway City on the Mississippi, an independent city since 1876',
        'employers': 'BJC HealthCare, Washington University in St. Louis and Anheuser-Busch in the city, and Boeing, Centene, Edward Jones and Mercy elsewhere in the metro area',
        'attractions': [
            ('Gateway Arch National Park', 'https://www.nps.gov/jeff/', 'The 630-foot stainless steel arch, its tram to the top and the museum beneath it'),
            ('Forest Park', 'https://www.forestparkforever.org/', 'A park larger than Central Park with the free Saint Louis Zoo, Art Museum and History Museum'),
            ('Missouri Botanical Garden', 'https://www.missouribotanicalgarden.org/', 'One of the oldest botanical gardens in the country, with a large Japanese garden'),
            ('Saint Louis Zoo', 'https://www.stlzoo.org/', 'A free zoo in Forest Park'),
            ('City Museum', 'https://www.citymuseum.org/', 'A climbable playground of tunnels, slides and salvaged architecture in an old shoe factory'),
        ],
    },
    'Springfield': {
        'tagline': 'The Queen City of the Ozarks and the birthplace of Route 66',
        'employers': 'CoxHealth, Mercy Hospital Springfield, Bass Pro Shops, O\'Reilly Auto Parts, Missouri State University',
        'attractions': [
            ('Wonders of Wildlife National Museum and Aquarium', 'https://wondersofwildlife.org/', 'A large aquarium and wildlife museum next to the original Bass Pro Shops'),
            ('Fantastic Caverns', 'https://www.fantasticcaverns.com/', 'A cave toured entirely by jeep-drawn tram, just north of the city'),
            ('Route 66 in Springfield', None, 'Historic motor courts, signs and the Birthplace of Route 66 Festival along the old highway'),
        ],
    },
    'Columbia': {
        'tagline': 'College town and home of the University of Missouri',
        'employers': 'University of Missouri and MU Health Care, Boone Health, Veterans United Home Loans, Shelter Insurance, Columbia Public Schools',
        'attractions': [
            ('Rock Bridge Memorial State Park', 'https://mostateparks.com/park/rock-bridge-memorial-state-park', 'A natural rock bridge, caves and the Devil\'s Icebox at the south edge of town'),
            ('Katy Trail State Park', 'https://mostateparks.com/park/katy-trail-state-park', 'Reached from Columbia by the MKT Trail, for cycling along the Missouri River'),
            ('University of Missouri', 'https://missouri.edu/', 'Francis Quadrangle and its famous columns, plus museums on campus'),
        ],
    },
    'Independence': {
        'tagline': 'Hometown of Harry S. Truman and a starting point of the western trails',
        'attractions': [
            ('Harry S. Truman Library and Museum', 'https://www.trumanlibrary.gov/', 'The presidential library of the 33rd president'),
            ('Harry S Truman National Historic Site', 'https://www.nps.gov/hstr/', 'Ranger-led tours of the Truman Home on North Delaware Street'),
            ('National Frontier Trails Museum', None, 'Exhibits on the Santa Fe, Oregon and California trails, which set out from Independence'),
        ],
    },
    'Branson': {
        'tagline': 'The Ozarks\' live-entertainment capital on Lake Taneycomo',
        'employers': 'Silver Dollar City Attractions, Cox Medical Center Branson, theaters, resorts and restaurants',
        'attractions': [
            ('Silver Dollar City', 'https://www.silverdollarcity.com/', 'An 1880s-themed amusement park known for crafts, roller coasters and festivals'),
            ('Table Rock Lake', None, 'A large reservoir west of town for boating, fishing and swimming'),
            ('Branson Landing', None, 'Shops and restaurants on the Lake Taneycomo waterfront with a fountain show'),
            ('Branson\'s theaters', None, 'Dozens of live music, comedy and variety shows along 76 Country Boulevard'),
        ],
    },
    'Hannibal': {
        'tagline': 'Mark Twain\'s boyhood town on the Mississippi River',
        'attractions': [
            ('Mark Twain Boyhood Home and Museum', 'https://marktwainmuseum.org/', 'Twain\'s childhood home and museum buildings in the historic district'),
            ('Mark Twain Cave', None, 'The cave Tom Sawyer and Becky Thatcher get lost in, open for guided tours'),
            ('Cardiff Hill and the lighthouse', None, 'Steps up to a memorial lighthouse with a view over the river and town'),
        ],
    },
    'Jefferson City': {
        'tagline': 'Missouri\'s capital city on the Missouri River',
        'employers': 'State of Missouri, Capital Region Medical Center, SSM Health St. Mary\'s, Scholastic, Jefferson City Public Schools',
        'attractions': [
            ('Missouri State Capitol', None, 'The 1917 Capitol, with free tours and murals by Thomas Hart Benton in the House Lounge'),
            ('Katy Trail State Park', 'https://mostateparks.com/park/katy-trail-state-park', 'Reached across the river by the Missouri River bridge bike path'),
            ('Missouri State Penitentiary', None, 'Tours of the decommissioned 1836 prison, once called the bloodiest 47 acres in America'),
        ],
    },
    'St. Joseph': {
        'tagline': 'Where the Pony Express began in 1860',
        'attractions': [
            ('Pony Express National Museum', 'https://ponyexpress.org/', 'The Pikes Peak Stables where the first westbound rider set out'),
            ('Jesse James Home Museum', None, 'The house where the outlaw Jesse James was shot in 1882'),
            ('Glore Psychiatric Museum', None, 'A museum of the history of mental health treatment in a former state hospital building'),
        ],
    },
    'Ste. Genevieve': {
        'tagline': 'Missouri\'s oldest European settlement, founded by French colonists',
        'attractions': [
            ('Ste. Genevieve National Historical Park', 'https://www.nps.gov/stge/', 'French colonial vertical-log houses from the late 1700s'),
            ('Historic downtown', None, 'Shops, wineries and bed-and-breakfasts in one of the oldest towns west of the Mississippi'),
        ],
    },
    'Joplin': {
        'tagline': 'Route 66 city near the Kansas and Oklahoma lines',
        'employers': 'Freeman Health System, Mercy Hospital Joplin, Missouri Southern State University, manufacturers and trucking companies',
        'attractions': [
            ('George Washington Carver National Monument', 'https://www.nps.gov/gwca/', 'The boyhood home of the scientist, near Diamond, about 15 minutes southeast'),
            ('Route 66 Mural Park', None, 'Murals and a classic-car display on Main Street along old Route 66'),
        ],
    },
    'Cape Girardeau': {
        'tagline': 'River city and home of Southeast Missouri State University',
        'attractions': [
            ('Mississippi River Tales mural', None, 'A long mural on the floodwall telling the city\'s history'),
            ('Trail of Tears State Park', 'https://mostateparks.com/park/trail-tears-state-park', 'Bluffs and trails north of town that mark the Cherokee crossing of the Mississippi'),
        ],
    },
    'St. Charles': {
        'tagline': 'Missouri\'s first capital, on the Missouri River',
        'attractions': [
            ('Historic Main Street', None, 'A brick-paved street of 1800s buildings, shops and restaurants along the river'),
            ('First Missouri State Capitol State Historic Site', 'https://mostateparks.com/historic-site/first-missouri-state-capitol-state-historic-site', 'Where the legislature met from 1821 to 1826'),
            ('Katy Trail State Park', 'https://mostateparks.com/park/katy-trail-state-park', 'The trail runs through Frontier Park on the riverfront'),
        ],
    },
    'Hermann': {
        'tagline': 'German wine town on the Missouri River',
        'attractions': [
            ('Hermann wineries', None, 'Stone Hill and other wineries on the hills above town, busy during Oktoberfest weekends'),
            ('Deutschheim State Historic Site', 'https://mostateparks.com/historic-site/deutschheim-state-historic-site', 'Homes of German immigrants from the 1840s'),
        ],
    },
    'Lee\'s Summit': {'tagline': 'Large Kansas City suburb with a historic downtown'},
    'O\'Fallon': {'tagline': 'One of Missouri\'s largest suburbs, in St. Charles County'},
    'Lake Ozark': {'tagline': 'Lake of the Ozarks town at Bagnell Dam'},
    'Osage Beach': {'tagline': 'Lake of the Ozarks shopping and resort town'},
    'Rolla': {'tagline': 'Home of Missouri University of Science and Technology'},
    'Kirksville': {'tagline': 'College town and regional center of northeast Missouri'},
    'Sedalia': {'tagline': 'Home of the Missouri State Fair and Scott Joplin\'s ragtime'},
    'Mansfield': {'tagline': 'Where Laura Ingalls Wilder wrote the Little House books'},
    'Marceline': {'tagline': 'Walt Disney\'s boyhood hometown'},
    'Lamar': {'tagline': 'Birthplace of President Harry S. Truman'},
    'Florida': {'tagline': 'Tiny village where Mark Twain was born'},
}

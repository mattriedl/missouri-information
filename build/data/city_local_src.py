# Source for build/data/city_local.json: hand-researched local guides for the largest Missouri cities.
# Run: python3 build/data/city_local_src.py  (writes build/data/city_local.json)
# Every section is original writing checked against the sources listed for each city.
# Keep facts stable (no prices, fares, hours or future plans) and point readers to the official source for anything that changes.
import json, os

UPDATED = '2026-12-28'

CITIES = {'kansas-city': {'intro': 'Kansas City is a big, spread-out city that reaches into four counties on the Missouri side of the state line. People come '
                          'for its jazz history, a celebrated park and boulevard system, pro sports and a wide mix of historic neighborhoods.',
                 'areas': [('River Market',
                            'The city&rsquo;s original neighborhood on the Missouri River, now an easy streetcar ride from downtown.'),
                           ('Crossroads Arts District',
                            'A district of galleries, studios, restaurants and hotels just south of downtown, best known for its First Fridays art '
                            'nights.'),
                           ('18th &amp; Vine', 'The historic jazz district, home to the American Jazz Museum and the Negro Leagues Baseball Museum.'),
                           ('Westport',
                            'Once a separate town and later annexed by the city, Westport is packed with restaurants, shops and nightlife.'),
                           ('Country Club Plaza',
                            'An outdoor shopping and dining district that lights up every Thanksgiving night, with UMKC&rsquo;s Volker Campus at its '
                            'south end.'),
                           ('Brookside', 'One of the established neighborhoods of the Country Club District, along with Sunset Hill.')],
                 'sections': [('Getting around',
                               ['KCATA runs RideKC buses across the region, including MAX rapid lines on Prospect and Troost and a route to the '
                                'airport.',
                                'The KC Streetcar is fare-free and runs from the Riverfront through downtown to UMKC.',
                                'Amtrak serves Kansas City Union Station with the Southwest Chief between Chicago and Los Angeles and the Missouri '
                                'River Runner to St. Louis.',
                                'Interstates 70, 35, 29, 49 and the I-435 loop all serve the city.',
                                'Kansas City International Airport (MCI) now operates from a single new terminal.']),
                              ('Where people work',
                               ['H&amp;R Block&rsquo;s headquarters stands at 13th and Main downtown.',
                                'Engineering firm Burns &amp; McDonnell runs its world headquarters on Ward Parkway.',
                                'Health care is a big employer, including Children&rsquo;s Mercy and University Health.']),
                              ('Parks and the outdoors',
                               ['Swope Park, the city&rsquo;s largest at about 1,805 acres, holds the Kansas City Zoo, Starlight Theatre, Lakeside '
                                'Nature Center, golf and soccer fields.',
                                'Loose Park on Wornall Road is home to the Laura Conyers Smith Municipal Rose Garden, a favorite spot when the roses '
                                'bloom.',
                                'The park and boulevard system grew from a plan by landscape architect George Kessler in the 1890s.']),
                              ('Schools, colleges and hospitals',
                               ['Kansas City Public Schools covers part of the city, while other areas fall in districts such as North Kansas City, '
                                'Park Hill and Hickman Mills.',
                                'UMKC has its Volker Campus by the Plaza and a Health Sciences Campus in the hospital district; Rockhurst '
                                'University, the Kansas City Art Institute and Metropolitan Community College are also here.',
                                'University Health Truman Medical Center is the primary teaching hospital for the UMKC School of Medicine and a '
                                'Level 1 trauma center.',
                                'Children&rsquo;s Mercy&rsquo;s Adele Hall Campus on Gillham Road is the region&rsquo;s only Level I pediatric '
                                'trauma center.']),
                              ('Events and local life',
                               ['On the first Friday of every month, crowds fill the Crossroads for gallery openings, murals, art vendors and live '
                                'performances.',
                                'The Plaza Lighting Ceremony on Thanksgiving night has been a tradition since 1929.',
                                'The Kansas City Current play at CPKC Stadium on the riverfront, described as the world&rsquo;s first stadium built '
                                'for a women&rsquo;s professional team.',
                                'The Royals (Kauffman Stadium) and the Chiefs (Arrowhead Stadium) play side by side at the Truman Sports Complex off '
                                'I-70.']),
                              ('Good to know before you move',
                               ['The city lies in Jackson, Clay, Platte and Cass counties, so your county and school district depend on the exact '
                                'address.',
                                'For city services or to report a problem, call 311 or use the myKCMO app.',
                                'Comparing parts of town? Start with our <a href="/blog/kansas-city-neighborhoods/">Kansas City neighborhoods '
                                'guide</a>.'])],
                 'faq': [('Is the KC Streetcar free?', 'Yes. The streetcar is fare-free and runs from the Riverfront through downtown to UMKC.'),
                         ('Is Kansas City, Missouri the same city as Kansas City, Kansas?',
                          'No. They are two separate cities with their own governments, divided by the state line.')],
                 'sources': [('City of Kansas City, Missouri', 'https://www.kcmo.gov/'),
                             ('RideKC / KCATA', 'https://ridekc.org/kcata/'),
                             ('KC Streetcar', 'https://kcstreetcar.org/'),
                             ('KC Parks', 'https://kcparks.org/'),
                             ('Kansas City Union Station', 'https://unionstation.org/'),
                             ('University of Missouri-Kansas City', 'https://www.umkc.edu/')]},
 'independence': {'intro': 'Independence is a historic city just east of Kansas City and one of the two county seats of Jackson County. It is where '
                           'Harry S. Truman grew up and is buried, and its old Square once sent pioneers west on the Santa Fe, California and Oregon '
                           'trails.',
                  'areas': [('Independence Square',
                             'The historic heart of the city, centered on the Historic Truman Courthouse, where a marker notes the starting point of '
                             'the three trails.'),
                            ('Truman neighborhood',
                             'Tree-lined, walkable streets northwest of the Square with homes from the late 1800s through the mid-1900s, part of a '
                             'National Historic Landmark district around the Truman Home.'),
                            ('Englewood/Procter',
                             'A central-west area of mostly early 1900s homes in Craftsman, Prairie and other styles, close to the Square and the '
                             'Englewood Business District.'),
                            ('Mount Washington/Fairmount',
                             'A northwest area that was once a summer retreat for Kansas City families, now valued for its varied older housing and '
                             'quick access to I-435 and I-70.'),
                            ('East side near I-70 and I-470',
                             'The area around the I-70 and I-470 interchange, where Centerpoint Medical Center and Cable Dahmer Arena are located.')],
                  'sections': [('Getting around',
                                ['Interstate 70 links Independence with Kansas City, Columbia and St. Louis, and I-470 runs south toward Lee&rsquo;s '
                                 'Summit.',
                                 'U.S. 24 connects the city with Kansas City and passes through the Fairmount Business District.',
                                 'Amtrak&rsquo;s Missouri River Runner, which runs between Kansas City and St. Louis, stops in Independence.',
                                 'RideKC runs bus service to Independence, including its 24 Independence route.']),
                               ('Where people work',
                                ['Major employers listed by the city include Centerpoint Medical Center, the Independence School District and the '
                                 'City of Independence.',
                                 'Industrial employers on the city&rsquo;s list include Unilever and Olin Winchester, and the Lake City Army '
                                 'Ammunition Plant is based in Independence.',
                                 'The Community of Christ keeps its international headquarters, including its Temple and Auditorium, on West Walnut '
                                 'Street.']),
                               ('Parks and the outdoors',
                                ['George Owens Nature Park has two fishing lakes, butterfly and rain gardens, picnic areas and the DeWitt Nature '
                                 'Center.',
                                 'The Little Blue Trace Trail is a popular year-round starting point for walks and bike rides.',
                                 'Self-guided history trails, inspired by Truman&rsquo;s daily walks, cover his life, Civil War sites and other '
                                 'chapters of local history.']),
                               ('Schools, colleges and hospitals',
                                ['The city is served by four school districts: Independence, Blue Springs, Fort Osage and Raytown.',
                                 'Metropolitan Community College&ndash;Blue River is in Independence, and Graceland University has an Independence '
                                 'campus.',
                                 'Centerpoint Medical Center is a Level II trauma center, the only one in eastern Jackson County, and a certified '
                                 'primary stroke center.']),
                               ('Events and local life',
                                ['SantaCaliGon Days fills the Square every Labor Day weekend to celebrate the city&rsquo;s trail history.',
                                 'The Kansas City Mavericks of the ECHL play hockey at Cable Dahmer Arena, which the city owns.',
                                 'Visitors can tour the Truman Home on North Delaware Street, and the Truman Presidential Library and Museum is '
                                 'where Harry and Bess Truman are buried.']),
                               ('Good to know before you move',
                                ['The City of Independence runs its own power, water and wastewater utilities, and Independence Power &amp; Light '
                                 'has served the city since 1901.',
                                 'Because four districts serve the city, check which school district a home is in before you buy or rent.',
                                 'For winter expectations, see <a href="/blog/does-it-snow-in-missouri/">Does it snow in Missouri?</a>'])],
                  'faq': [('Who provides electricity in Independence, Missouri?',
                           'Independence Power &amp; Light, a municipal electric utility owned by the city since 1901.'),
                          ('What school district is Independence in?',
                           'Independence is served by four districts: Independence, Blue Springs, Fort Osage and Raytown, so it depends on the '
                           'address.'),
                          ('Where is Harry Truman buried?',
                           'Harry and Bess Truman are buried in the courtyard of the Truman Presidential Library and Museum in Independence.')],
                  'sources': [('City of Independence', 'https://www.independencemo.gov/'),
                              ('Visit Independence', 'https://visitindependence.com/'),
                              ('Harry S Truman National Historic Site (NPS)', 'https://www.nps.gov/hstr/'),
                              ('Truman Library', 'https://www.trumanlibrary.gov/'),
                              ('Metropolitan Community College', 'https://www.mcckc.edu/')]},
 'lees-summit': {'intro': 'Lee&rsquo;s Summit is a large suburb on the southeast side of the Kansas City area, spread across Jackson and Cass '
                          'counties. It offers a historic downtown with its own train depot, a large school district and easy access to lakes and '
                          'big county parks.',
                 'areas': [('Downtown Lee&rsquo;s Summit',
                            'A roughly ten-block by ten-block historic downtown at the center of the city and the home of Oktoberfest.'),
                           ('New Longview', 'A neighborhood built on part of the former Longview Farm estate.'),
                           ('Lakewood', 'Homes around Lakewood Lakes, one of the man-made reservoirs in and around the city.'),
                           ('Raintree Lake', 'A lake community built around another of the area&rsquo;s man-made reservoirs.'),
                           ('Summit Woods and Summit Fair', 'The city&rsquo;s main shopping centers, with big-box stores and restaurants.')],
                 'sections': [('Getting around',
                               ['Interstate 470, U.S. 50 and Missouri 291 are the main roads, with I-470 linking the city to Kansas City and '
                                'Independence.',
                                'Amtrak&rsquo;s Missouri River Runner stops at the city&rsquo;s train depot on its way between Kansas City and St. '
                                'Louis.',
                                'The RideKC 550 Lee&rsquo;s Summit Express runs weekday commuter trips to downtown Kansas City from a park-and-ride '
                                'near U.S. 50 and Chipman Road.',
                                'RideKC Lee&rsquo;s Summit offers door-to-door demand response trips within the city limits.']),
                              ('Where people work',
                               ['GEHA is headquartered in Lee&rsquo;s Summit.',
                                'Major employers listed by the Lee&rsquo;s Summit Economic Development Council include Lee&rsquo;s Summit R-7 '
                                'Schools, the USCIS National Benefits Center, John Knox Village and Saint Luke&rsquo;s Health System.',
                                'Local business recruitment targets advanced manufacturing, aerospace, health care and information technology.']),
                              ('Parks and the outdoors',
                               ['Legacy Park is the city&rsquo;s 692-acre community park, with a 22-acre lake, a 4.7-mile trail, ballfields, disc '
                                'golf, an amphitheater and a community center.',
                                'Jackson County&rsquo;s Longview Lake Park, just south of I-470, has a public beach, marina, campground and trails.',
                                'Fleming Park, Jackson County&rsquo;s largest park, is home to Lake Jacomo, known for sailing and fishing.']),
                              ('Schools, colleges and hospitals',
                               ['Lee&rsquo;s Summit R-7 covers about 117 square miles, including Lee&rsquo;s Summit, Greenwood, Lake Lotawana and '
                                'Lake Winnebago, with three high schools: Lee&rsquo;s Summit, Lee&rsquo;s Summit North and Lee&rsquo;s Summit West.',
                                'Metropolitan Community College&ndash;Longview and UCM Lee&rsquo;s Summit, the University of Central '
                                'Missouri&rsquo;s Kansas City-area campus, offer two-year, four-year and graduate options.',
                                'Saint Luke&rsquo;s East Hospital, a 238-bed hospital that opened in 2006, and HCA Midwest&rsquo;s Lee&rsquo;s '
                                'Summit Medical Center both have emergency departments.']),
                              ('Events and local life',
                               ['Oktoberfest takes over historic downtown each September.',
                                'Legacy Blast brings a Fourth of July celebration and fireworks to Legacy Park.',
                                'Flights of Fancy fills the MCC&ndash;Longview campus with kites and food trucks each April.']),
                              ('Good to know before you move',
                               ['The city sells water and sewer service through Lee&rsquo;s Summit Water Utilities, which buys treated water from KC '
                                'Water and Independence.',
                                'R-7 also reaches into small parts of Blue Springs and Kansas City, so confirm the school assignment for any address '
                                'with the district.',
                                'Weighing suburbs? See our <a href="/blog/best-places-to-live-in-missouri/">best places to live in Missouri</a>.'])],
                 'faq': [('Can you take a train from Lee&rsquo;s Summit?',
                          'Yes. Amtrak&rsquo;s Missouri River Runner stops at the city&rsquo;s train depot, with service toward Kansas City and St. '
                          'Louis.'),
                         ('What school district serves Lee&rsquo;s Summit?',
                          'Most of the city is in the Lee&rsquo;s Summit R-7 School District, which runs three high schools. Check the '
                          'district&rsquo;s boundary map for a specific address.'),
                         ('What county is Lee&rsquo;s Summit in?',
                          'Lee&rsquo;s Summit lies mostly in Jackson County, with part of the city in Cass County.')],
                 'sources': [('City of Lee&rsquo;s Summit', 'https://cityofls.net/'),
                             ('Lee&rsquo;s Summit R-7 School District', 'https://lsr7.org/'),
                             ('Lee&rsquo;s Summit Economic Development Council', 'https://www.leessummit.org/'),
                             ('Jackson County Parks + Rec', 'https://www.jacksongov.org/'),
                             ('UCM Lee&rsquo;s Summit', 'https://ucmo.edu/about/locations/ucm-lees-summit-campus/')]},
 'st-joseph': {'intro': 'St. Joseph is a river city on the Missouri about an hour north of Kansas City and the county seat of Buchanan County. '
                        'Founded by fur trader Joseph Robidoux, it was the eastern end of the Pony Express, and today it pairs historic mansion '
                        'districts with a public university and a Level II trauma center.',
               'areas': [('Downtown',
                          'Home to the Missouri Theater, Coleman Hawkins Park and the Robidoux Row Museum, built by the city&rsquo;s founder to '
                          'house pioneers heading west.'),
                         ('Museum Hill',
                          'A National Register historic district with grand mansions, small working-class homes and brick sidewalks, including the '
                          'Wyeth-Tootle Mansion.'),
                         ('Old Town North',
                          'A neighborhood that takes in the Hall Street historic district of Gilded Age mansions and the Cathedral Hill historic '
                          'district, where revitalization work is underway.'),
                         ('Robidoux Hill',
                          'A small, mostly residential historic district of Italianate, Second Empire and Queen Anne homes near downtown.'),
                         ('South St. Joseph', 'The south side, where the city&rsquo;s stockyards and packinghouses grew up.'),
                         ('Belt Highway', 'The east side corridor where many of the city&rsquo;s stores are grouped.')],
               'sections': [('Getting around',
                             ['Interstate 29 runs south to Kansas City and north toward Council Bluffs, Iowa, and U.S. 36, the Pony Express Highway, '
                              'runs east to Cameron.',
                              'St. Joseph Transit (Go St. Joe) runs city bus routes, including one to Missouri Western, plus a demand response zone.',
                              'Rosecrans Memorial Airport serves general aviation and the Air National Guard; most travelers fly from Kansas City '
                              'International Airport.']),
                            ('Where people work',
                             ['Mosaic Life Care tops the list of the city&rsquo;s largest employers, followed by Triumph Foods and the St. Joseph '
                              'School District.',
                              'The 139th Airlift Wing of the Missouri Air National Guard flies C-130 Hercules aircraft from Rosecrans Air National '
                              'Guard Base.',
                              'Boehringer Ingelheim Animal Health, Tyson Foods, Missouri American Water and Missouri Western State University are '
                              'also major employers.']),
                            ('Parks and the outdoors',
                             ['The St. Joseph Parkway, designed by landscape architect George Burnap in 1918, links the city&rsquo;s main parks and '
                              'is listed on the National Register of Historic Places.',
                              'Krug Park, at the north end of the Parkway, covers 163 acres with a fishing lagoon, an amphitheater, rose gardens and '
                              'trails.',
                              'The Remington Nature Center sits on the Missouri River and mixes local history with nature exhibits.']),
                            ('Schools, colleges and hospitals',
                             ['The St. Joseph School District runs the city&rsquo;s public schools.',
                              'Missouri Western State University, home of the Griffons, is a public university whose roots go back to 1915.',
                              'Mosaic Life Care at St. Joseph&ndash;Medical Center is a state-designated Level II trauma center.']),
                            ('Events and local life',
                             ['The Kansas City Chiefs hold their summer training camp at Missouri Western State University.',
                              'The Apple Blossom Parade has rolled through town on the first Saturday in May since 1924.',
                              'The Pony Express National Museum fills the original Pikes Peak Stables, and the Patee House Museum, the Pony '
                              'Express&rsquo;s former eastern terminus, has the Jesse James Home on its grounds.',
                              'The St. Joseph Mustangs play summer collegiate baseball at Phil Welch Stadium, a WPA-built ballpark.']),
                            ('Good to know before you move',
                             ['Missouri American Water supplies the city from wells in the Missouri River alluvium.',
                              'The St. Joseph School District serves the city, so check which schools an address feeds before you buy.',
                              'Curious about other river towns? Browse our <a href="/blog/small-towns-in-missouri/">small towns in Missouri</a> '
                              'guide.'])],
               'faq': [('Where do the Chiefs hold training camp?', 'At Missouri Western State University in St. Joseph.'),
                       ('What is St. Joseph known for?',
                        'It was the eastern end of the Pony Express in 1860 and is where Jesse James was killed in 1882; both stories are told at '
                        'museums on Penn Street.'),
                       ('How far is St. Joseph from Kansas City?', 'It is roughly an hour&rsquo;s drive north of Kansas City on Interstate 29.')],
               'sources': [('City of St. Joseph', 'https://www.stjosephmo.gov/'),
                           ('Choose Saint Joseph (economic development)', 'https://choosesaintjoseph.com/'),
                           ('Pony Express National Historic Trail (NPS)', 'https://www.nps.gov/poex/'),
                           ('Missouri Western State University', 'https://www.missouriwestern.edu/'),
                           ('Mosaic Life Care', 'https://www.mymlc.com/')]},
 'st-louis': {'intro': 'St. Louis is an independent city on the Mississippi River, which means it is not part of St. Louis County. The city and '
                       'county split in 1876, and the county seat moved to Clayton. People choose the city for its historic brick neighborhoods, a '
                       'large free city park and major university and medical campuses.',
              'areas': [('Soulard',
                         'A historic neighborhood first settled by the French and later filled with German immigrants who made it a brewing center. '
                         'Its market hall dates to 1929.'),
                        ('The Hill',
                         'A neighborhood shaped by Italian immigrants, bounded by Kingshighway, Hampton and Manchester. Church, school and shops '
                         'have long been close to home.'),
                        ('Central West End',
                         'Grand homes on Westmoreland and Portland places, the mosaic-filled Cathedral Basilica and Forest Park next door, with the '
                         'Washington University Medical Campus nearby.'),
                        ('Lafayette Square',
                         'Victorian town houses around Lafayette Park, which the city calls its first public park. The area became a city historic '
                         'district in 1972.'),
                        ('Tower Grove South',
                         'A South City neighborhood between Arsenal, South Grand, Chippewa and Kingshighway. South Grand is known for Vietnamese '
                         'restaurants and small shops.')],
              'sections': [('Getting around',
                            ['Metro Transit, a Bi-State Development enterprise, runs MetroLink light rail and MetroBus. The Red Line links Lambert '
                             'Airport Terminal 1 with downtown and Illinois, and the Blue Line runs from Shrewsbury-Lansdowne I-44 into Illinois.',
                             'St. Louis Lambert International Airport is owned by the City of St. Louis but sits in St. Louis County, about 15 miles '
                             'northwest of downtown off I-70.',
                             'Amtrak trains stop at Gateway Station downtown, including the Missouri River Runner west to Kansas City and the Texas '
                             'Eagle.']),
                           ('Where people work',
                            ['Washington University and BJC HealthCare anchor the Washington University Medical Campus, home to Barnes-Jewish '
                             'Hospital and St. Louis Children&rsquo;s Hospital.',
                             'Saint Louis University and SSM Health Saint Louis University Hospital, which opened its new building on Grand '
                             'Boulevard in 2020, are major employers.',
                             'Anheuser-Busch is based at One Busch Place, and its brewery is the last of the many that once operated around '
                             'Soulard.']),
                           ('Parks and the outdoors',
                            ['Forest Park was dedicated in 1876 and is free to enter. It holds the Saint Louis Zoo, Saint Louis Art Museum, Saint '
                             'Louis Science Center, Missouri History Museum and The Muny.',
                             'Gateway Arch National Park is home to the 630-foot Arch, where trams carry visitors up to an observation room.',
                             'Tower Grove Park covers 289 acres in South City. Henry Shaw gave the land to the city, and it opened in 1872 with '
                             'ornate pavilions and gates.',
                             'The Missouri Botanical Garden, founded by Shaw in 1859, is a National Historic Landmark next door to Tower Grove '
                             'Park.']),
                           ('Schools, colleges and hospitals',
                            ['St. Louis Public Schools runs the city&rsquo;s public district, and the city also has charter and private options.',
                             'Saint Louis University, founded in 1818, was the first university west of the Mississippi River. Harris-Stowe State '
                             'University, founded in 1857, is the city&rsquo;s only HBCU.',
                             'Major hospitals include Barnes-Jewish, St. Louis Children&rsquo;s and SSM Health Saint Louis University Hospital, a '
                             'Level I trauma center.']),
                           ('Events and local life',
                            ['The Cardinals play at Busch Stadium downtown, which opened in 2006, and the Blues play at Enterprise Center.',
                             'St. Louis CITY SC plays its home soccer matches at Energizer Park in Downtown West.',
                             'Soulard hosts the city&rsquo;s <a href="/blog/st-louis-mardi-gras/">Mardi Gras</a> season, including the Grand Parade '
                             'and the Krewe of Barkus pet parade.',
                             'Fair Saint Louis has celebrated the Fourth of July on the Gateway Arch grounds since 1981, with a few years in Forest '
                             'Park.']),
                           ('Good to know before you move',
                            ['Check whether an address is inside city limits or in St. Louis County, since the two are separate governments. The '
                             'city has 79 official neighborhoods, covered in our <a href="/blog/st-louis-neighborhoods/">St. Louis neighborhoods '
                             'guide</a>.',
                             'The city&rsquo;s website has a School Search by Address tool that shows the assigned public elementary, middle and '
                             'high schools.',
                             'The City Water Division supplies water, MSD handles sewers, Ameren supplies electricity and Spire supplies natural '
                             'gas.'])],
              'faq': [('Is St. Louis in St. Louis County?',
                       'No. St. Louis has been an independent city since it separated from St. Louis County in 1876, and the county seat is '
                       'Clayton.'),
                      ('Can you take the train from the airport to downtown St. Louis?',
                       'Yes. MetroLink&rsquo;s Red Line starts at Lambert Airport Terminal 1 and runs through downtown.')],
              'sources': [('City of St. Louis', 'https://www.stlouis-mo.gov/'),
                          ('Metro Transit St. Louis', 'https://www.metrostlouis.org/'),
                          ('Forest Park Forever', 'https://forestparkforever.org/'),
                          ('Gateway Arch National Park (NPS)', 'https://www.nps.gov/jeff/'),
                          ('St. Louis County Library: 1876 city/county split',
                           'https://www.slcl.org/research-learn/genealogy/online-guide-st-louis-sources/1876-st-louis-city-county-split-and-its-effect-research'),
                          ('WashU Medicine: Medical Campus', 'https://medicine.washu.edu/about/medical-center/')]},
 'st-charles': {'intro': 'St. Charles sits on the Missouri River in St. Charles County and has been around since 1769, when it was known as Les '
                         'Petites C&ocirc;tes, or &ldquo;the little hills.&rdquo; It served as Missouri&rsquo;s first state capital from 1821 to '
                         '1826. People like living here for the brick-lined Main Street, the Katy Trail at their doorstep and bridges across the '
                         'river to St. Louis County.',
                'areas': [('Historic Main Street',
                           'A brick-lined downtown corridor inside the St. Charles Historic District, where buildings date from 1807 to the 1890s. '
                           'It is the stage for the city&rsquo;s biggest festivals.'),
                          ('Frenchtown',
                           'The neighborhood that grew from the original French Canadian village near the river, now known for antique shopping and '
                           'a self-guided walking tour.'),
                          ('Frontier Park and the riverfront',
                           'A 16-acre park beside Main Street with Missouri River views, a Katy Trail trailhead and a Lewis and Clark statue.'),
                          ('Lindenwood University area',
                           'The neighborhood around Lindenwood&rsquo;s campus, where the university has been part of town life since the Sibleys '
                           'started the school in 1832.'),
                          ('New Town at St. Charles',
                           'A planned neighborhood built on former farmland, organized around lakes and canals with a town center that includes a '
                           'chapel, market and green.')],
                'sections': [('Getting around',
                              ['I-70 crosses the Missouri River on the Blanchette Bridge. Route 370&rsquo;s Discovery Bridges, Route 364 and the '
                               'I-64 Boone Bridge are the other main crossings into St. Louis County.',
                               'St. Louis Lambert International Airport is less than 8 miles from the Family Arena, on the city&rsquo;s south side '
                               'near I-70.',
                               'Amtrak&rsquo;s Missouri River Runner does not stop in St. Charles. Nearby stations on the line include St. Louis, '
                               'Kirkwood and Washington.']),
                             ('Where people work',
                              ['Boeing has a facility in St. Charles that builds JDAM guidance kits for the military.',
                               'SSM Health St. Joseph Hospital&ndash;St. Charles is on First Capitol Drive in the city.',
                               'Tourism keeps many local businesses busy, and shops along the Katy Trail offer dining, bike rentals and lodging.']),
                             ('Parks and the outdoors',
                              ['Katy Trail State Park follows the old Missouri-Kansas-Texas rail line for 240 miles between Machens and Clinton, and '
                               'the state calls it the longest developed rail-trail in the country.',
                               'The Lewis &amp; Clark Boat House and Museum on the riverfront displays a full-size replica keelboat and two '
                               'pirogues.',
                               'The First Missouri State Capitol State Historic Site on South Main Street offers daily guided tours of the rooms '
                               'where the first legislature met.']),
                             ('Schools, colleges and hospitals',
                              ['The City of St. Charles School District is the city&rsquo;s namesake public district and runs the Lewis and Clark '
                               'Career Center.',
                               'The Francis Howell School District covers more than 150 square miles in the southeast corner of St. Charles County, '
                               'so check which district serves a given address.',
                               'Lindenwood University traces its founding to 1832 and its Lions became full NCAA Division I members of the Ohio '
                               'Valley Conference in 2025.',
                               'St. Charles Community College&rsquo;s main campus is in nearby Cottleville.']),
                             ('Events and local life',
                              ['The Festival of the Little Hills fills Main Street and Frontier Park each August with more than 300 arts and crafts '
                               'vendors, and it has run since 1971.',
                               'Riverfest is the city&rsquo;s Fourth of July festival in Frontier Park, with a Jaycees parade, live music and '
                               'fireworks.',
                               'Christmas Traditions brings costumed Santas from around the world and carolers to Main Street during the holiday '
                               'season, a tradition for more than 50 years.']),
                             ('Good to know before you move',
                              ['Lewis and Clark&rsquo;s expedition set out up the Missouri from St. Charles on May 21, 1804, and you will see that '
                               'history marked all along the riverfront.',
                               'School district lines and city limits do not always match in St. Charles County, so confirm the district for any '
                               'home you are considering.',
                               'Commutes to St. Louis County cross the Missouri River on one of a few bridges, so test the drive at rush hour.'])],
                'faq': [('Was St. Charles the capital of Missouri?',
                         'Yes. The legislature first met in St. Charles in 1821, and the city was the temporary capital until Jefferson City&rsquo;s '
                         'Capitol was ready in 1826.'),
                        ('When is the Festival of the Little Hills?',
                         'It is held in late August each year on Historic Main Street and in Frontier Park.')],
                'sources': [('Greater St. Charles Convention &amp; Visitors Bureau', 'https://www.discoverstcharles.com/'),
                            ('Missouri State Parks: First Missouri State Capitol',
                             'https://mostateparks.com/historic-site/first-missouri-state-capitol-state-historic-site'),
                            ('Missouri State Parks: Katy Trail State Park', 'https://mostateparks.com/park/katy-trail-state-park'),
                            ('National Park Service: St. Charles Historic District', 'https://www.nps.gov/places/st-charles-historic-district.htm'),
                            ('MoDOT: Route 370 Discovery Bridges',
                             'https://www.modot.org/projects/missouri-route-370-bridge-rehabilitation-st-charles-and-st-louis-counties'),
                            ('Lindenwood University', 'https://www.lindenwood.edu/')]},
 'ofallon': {'intro': 'O&rsquo;Fallon is a fast-growing city in St. Charles County, west of St. Louis, that started as a railroad stop in the 1850s '
                      'and incorporated in 1912. Growth took off after infrastructure upgrades in the mid-1990s, and Money magazine first named it '
                      'one of America&rsquo;s best places to live in 2006. People are drawn to its park system, recreation centers and access to '
                      'I-70 and I-64.',
             'areas': [('Historic downtown',
                        'The original town along the railroad, where Nicholas Krekel became the first resident and storekeeper in 1856. City offices '
                        'are on North Main Street.'),
                       ('WingHaven',
                        'A large master-planned community begun in 1999 with homes, shops, offices and a small market area. Mastercard&rsquo;s tech '
                        'campus sits along its southern edge.'),
                       ('Fort Zumwalt Park area',
                        'The area around a shady 48-acre park with Lake Whetsel, a rebuilt War of 1812 fort and the restored Heald Home.'),
                       ('Civic Park area',
                        'The neighborhood around Civic Park, the Krekel Civic Center and Alligator&rsquo;s Creek Aquatic Center, a hub for summer '
                        'swimming and free concerts.'),
                       ('T.R. Hughes Boulevard sports area',
                        'Home to the Ozzie Smith Sports Complex and CarShield Field, busy with youth baseball and summer ball games.'),
                       ('I-64 corridor', 'The part of town along I-64, which the city calls its high tech corridor.')],
             'sections': [('Getting around',
                           ['I-70 runs through O&rsquo;Fallon, linking it to St. Charles and St. Louis to the east and Wentzville to the west.',
                            'I-64 also serves the city. To reach St. Louis County, drivers cross the Missouri River on the I-70 Blanchette Bridge, '
                            'the Route 370 Discovery Bridges, Route 364 or the I-64 Boone Bridge.',
                            'St. Louis Lambert International Airport, in St. Louis County, handles the region&rsquo;s major airline service.',
                            'Amtrak&rsquo;s Missouri River Runner does not stop in O&rsquo;Fallon. Stations in the area include Washington, Kirkwood '
                            'and St. Louis.']),
                          ('Where people work',
                           ['Mastercard&rsquo;s St. Louis Tech Hub is on MasterCard Boulevard in O&rsquo;Fallon and is built around the '
                            'company&rsquo;s largest data center.',
                            'Citi runs an O&rsquo;Fallon campus with operations and customer service jobs.',
                            'BJC&rsquo;s Progress West Hospital is on Progress Point Parkway in O&rsquo;Fallon.']),
                          ('Parks and the outdoors',
                           ['The city has more than 450 acres of parks, including Civic, Dames, Fort Zumwalt, Knaust, Sports Park, O&rsquo;Day, '
                            'Ozzie Smith Sports Complex and Westhoff.',
                            'Fort Zumwalt Park has catch-and-release fishing on Lake Whetsel, an 18-hole disc golf course and tours of '
                            'Zumwalt&rsquo;s Fort, which was reconstructed and opened in 2015.',
                            'Alligator&rsquo;s Creek Aquatic Center in Civic Park has what the city calls the longest lazy river in St. Charles '
                            'County.']),
                          ('Schools, colleges and hospitals',
                           ['Three public school districts serve parts of O&rsquo;Fallon: Fort Zumwalt, Francis Howell and Wentzville.',
                            'St. Charles Community College&rsquo;s main campus is in neighboring Cottleville, and its Dardenne Creek Campus is in '
                            'Dardenne Prairie.',
                            'Progress West Hospital offers a 24-hour emergency department, a childbirth center with a Level II NICU and a certified '
                            'stroke center.']),
                          ('Events and local life',
                           ['Heritage &amp; Freedom Fest draws big crowds to the Ozzie Smith Sports Complex each July 2&ndash;4.',
                            'Celebration of Lights has turned Fort Zumwalt Park into a drive-through holiday light show since 1991.',
                            'The O&rsquo;Fallon Hoots of the Prospect League play summer baseball at CarShield Field.',
                            'The O&rsquo;Fallon Jammin&rsquo; series brings free concerts to the Civic Park bandstand.']),
                          ('Good to know before you move',
                           ['Your school district depends on your address, since the city map shows three districts inside O&rsquo;Fallon.',
                            'Water may come from the city, Missouri American Water or Public Water Supply District No. 2, and sewer from the city or '
                            'the Duckett Creek Sanitary District. The city&rsquo;s address lookup shows which serves a property.',
                            'The city collects trash and recycling, and Spire supplies natural gas.'])],
             'faq': [('What school district is O&rsquo;Fallon, MO in?',
                      'Parts of the city are in the Fort Zumwalt, Francis Howell and Wentzville school districts, so check the specific address.'),
                     ('When is the O&rsquo;Fallon Celebration of Lights?',
                      'It runs nightly through the holiday season at Fort Zumwalt Park, and tickets are bought in advance for the drive-through '
                      'display.')],
             'sources': [('City of O&rsquo;Fallon', 'https://ofallon.mo.us/'),
                         ('City of O&rsquo;Fallon: History', 'https://ofallon.mo.us/history-of-ofallon'),
                         ('Federal Reserve Bank of St. Louis: O&rsquo;Fallon growth',
                          'https://www.stlouisfed.org/publications/regional-economist/april-2005/charging-onwardmastercard-winghaven-fuel-growth-spurt-for-ofallon-mo'),
                         ('BJC: Progress West Hospital', 'https://www.bjc.org/'),
                         ('MoDOT', 'https://www.modot.org/')]},
 'cape-girardeau': {'intro': 'Cape Girardeau is a Mississippi River city in Southeast Missouri, about halfway between St. Louis and Memphis. It grew '
                             'from Louis Lorimier&rsquo;s trading post, which the city dates to 1793, and today it is home to Southeast Missouri '
                             'State University and two regional hospitals. The city offers a historic riverfront downtown and a busy college-town '
                             'calendar.',
                    'areas': [('Old Town Cape (downtown)',
                               'The historic riverfront downtown, with more than 300 local businesses, a seasonal riverfront market and the '
                               'Mississippi River Tales Mural on the floodwall. Its Main Street program won a Great American Main Street Award in '
                               '2015.'),
                              ('Broadway corridor',
                               'An eight-block stretch from Pacific Street to the river, named a Great Street in Missouri in 2021, linking the '
                               'university side of town with downtown.'),
                              ('Marquette Tech District',
                               'The area around Broadway and North Fountain Street, with newer office, commercial and hotel investment.'),
                              ('Fountain Street and the River Campus',
                               'South Fountain Street near the Bill Emerson Memorial Bridge, where SEMO&rsquo;s arts campus fills the former St. '
                               'Vincent&rsquo;s College and Seminary.'),
                              ('Cape Rock',
                               'The northeast side of town around Cape Rock Park, a river overlook on the site of Girardot&rsquo;s early trading '
                               'post.')],
                    'sections': [('Getting around',
                                  ['The cable-stayed Bill Emerson Memorial Bridge, opened in December 2003, crosses the Mississippi to East Cape '
                                   'Girardeau, Illinois.',
                                   'Cape Girardeau Regional Airport has scheduled passenger flights through the federal Essential Air Service '
                                   'program.',
                                   'The Cape Girardeau County Transit Authority runs local buses, including routes for SEMO students.']),
                                 ('Where people work',
                                  ['Saint Francis Medical Center, a 306-bed Catholic hospital founded in 1875, serves 29 counties.',
                                   'Mercy Hospital Southeast on Lacey Street, formerly SoutheastHEALTH, joined Mercy in 2024.',
                                   'Procter &amp; Gamble&rsquo;s Cape Girardeau plant, open since 1969, makes Pampers, Luvs, Bounty and Charmin.']),
                                 ('Parks and the outdoors',
                                  ['The Cape LaCroix Recreation Trail runs about 6 miles from Shawnee Park to Osage Park.',
                                   'Capaha Park, the oldest park in town, has a lagoon, playgrounds, disc golf and a certified rose test garden.',
                                   'Cape Rock Park is a mostly natural 21-acre park with a sweeping view of the Mississippi.',
                                   'Trail of Tears State Park, near Jackson, marks where nine of the 13 Cherokee detachments crossed the Mississippi '
                                   'in the winter of 1838&ndash;1839, and it offers camping and hiking and horse trails.']),
                                 ('Schools, colleges and hospitals',
                                  ['Cape Girardeau Public Schools, the Tigers, runs the city district, including Central High School on South Silver '
                                   'Springs Road.',
                                   'Southeast Missouri State University was founded in 1873 as the Third District Normal School, and its '
                                   'copper-domed Academic Hall is a local landmark.',
                                   'SEMO&rsquo;s River Campus houses the Holland College of Arts and Media and the 950-seat Bedell Performance Hall.',
                                   'Saint Francis Medical Center has the region&rsquo;s Level III emergency and trauma center, and Mercy Hospital '
                                   'Southeast offers emergency care, a birthplace and a cancer center.']),
                                 ('Events and local life',
                                  ['The SEMO District Fair returns to Arena Park at the end of each summer, and it traces its roots to 1855.',
                                   'Southeast Missouri State Redhawks basketball teams play at the Show Me Center, which opened in 1987.',
                                   'The Mississippi River Tales Mural stretches 1,100 feet along the downtown floodwall with 24 panels on local '
                                   'history.',
                                   'The Red House Interpretive Center, a 2003 rebuild of Lorimier&rsquo;s home and trading post, is open May through '
                                   'October. Meriwether Lewis met Lorimier at the original house in 1803.']),
                                 ('Good to know before you move',
                                  ['The City of Cape Girardeau provides water, sewer and residential trash and recycling, and Ameren Missouri '
                                   'supplies electricity and natural gas.',
                                   'Jackson, not Cape Girardeau, is the county seat, so county government is based there.',
                                   'Downtown&rsquo;s riverfront is lined by the floodwall that carries the murals, with Riverfront Park and its '
                                   'walkway alongside.'])],
                    'faq': [('Is Cape Girardeau the county seat?', 'No. Jackson is the county seat of Cape Girardeau County.'),
                            ('Does Cape Girardeau have an airport with passenger flights?',
                             'Yes. Cape Girardeau Regional Airport has scheduled flights through the Essential Air Service program, so check current '
                             'routes before you book.')],
                    'sources': [('City of Cape Girardeau', 'https://www.cityofcapegirardeau.org/'),
                                ('Visit Cape', 'https://www.visitcape.com/'),
                                ('Southeast Missouri State University', 'https://semo.edu/'),
                                ('Saint Francis Medical Center', 'https://www.sfmc.net/'),
                                ('MoDOT: Bill Emerson Memorial Bridge', 'https://www.modot.org/se-bill-emerson-bridge-about'),
                                ('Missouri State Parks: Trail of Tears', 'https://mostateparks.com/park/trail-tears-state-park')]},
 'springfield': {'intro': 'Springfield, the county seat of Greene County and the third most populous city in Missouri, is long known as the Queen '
                          'City of the Ozarks. People settle here for its universities, hospitals and jobs, quick access to Ozarks trails and caves, '
                          'and its claim as the birthplace of Route 66.',
                 'areas': [('Downtown and Park Central Square',
                            'The historic square anchors downtown, and a placard on its east side marks Springfield&rsquo;s place in Route 66 '
                            'history. Missouri State University&rsquo;s campus sits right next to downtown, which keeps the area lively.'),
                           ('Commercial Street (C-Street)',
                            'This north side street grew up beside the railroad in what was once the separate town of North Springfield. It became '
                            'the city&rsquo;s first National Register historic district and is now known for local shops, restaurants and older '
                            'brick buildings.'),
                           ('Midtown', 'Midtown is known for its Victorian architecture and a classic, traditional neighborhood feel.'),
                           ('Rountree',
                            'Rountree sits just east of Missouri State University, with many homes built in the 1910s and 1920s in Craftsman and '
                            'Foursquare styles. Small shops and neighborhood events give it a close-knit, walkable feel.'),
                           ('Phelps Grove',
                            'This neighborhood surrounds Phelps Grove Park, just south of the Missouri State campus, where a WPA-built amphitheater '
                            'and a well-known pavilion still stand.'),
                           ('Galloway',
                            'Galloway, in the southeast part of the city along South Lone Pine Avenue, mixes local shops with green space. Sequiota '
                            'Park and the Galloway Creek Greenway are part of daily life here.')],
                 'sections': [('Getting around',
                               ['City Utilities runs the public bus system, known as The Bus, and has operated Springfield&rsquo;s transit since '
                                '1945. Routes meet at the transit center at 211 N. Main Avenue, and Access Express offers paratransit for riders who '
                                'cannot use fixed routes.',
                                'Interstate 44, U.S. 65, U.S. 60, U.S. 160 and Missouri 13 all lead into the city.',
                                'Springfield-Branson National Airport (SGF) is owned by the City of Springfield and overseen by its own board.',
                                'Passenger trains have not served Springfield since 1967; Greyhound and Jefferson Lines provide intercity bus '
                                'service.']),
                              ('Where people work',
                               ['The regional economic partnership lists health systems CoxHealth and Mercy among the area&rsquo;s major employers, '
                                'along with Missouri State University and Springfield Public Schools.',
                                'O&rsquo;Reilly Auto Parts, founded in 1957, keeps its corporate office in Springfield.',
                                'Bass Pro Shops, Jack Henry &amp; Associates, Prime Inc., Paul Mueller Company, Expedia Group and Great Southern '
                                'Bank also appear on the region&rsquo;s major employer list.']),
                              ('Parks and the outdoors',
                               ['The Springfield Botanical Gardens at Nathanael Greene/Close Memorial Park include the Mizumoto Japanese Stroll '
                                'Garden, a nationally recognized hosta garden and a native butterfly house.',
                                'The Springfield Conservation Nature Center, run by the Missouri Department of Conservation, offers about three '
                                'miles of hiking trails inside the city limits on the southeast side.',
                                'Wilson&rsquo;s Creek National Battlefield, site of an 1861 Civil War battle, is a short drive away near Republic. '
                                'For underground adventures nearby, see our guide to <a href="/blog/caves-in-missouri/">caves in Missouri</a>.']),
                              ('Schools, colleges and hospitals',
                               ['Springfield Public Schools describes itself as Missouri&rsquo;s largest school district.',
                                'Missouri State University is the largest four-year university in the region, and Drury University, Evangel '
                                'University and Ozarks Tech (Ozarks Technical Community College) are also based in the city.',
                                'Cox Medical Center South holds Level I trauma center status, and Mercy Hospital Springfield also operates a Level I '
                                'trauma center.']),
                              ('Events and local life',
                               ['The Springfield Cardinals, the Double-A affiliate of the St. Louis Cardinals, play at the ballpark now called Route '
                                '66 Stadium, formerly Hammons Field.',
                                'The Ozark Empire Fair has been a summer tradition since its first run in 1937.',
                                'The city has held a Birthplace of Route 66 Festival, and the Botanical Center hosts a holiday train display each '
                                'December. For more ideas, see <a href="/blog/things-to-do-in-springfield-mo/">things to do in Springfield</a>.']),
                              ('Good to know before you move',
                               ['City Utilities, a community-owned utility, provides power, natural gas, water, internet and transit in its service '
                                'area.',
                                'Before you buy or rent, confirm the school district for the specific address.',
                                'Winters bring occasional snow and ice; see <a href="/blog/does-it-snow-in-missouri/">does it snow in Missouri</a> '
                                'for what to expect.'])],
                 'faq': [('Why is Springfield called the birthplace of Route 66?',
                          'Springfield&rsquo;s John T. Woodruff and Tulsa&rsquo;s Cyrus Avery proposed the Chicago-to-Los Angeles highway and the '
                          'name U.S. 66, and the city was later officially recognized as its birthplace.'),
                         ('What county is Springfield, Missouri in?', 'Springfield is in Greene County and serves as its county seat.')],
                 'sources': [('City Utilities of Springfield', 'https://www.cityutilities.net/'),
                             ('Springfield Convention &amp; Visitors Bureau', 'https://www.springfieldmo.org/'),
                             ('Ozarks Regional Economic Partnership', 'https://www.ozarkspartnership.org/major-employers/'),
                             ('Springfield-Branson National Airport', 'https://flysgf.com/about-sgf'),
                             ('Springfield Public Schools', 'https://www.sps.org/about/our-district'),
                             ('Missouri Department of Conservation',
                              'https://mdc.mo.gov/discover-nature/places/springfield-conservation-nature-center')]},
 'columbia': {'intro': 'Columbia, the county seat of Boone County and widely called CoMo, sits along Interstate 70 between Kansas City and St. '
                       'Louis. It is home to the University of Missouri and two other colleges, and people move here for its college-town energy, '
                       'strong health care sector and easy access to trails and state parks.',
              'areas': [('Downtown (The District)',
                         'The District is a compact, mixed-use downtown of roughly 50 blocks. Broadway and Ninth Street form its traditional heart, '
                         'lined with shops, restaurants and coffee houses inside a National Historic District.'),
                        ('Flat Branch',
                         'Once a warehouse area with an abandoned rail line, Flat Branch is now a growing spot for dining, recreation and housing, '
                         'and it is where the MKT Trail begins.'),
                        ('North Village Arts District',
                         'This arts district grew up naturally north of the core, with the conversion of Orr Street Studios helping spark its '
                         'growth.'),
                        ('East Campus',
                         'East Campus sits directly east of the University of Missouri and downtown. Much of it is a historic district of early 20th '
                         'century homes mixed with student organization houses, and it includes parts of Stephens College and the Boone Hospital '
                         'campus.'),
                        ('West Broadway',
                         'West of downtown, the West Broadway Historic District holds some of Columbia&rsquo;s largest and best-preserved historic '
                         'homes along Broadway.')],
              'sections': [('Getting around',
                            ['Go COMO, run by the City of Columbia, operates fixed bus routes and lift-equipped paratransit buses for qualified '
                             'riders, plus Mizzou Tiger Line service.',
                             'Interstate 70 runs east and west through the area and U.S. 63 runs north and south.',
                             'Columbia Regional Airport (COU) is owned and operated by the City of Columbia and sits about 10 minutes south of the '
                             'city off U.S. 63.',
                             'The closest Amtrak station is in Jefferson City, served by the Missouri River Runner between St. Louis and Kansas '
                             'City.']),
                           ('Where people work',
                            ['The University of Missouri is the area&rsquo;s largest employer, followed by University Hospital and Clinics (MU '
                             'Health Care) and Veterans United Home Loans.',
                             'Columbia Public Schools, Harry S. Truman Memorial Veterans&rsquo; Hospital, Boone Hospital Center and the City of '
                             'Columbia are also major employers.']),
                           ('Parks and the outdoors',
                            ['The MKT Nature and Fitness Trail starts in Flat Branch Park downtown and runs 8.9 miles on a crushed limestone surface '
                             'to the Katy Trail, following an old MKT railroad bed.',
                             'Rock Bridge Memorial State Park, just minutes from town, features a natural rock bridge, the Devil&rsquo;s Icebox cave '
                             'system and quiet hiking in the Gans Creek Wild Area.',
                             'Stephens Lake Park has an 11-acre lake with a swimming beach, a boardwalk and paved trails around the lake and park.']),
                           ('Schools, colleges and hospitals',
                            ['Columbia Public Schools serves the city, and its website offers a school locator and attendance area maps for checking '
                             'any address.',
                             'The University of Missouri, founded in 1839, was the first public university west of the Mississippi River and is home '
                             'to the world&rsquo;s first journalism school.',
                             'Stephens College, founded in 1833 as Columbia Female Academy, calls itself the second women&rsquo;s college in the '
                             'U.S. Columbia College traces its roots to Christian Female College, chartered in 1851.',
                             'University Hospital&rsquo;s trauma center is the only Level I trauma center in central Missouri. Boone Hospital Center '
                             'and Harry S. Truman Memorial Veterans&rsquo; Hospital also serve the area.']),
                           ('Events and local life',
                            ['The True/False Film Fest fills downtown theaters each March with nonfiction films and has deep roots in the '
                             'town&rsquo;s journalism heritage.',
                             'Mizzou Tigers football plays at Memorial Stadium/Faurot Field as a member of the Southeastern Conference, and game '
                             'days shape fall weekends around town.',
                             'Downtown&rsquo;s Broadway and Ninth Street area is the hub for dining, shopping and nightlife.']),
                           ('Good to know before you move',
                            ['Electricity can come from Columbia Water &amp; Light, Boone Electric Cooperative or Ameren depending on the address, '
                             'and Ameren Missouri provides natural gas, so confirm providers for any home you are considering.',
                             'Columbia is the county seat of Boone County.',
                             'Winters bring some snow and ice; see <a href="/blog/does-it-snow-in-missouri/">does it snow in Missouri</a> for a '
                             'closer look.'])],
              'faq': [('Is Columbia the capital of Missouri?',
                       'No. Jefferson City is the state capital, a short drive south on U.S. 63. Columbia is the county seat of Boone County.'),
                      ('What is Columbia, Missouri known for?',
                       'It is best known as home to the University of Missouri, founded in 1839, along with the True/False Film Fest and easy access '
                       'to the Katy Trail.')],
              'sources': [('City of Columbia', 'https://www.como.gov/'),
                          ('Go COMO Transit', 'https://www.gocomotransit.com/about-us/'),
                          ('Columbia Regional Airport', 'https://www.flycou.com/about-cou/'),
                          ('Regional Economic Development Inc. (REDI)', 'https://columbiaredi.com/'),
                          ('University of Missouri', 'https://missouri.edu/about/history'),
                          ('Missouri State Parks', 'https://mostateparks.com/park/rock-bridge-memorial-state-park')]},
 'jefferson-city': {'intro': 'Jefferson City is Missouri&rsquo;s state capital and the county seat of Cole County, named for Thomas Jefferson and '
                             'set on the south bank of the Missouri River. Residents enjoy a small-city pace with steady government and health care '
                             'jobs, historic neighborhoods and a direct link to the Katy Trail.',
                    'areas': [('Downtown and the Capitol',
                               'Downtown wraps around the Missouri State Capitol, built from 1913 to 1917 on a bluff above the Missouri River. '
                               'Government offices, restaurants and the High Street area make it the city&rsquo;s civic center.'),
                              ('Capitol Avenue Historic District',
                               'This mostly residential stretch of Capitol Avenue has more than a hundred historic buildings from roughly 1870 to '
                               '1947, in styles from Late Victorian to Craftsman.'),
                              ('Old Munichburg',
                               'Founded by German immigrants in the 1800s on the city&rsquo;s south side, Old Munichburg is known for red brick '
                               'homes, longtime local businesses such as Central Dairy, and its own Oktoberfest.'),
                              ('Missouri State Penitentiary area',
                               'On the Missouri River, the historic Missouri State Penitentiary opened in 1836 and was decommissioned in 2004. The '
                               'site now draws visitors for tours led by the Jefferson City Convention &amp; Visitors Bureau.'),
                              ('Across the river',
                               'The Missouri River Pedestrian/Bike Bridge links downtown to Noren River Access and the Katy Trail on the north bank, '
                               'a favorite route for walkers and cyclists.')],
                    'sections': [('Getting around',
                                  ['JEFFTRAN, run by the City of Jefferson&rsquo;s Transit Division, operates fixed bus routes with real-time '
                                   'tracking, and Handi-Wheels offers origin-to-destination service for riders with special needs.',
                                   'U.S. 50, U.S. 54 and U.S. 63 serve the city, along with Missouri Routes 179 and 94.',
                                   'Amtrak&rsquo;s Missouri River Runner stops at Jefferson City on its daily runs between St. Louis and Kansas '
                                   'City.',
                                   'For flights, the visitors bureau points travelers to the regional airport in Columbia and the larger airports in '
                                   'Kansas City and St. Louis.']),
                                 ('Where people work',
                                  ['State government is the defining employer in the capital city, with thousands of state workers based here.',
                                   'Unilever, Hitachi Energy and Delong&rsquo;s Inc. are among the companies with operations in Jefferson City.',
                                   'Health care is a major field, led by Capital Region Medical Center (part of MU Health Care) and SSM Health St. '
                                   'Mary&rsquo;s Hospital.']),
                                 ('Parks and the outdoors',
                                  ['The Katy Trail is reachable from downtown by the Missouri River Pedestrian/Bike Bridge, which has overlooks with '
                                   'views of the Capitol.',
                                   'The city&rsquo;s greenway trail system, roughly 15 miles and growing, gives walkers and cyclists a way to get '
                                   'around without busy streets.',
                                   'Runge Conservation Nature Center, run by the Missouri Department of Conservation, has five hiking trails '
                                   'totaling 2.4 miles through woodland, prairie and glade habitats, plus live animal exhibits.']),
                                 ('Schools, colleges and hospitals',
                                  ['Jefferson City Public Schools operates Jefferson City High School, Capital City High School and Nichols Career '
                                   'Center.',
                                   'Lincoln University was founded in 1866 by Black soldiers of the 62nd and 65th United States Colored Infantry and '
                                   'became a land-grant institution in 1890.',
                                   'Capital Region Medical Center is MU Health Care&rsquo;s Jefferson City hospital, and SSM Health St. Mary&rsquo;s '
                                   'Hospital also serves the capital.']),
                                 ('Events and local life',
                                  ['Salute to America is the city&rsquo;s multi-day Independence Day celebration each year, with live music, family '
                                   'events and fireworks around the Capitol and downtown.',
                                   'The Missouri State Museum offers guided tours of the State Capitol year-round, except on a few major holidays.',
                                   'Missouri State Penitentiary tours run seasonally, roughly March through November.']),
                                 ('Good to know before you move',
                                  ['Most of the city lies in Cole County, but a small northern section extends into Callaway County, so check which '
                                   'county an address is in.',
                                   'An EF3 tornado struck Jefferson City on May 22, 2019, so it is worth knowing your nearest shelter and signing up '
                                   'for local weather alerts.',
                                   'For a broader look at living costs, see <a href="/blog/cost-of-living-in-missouri/">cost of living in '
                                   'Missouri</a>.'])],
                    'faq': [('Can you tour the Missouri State Capitol?',
                             'Yes. The Missouri State Museum offers guided tours of the Capitol year-round, except on New Year&rsquo;s Day, Easter, '
                             'Thanksgiving and Christmas.'),
                            ('Does Amtrak stop in Jefferson City?',
                             'Yes. The Missouri River Runner stops at Jefferson City on its daily route between St. Louis and Kansas City.')],
                    'sources': [('City of Jefferson', 'https://jeffersoncitymo.gov/'),
                                ('Jefferson City Convention &amp; Visitors Bureau', 'https://www.visitjeffersoncity.com/'),
                                ('Missouri Secretary of State: Capitol history', 'https://www.sos.mo.gov/archives/history/capitol'),
                                ('Lincoln University', 'https://www.lincolnu.edu/web/about-lincoln/our-history'),
                                ('Missouri State Parks: Capitol Tours', 'https://mostateparks.com/basic-page/capitol-tours'),
                                ('Missouri Department of Conservation',
                                 'https://mdc.mo.gov/discover-nature/places/runge-conservation-nature-center')]},
 'joplin': {'intro': 'Joplin is southwest Missouri&rsquo;s regional hub, sitting at the crossroads of Interstate 44 and Interstate 49 near the '
                     'Kansas line. Built on a lead and zinc mining boom and crossed by historic Route 66, it draws residents with regional health '
                     'care and manufacturing jobs, a university and easy outdoor escapes along Shoal Creek.',
            'areas': [('Downtown and Main Street',
                       'Route 66 runs right through downtown on Main Street, which fills with people during the monthly Third Thursday street '
                       'festival from spring through fall.'),
                      ('Murphysburg',
                       'Just west of downtown, this historic district is lined with Queen Anne, Craftsman and Foursquare homes built by '
                       'Joplin&rsquo;s early leaders. It joined the National Register of Historic Places in 2015, and markers in front of many homes '
                       'make it easy to explore on foot.'),
                      ('Range Line Road',
                       'Range Line Road is Joplin&rsquo;s primary north-south commercial district, the go-to strip for everyday shopping and '
                       'errands.'),
                      ('Shoal Creek and south Joplin',
                       'The southern edge of town follows Shoal Creek, home to Grand Falls, Wildcat Park and the Shoal Creek Conservation Education '
                       'Center. Part of this side of the city extends into Newton County.'),
                      ('Cunningham Park area',
                       'Cunningham Park, Joplin&rsquo;s first city park, was struck by the 2011 tornado and is now home to a memorial honoring the '
                       'people lost and the volunteers who helped the city recover.')],
            'sections': [('Getting around',
                          ['The City of Joplin runs public transit, including fixed bus routes and curb-to-curb MAPS service for pre-approved riders '
                           'in Joplin and several nearby towns.',
                           'Joplin sits where Interstate 44 and Interstate 49 meet, and historic Route 66 follows Main Street downtown before '
                           'heading west on 7th Street toward Kansas.',
                           'Joplin Regional Airport (JLN), owned and operated by the City of Joplin, has its commercial terminal off North Highway '
                           '43 and offers scheduled airline service.',
                           'Passenger trains have not served Joplin since the 1960s, so there is no Amtrak stop.']),
                         ('Where people work',
                          ['Health care is a cornerstone, led by Joplin-based Freeman Health System and Mercy Hospital Joplin.',
                           'Manufacturers and other key employers in Joplin include EaglePicher Technologies, General Mills, TAMKO Building '
                           'Products, Owens Corning, Schaeffler Group USA and Jasper Products.',
                           'Liberty Utilities bases its Central Region headquarters in Joplin, and Missouri Southern State University and Joplin '
                           'Schools are major local employers as well.']),
                         ('Parks and the outdoors',
                          ['Grand Falls on Shoal Creek is the largest continuously flowing natural waterfall in Missouri, just downstream from '
                           'Wildcat Park.',
                           'The Missouri Department of Conservation&rsquo;s Shoal Creek Conservation Education Center covers about 58 acres with '
                           'glades, native plant gardens and trails that tie into the city&rsquo;s trail system.',
                           'Cunningham Park holds the city&rsquo;s tornado memorial, including a butterfly garden and overlook and a water wall '
                           'marking the minutes the storm was on the ground.']),
                         ('Schools, colleges and hospitals',
                          ['Joplin Schools serves most of the city, with Joplin High School as its high school.',
                           'Missouri Southern State University began in 1937 as Joplin Junior College and gained university status in 2003.',
                           'Kansas City University operates a College of Osteopathic Medicine campus in Joplin, and its College of Dental Medicine '
                           'opened there in 2023.',
                           'Freeman Health System, which runs Freeman Hospital West and Freeman Hospital East, holds Level II trauma center '
                           'designation, and Mercy Hospital Joplin opened in 2015 to replace the hospital damaged in the 2011 tornado.']),
                         ('Events and local life',
                          ['Third Thursday closes Main Street to traffic for a monthly evening street festival from March through October, with '
                           'spring editions themed around Route 66.',
                           'The Joplin History &amp; Mineral Museum complex covers the lead and zinc mining era, local history and even jewelry tied '
                           'to Bonnie and Clyde&rsquo;s 1933 Joplin hideout.',
                           'The Shoal Creek Conservation Education Center hosts naturalist-led programs and hikes through the year.']),
                         ('Good to know before you move',
                          ['Most of Joplin is in Jasper County, but the southern part of the city extends into Newton County.',
                           'Liberty Utilities, formerly Empire District Electric, provides electric service in Joplin.',
                           'An EF5 tornado struck Joplin on May 22, 2011, and claimed 161 lives. Much of the city has rebuilt, and having a severe '
                           'weather plan is part of life here.'])],
            'faq': [('Is Joplin on Route 66?',
                     'Yes. Route 66 runs through downtown Joplin on Main Street and then follows 7th Street west toward the Kansas line.'),
                    ('What happened in Joplin in 2011?',
                     'An EF5 tornado struck Joplin on May 22, 2011, claiming 161 lives and badly damaging the hospital now replaced by Mercy '
                     'Hospital Joplin. Cunningham Park now holds a memorial to the storm and the volunteers who helped rebuild.')],
            'sources': [('City of Joplin', 'https://www.joplinmo.org/365/Public-Transportation'),
                        ('Visit Joplin', 'https://www.visitjoplinmo.com/'),
                        ('Joplin Regional Airport', 'https://flyjoplin.com/about'),
                        ('Missouri Partnership: The Joplin Region',
                         'https://www.missouripartnership.com/missouri-regions-sites/regions/the-joplin-region/'),
                        ('Missouri Southern State University', 'https://www.mssu.edu/about/history.php'),
                        ('Missouri StormAware: Joplin Tornado', 'https://stormaware.mo.gov/joplin-tornado/')]}}

for _k, _v in CITIES.items():
    _v['updated'] = UPDATED
json.dump(CITIES, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'city_local.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'Wrote {len(CITIES)} local guides.')

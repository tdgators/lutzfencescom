# -*- coding: utf-8 -*-
"""Articles from PAGE_BACKLOG.md. Unlike the pages in new_pages.py, each article lives on
one or two sites only, and every site gets its own full text, so ARTICLES is keyed
slug -> shared fields, then content module name -> that site's copy.

Facts checked Nov 2026: horse heights from UGA Extension B1192, sheep and goat height from
UC ANR, private lines from Sunshine 811, 811 notice, ticket life, tolerance zone and
the 10-inch homeowner exemption from Fla. Stat. ch. 556 (2026), concrete strength gain from the Portland Cement Association, Tampa cart sizes from the city's cart cleaning
program. Never add code numbers or permit rules here without a source.
"""

UGA_HORSE = "https://fieldreport.caes.uga.edu/publications/B1192/"
UC_GOATS = "https://ccfruitandnuts.ucanr.edu/sites/default/files/2020-08/332289.pdf"
SUNSHINE_811 = "https://sunshine811.com/news-blog/april-is-safe-digging-month-know-the-ground-rules-florida"
FL_556 = "https://www.flsenate.gov/Laws/Statutes/2026/Chapter556/All"
SUNSHINE_HOME = "https://www.sunshine811.com/"
SUNSHINE_PRIVATE = "https://www.sunshine811.com/private-facilities"
PCA_CURING = "https://www.cement.org/learn/concrete-technology/concrete-construction/curing-in-construction"
POOL_LAW = "https://www.flsenate.gov/Laws/Statutes/2025/515.29"
TAMPA_CARTS = "https://www.fox13news.com/news/tampa-solid-waste-department-starts-trash-recycling-bin-cleaning-service"
TT_TREES = "https://www.templeterrace.gov/300/Arborist-Tree-Programs"
OSU_ROOTS = "https://extension.oregonstate.edu/catalog/em-8994-protecting-trees-construction-development-sites"
NRCS_HBRACE = "https://efotg.sc.egov.usda.gov/references/Public/ME/how_to_build_an_H_brace.pdf"
FL_723_002 = "https://www.flsenate.gov/Laws/Statutes/2026/723.002"
FL_723_035 = "https://www.flsenate.gov/Laws/Statutes/2026/723.035"
FHWA_NOISE = "https://www.fhwa.dot.gov/environment/noise/noise_barriers/design_construction/keepdown.cfm"
FL_588_12 = "https://www.flsenate.gov/Laws/Statutes/2026/588.12"
FL_588_24 = "https://www.flsenate.gov/Laws/Statutes/2026/588.24"
NHC_SEASON = "https://www.nhc.noaa.gov/climo/"
FWC_TORTOISE = "https://myfwc.com/wildlifehabitats/wildlife/gopher-tortoise/"
FWC_TORTOISE_PERMITS = "https://myfwc.com/license/wildlife/gopher-tortoise-permits/"
FWC_GATOR = "https://myfwc.com/wildlifehabitats/wildlife/alligator/"
FWC_GATOR_PDF = "https://myfwc.com/media/1660/livingwithalligators.pdf"
FC_CRZ = "https://www.fcgov.com/forestry/files/critical-root-zone-diagrams.pdf"


def _link(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


# Related cards: (title, href, blurb)
R_COMMERCIAL = ("Commercial Fencing", "commercial-fencing.html", "Security, access control and gates for businesses.")
R_SECURITY = ("Security Fencing", "security-fencing.html", "Perimeter fencing for sites that need real protection.")
R_INDUSTRIAL = ("Industrial Fencing", "industrial-fencing.html", "Heavy-duty fencing for yards and warehouses.")
R_HOA = ("HOA &amp; Community Fencing", "hoa-fencing.html", "Fencing for shared amenities and entrances.")
R_DUMPSTER = ("Dumpster Enclosures", "dumpster-enclosures.html", "Screening for commercial trash areas.")
R_DOG = ("Dog &amp; Pet Fences", "dog-fence.html", "Fences built around how your dog behaves.")
R_REPAIR = ("Fence Repair", "fence-repair.html", "Leaning posts, broken boards and gates that won't latch.")
R_ALUMINUM = ("Aluminum Fence", "aluminum-fence.html", "Open views and no rust.")
R_PRIVACY = ("Privacy Fence", "privacy-fence.html", "Solid screening for your yard.")
R_VINYL = ("Vinyl Fence", "vinyl-fence.html", "Low upkeep in Florida weather.")
R_WOOD = ("Wood Fence", "wood-fence.html", "Classic look, easy to match.")
R_SPLIT = ("Split Rail Fence", "split-rail-fence.html", "Open, rustic rail fencing.")
R_GATES = ("Fence Gates", "fence-gates.html", "Walk, double drive and slide gates.")
R_DRIVEWAY = ("Driveway Gates", "driveway-gates.html", "Manual gates, with operators as an add-on.")
R_HOA_GUIDE = ("HOA Approval Guide", "hoa-fence-approval-guide.html", "What to send your HOA before you build.")
R_FINANCING = ("Financing", "financing.html", "Payment plans through Wisetack.")
R_REPLACE = ("Fence Replacement", "fence-replacement.html", "Removal, haul-away and a new fence.")
R_CARE = ("Fence Care &amp; Easy Fixes", "fence-care.html", "Keep your fence in shape, and fix the small things.")
R_HORSE = ("Horse &amp; Pasture Fences", "horse-pasture-fence.html", "Rail and mesh options for horses and livestock.")
R_PICKET = ("Picket Fence", "picket-fence.html", "The classic front-yard fence.")
R_SOLAR = ("Fencing Around Ground-Mounted Solar", "fence-guides/ground-mounted-solar-fence.html", "What to plan before fencing an array.")

R_POOL = ("Pool Fences", "pool-fence.html", "Barriers that keep the pool safe and the view open.")
R_CHAIN = ("Chain Link Fence", "chain-link-fence.html", "Sturdy, practical and easy to maintain.")
R_SEMI = ("Semi-Privacy Fence", "semi-privacy-fence.html", "Airflow and light with most of the privacy.")

ARTICLES = {
    "fence-guides/pool-patio-fence-layout": dict(
        kicker="Fence Guides", photo='pool-fence.webp',
        photo_alt='Black aluminum pool fence around a lit backyard pool at dusk',
        blurb='Laying out a pool fence so the patio still works for lounging, cooking and cleaning.',
        sites={
            "fishhawk": dict(
                name='Planning a Fence Around Your Pool and Patio',
                tagline='The fence has to do its job. It can also leave you a patio you enjoy using.',
                meta_title='Pool and Patio Fence Layout in FishHawk, FL | {brand}',
                meta='How FishHawk homeowners lay out a fence around a pool and patio: sight lines from the house, room for furniture, gate placement, pool equipment, privacy panels and planting.',
                intro=[
                    "Most pool fence advice stops at safety. That comes first, but you'll also be living with this fence every weekend: walking through its gate with a tray of burgers, looking past it at the water, trimming the plants beside it. A little layout work early makes the finished patio feel planned instead of penned in.",
                ],
                glance=[
                    'Start with how you use the patio',
                    'Watch the water from the house',
                    'Put gates on the natural path',
                    'Keep climbable things away',
                    'Leave access to the equipment',
                ],
                sections=[
                    ('Draw the patio before the fence', ['Sketch the pool, the deck, the grill, the dining table and the loungers. Then mark how people walk between them. A fence that hugs the coping can leave no room to pull out a chair. One that takes in the whole yard gives you more space but also puts the lawn inside the pool area, which may not be what you want with small children.']),
                    ('Keep an eye on the water', ['Stand at the kitchen sink and the family room door and check what you can see. Open aluminum between the house and the pool lets you watch swimmers from inside. If you want screening, use it on the sides that face the neighbors rather than between you and the water. A fence never replaces an adult watching.']),
                    ('Put the gate where people walk', ['People take the shortest route. If the gate is off to one side, somebody will be tempted to prop it open. Place it on the path between the house and the pool, with space to stand while it closes behind you. Pool gates need to close and latch by themselves, so keep mats, planters and door stops out of the way.']),
                    ("Think about what's next to the fence", ["A bench, a storage box or a big planter against the fence can become a step for a child. Keep those pieces well inside, and choose plants that won't grow into a ladder. Low shrubs and grasses soften the line without blocking the view."]),
                    ("Don't trap the equipment", ['The pump, filter and heater need regular service. Decide whether they sit inside the fence, outside it, or behind their own screen, and leave the pool company a clear way in. A small screened area can hide the equipment, but it needs airflow and enough space to work.']),
                    ('Rules for pools and rules for your street', ['Florida has a pool safety law, and local codes can add to it. Those change, so we check what currently applies to your address before we settle the layout. Your association will likely want to review the fence as well. If a permit is needed, you apply as the owner and we give you the fence diagram. Our <a href="pool-fence-inspection-florida.html">pool inspection guide</a> goes into the details.']),
                ],
                faqs=[
                    ('Should the fence go right around the pool or around the yard?', 'Either can work. A closer fence keeps the lawn separate from the water, and a wider one gives the patio more room. We look at how you use the yard and what the rules allow.'),
                    ('Can I have privacy and still see the pool?', "Yes. A common mix is solid panels along the neighbor's side and open aluminum where you want the view."),
                    ("When should I plan the fence if I'm building a pool?", "While the pool and deck are still on paper. It's easier to plan posts, gates and equipment access before the deck is poured."),
                ],
                related=[R_POOL, R_ALUMINUM, R_GATES],
            ),
        },
    ),
    "fence-guides/garden-orchard-fence": dict(
        kicker="Fence Guides", photo='chain-link',
        photo_alt='Black chain link fence around a planted yard',
        blurb='Keeping deer, rabbits and dogs out of the vegetables and fruit trees.',
        sites={
            "plantcity": dict(
                name='Fencing a Garden or Small Orchard',
                tagline="Figure out what's eating the crop first. Then build the fence that stops it.",
                meta_title='Garden and Orchard Fence Ideas in Plant City, FL | {brand}',
                meta='Fencing a vegetable garden or a few fruit trees around Plant City: rabbits, deer, dogs and digging animals, mesh and board options, gate width, sunlight and room to grow.',
                intro=[
                    "People around Plant City know how to grow things, and plenty of them do it at home: a few rows of vegetables, some citrus, a line of blueberries. Something always shows up to eat it. A garden fence works when it's built for the animal doing the damage, so start by finding out who that is.",
                ],
                glance=[
                    'Identify the animal first',
                    'Small mesh low for rabbits',
                    'Height matters for deer',
                    'Make the gate fit your wheelbarrow',
                    "Don't shade your own crop",
                ],
                sections=[
                    ("Know what you're up against", ['Tracks, droppings and bite marks tell you a lot. Rabbits work low and leave clean cuts. Deer browse higher up and tear leaves. Raccoons climb, and armadillos root around for insects and wreck the bed on the way. The family dog may be guilty too. Each one gets past a different kind of fence.']),
                    ('Rabbits and diggers', ["The bottom of the fence does the work here. You want openings too small to squeeze through and an edge that can't be pushed up. Running mesh down into the soil, or bending it outward along the ground, discourages digging. Check the bottom edge after heavy rain, because washed-out sand is an open door."]),
                    ('Deer', ["Deer jump well, so a low fence mostly slows them down. A taller fence helps, and so does keeping the enclosed area small, since deer tend to avoid jumping into tight spaces. No ordinary garden fence is a guarantee. If height is the plan, check what's allowed on your property before you order."]),
                    ('Picking the material', ["Chain link is sturdy, lets light and air through, and takes finer mesh along the bottom. Wood posts with welded wire suit a garden close to the house. If the garden is part of the view, a board or picket fence with mesh fixed behind it looks tidier. Skip solid panels on the sunny side, because they'll shade the rows."]),
                    ('Leave room to work', ["Set the fence back from the beds so you can walk around them, and leave fruit trees the space they'll need when they're grown. Make the gate wide enough for the wheelbarrow, or for the mower or tractor if you'll be bringing one in. Put it on the side where the water and tools are."]),
                    ('Before you dig', ['Irrigation lines are easy to forget and easy to hit, so mark them. Public utilities need a locate request, and we take care of that when we build. City and county rules differ around here and they get revised, so we check what applies to your address now, including whether an existing farm use makes any difference.']),
                ],
                faqs=[
                    ("What's the best fence to keep rabbits out?", "One with small openings near the ground and a bottom edge that's buried or bent outward so they can't get under."),
                    ('Will a regular backyard fence stop deer?', 'It may discourage them, but deer can clear many backyard fences. Height and a small enclosed area both help.'),
                    ('Can you fence just the garden and not the whole yard?', "Yes. A small enclosure can tie into an existing fence or stand on its own. We'll quote the part you need."),
                ],
                related=[R_CHAIN, R_SPLIT, R_GATES],
            ),
        },
    ),
    "fence-guides/corner-lot-fence": dict(
        kicker="Fence Guides", photo='fence-gates.webp',
        photo_alt='Dark metal fence and gate in front of a bungalow under oak trees',
        blurb='Two street sides, one yard: privacy, visibility and curb appeal on a corner.',
        sites={
            "templeterrace": dict(
                name='Fencing a Corner Lot',
                tagline='A corner house has two fronts. The fence has to look right from both.',
                meta_title='Corner Lot Fence Ideas in Temple Terrace, FL | {brand}',
                meta='Planning a fence for a corner lot in Temple Terrace: which side counts as the front, keeping sight lines clear for drivers, privacy on the side street, gates, sidewalks and old trees.',
                intro=[
                    "On a corner, the side yard isn't tucked between two houses. It's out on the street where everyone walks and drives by. That makes it the part of the property you'd most like to screen, and also the part where the fence is most visible and most likely to have extra rules. Here's how to think it through.",
                ],
                glance=[
                    'Ask how your side street is treated',
                    'Keep the corner clear for drivers',
                    'Mix open and private sections',
                    'Show the good side to the street',
                    'Find the real edge of your lot',
                ],
                sections=[
                    ('You may have two front yards', ["Cities often treat the street side of a corner lot differently from an ordinary side yard, and sometimes as a second front. That can affect how tall or solid the fence can be, and how far back it has to sit. How it's handled depends on the city or county and can change, so it's the first thing we check for a corner property."]),
                    ('Leave drivers a clear view', ["A tall solid fence right at the intersection can hide a child on a bike or a car pulling up to the stop sign. The same goes for the spot where your driveway, or your neighbor's, meets the sidewalk. Even apart from any rule, pulling the fence back or keeping it low and open there is the considerate choice."]),
                    ('Privacy where you live, openness where they look', ["You don't need one fence all the way around. A solid section can shelter the patio and back yard, then change to something open as it comes toward the street corner. The switch looks best at a natural break, such as the back corner of the house or a gate."]),
                    ("It's a public face, so finish it like one", ['Neighbors on two streets will see this fence every day. Put the finished side outward, keep the top line steady, and choose a color that belongs with the house. Setting the fence back enough for a strip of planting softens a long run and keeps sprinklers and string trimmers off it.']),
                    ("The sidewalk isn't always the property line", ["The grass beside the street often includes public right-of-way, even though you're the one who mows it. Your survey shows where your lot really ends. Look for utility boxes, water meters and street trees along that edge too. On these older blocks, large roots may decide where a post can go."]),
                    ('Use the second street', ["A corner lot has one real advantage: another way in. A side-street gate can make it easier to bring in a mower, a small trailer or trash carts. Ask about driveway and curb rules before planning regular vehicle access, because a gate alone doesn't give you a driveway."]),
                ],
                faqs=[
                    ('Can I put a privacy fence on the street side of my corner lot?', 'Often some version of it, but height and placement may be limited there. We check the current rules for your address before you choose a design.'),
                    ('Do I need approval?', 'You may need a permit from whoever governs your address. You apply as the owner, and we supply the fence diagram.'),
                    ('What style suits a corner?', 'A mix usually works well: solid around the private yard, and picket or ornamental metal nearer the street.'),
                ],
                related=[R_PICKET, R_SEMI, R_PRIVACY],
            ),
        },
    ),
    "fence-guides/seasonal-home-fence-checklist": dict(
        kicker="Fence Guides", photo='vinyl',
        photo_alt='White vinyl fence around a green backyard',
        blurb='What to check on the fence before you leave your winter home for the summer.',
        sites={
            "zephyrhills": dict(
                name='Heading North? A Fence Checklist Before You Leave',
                tagline='Your fence will sit through the rainy season without you. Give it an hour before you go.',
                meta_title='Seasonal Home Fence Checklist in Zephyrhills, FL | {brand}',
                meta='A fence checklist for Zephyrhills winter residents: tighten gates, trim plants, move sprinklers, take photos and set up someone to look in, plus low-upkeep choices for a part-time home.',
                intro=[
                    "If you spend winters in Zephyrhills and summers somewhere cooler, your fence gets the hard half of the year on its own. Afternoon storms, fast-growing vines and daily sprinklers all go to work while you're away. An hour of attention before you lock up can save you from coming back to a gate lying in the grass.",
                ],
                glance=[
                    'Walk the whole line',
                    'Latch and secure every gate',
                    'Cut plants back hard',
                    'Aim sprinklers away',
                    'Leave a contact and photos',
                ],
                sections=[
                    ('Walk it and push on it', ['Go along both sides if you can. Give each post a push and look for loose rails, missing caps and boards that are coming away. A small wobble in April can be a down section by September. If something needs repair, book it before your last week in town, not on the way to the airport.']),
                    ('Settle the gates', ["Gates take the most abuse in the wind. Tighten the hinges, make sure the latch catches, and secure any gate that won't be used so it can't swing for months. If the lawn service needs to get in, tell them which gate to use and how it should be left."]),
                    ('Cut everything back', ['Plants that touch the fence now will be through it by fall. Trim shrubs well clear, pull vines off at the root, and rake leaves away from the bottom. Look up as well: a dead limb over the fence is worth dealing with before storm season.']),
                    ('Check the sprinklers', ["A head that hits the fence every morning leaves stains and keeps wood wet. Turn on each zone, watch where the water lands, and adjust anything that's off. If you're on well water, this matters even more, because the minerals can leave rusty marks."]),
                    ('Bring in what can fly', ["Take down hanging pots, flags, shade cloth and anything tied to the fence. Those things pull on it in the wind and can end up in a neighbor's yard. Don't lean furniture or a boat cover frame against the panels either."]),
                    ('Take pictures and leave a name', ["Walk the line once more with your phone and photograph every side. If there's storm damage, you'll have a record of how it looked before. Give a neighbor or property manager your number, and ask them to have a look after any big storm."]),
                    ("If you're due for a new one", ["A part-time home is a good case for vinyl or aluminum, which don't need staining. We can measure while you're here, and work out approvals and dates around your travel. Community rules and local ordinances change, sometimes over the summer, so we check the current ones before building rather than going by last year's."]),
                ],
                faqs=[
                    ("What fence needs the least care when I'm away?", "Vinyl and aluminum. Both still benefit from a rinse, trimmed plants and a gate check, but there's nothing to stain or seal."),
                    ("Can you install a fence while I'm up north?", "It can often be arranged once you've approved the layout and the approvals are in place. We'd need access and a good way to reach you."),
                    ("What should I do if a storm damages the fence while I'm gone?", 'Ask someone nearby to take photos and make sure nothing is a hazard, then call us. If you have insurance, contact your insurer before repairs start.'),
                ],
                related=[R_VINYL, R_ALUMINUM, R_CARE],
            ),
        },
    ),
    "fence-guides/long-country-driveway-fence": dict(
        kicker="Fence Guides", photo='split-rail',
        photo_alt='Crossbuck wood rail fence along a green lawn',
        blurb='Fencing both sides of a long drive so it looks good and still works for trucks.',
        sites={
            "dadecity": dict(
                name='Fencing a Long Country Driveway',
                tagline="It's the first thing visitors see and the last thing you want to mow around.",
                meta_title='Fencing a Long Country Driveway Near Dade City, FL | {brand}',
                meta='Ideas for fencing a long driveway or rural frontage near Dade City: one side or both, rail styles, room for trucks and mowing, culverts and ditches, side gates and doing it in stages.',
                intro=[
                    "Turn off a county road near Dade City and there's a good chance the house is a long way back. A fence along that drive gives the place an entrance and keeps animals off the lane. It's also a lot of fence, so small decisions about spacing and style get multiplied over hundreds of feet.",
                ],
                glance=[
                    'Decide what it needs to hold',
                    'Leave wide shoulders',
                    'Keep ditches and culverts open',
                    'Add side gates to the fields',
                    'Build the front first if you like',
                ],
                sections=[
                    ('Is it for looks, for livestock, or both?', ["A decorative rail fence and a working pasture fence can look alike from the road, but they aren't built alike. If cattle, horses or goats will be on the other side, the fence has to be planned for them, often with wire mesh on the animal side. If it's only marking the drive, you can go lighter and space things more simply."]),
                    ('One side or two', ['Fencing both sides creates a proper lane, so you can move animals across it and leave the entrance gate open during the day. Fencing one side costs less and may be all you need if the other side is woods or lawn. Think about where the lane ends as well, so the fence arrives somewhere sensible near the house.']),
                    ('Give trucks and mowers some room', ["The gravel may be narrow, but a delivery truck's mirrors aren't. Set the lines back from the edge of the drive so there's space to pass, turn and pull over. That strip will need cutting, so make it wide enough for your mower to get through in full passes. Allow extra at any bend, since long trailers cut the inside corner."]),
                    ('Ditches, culverts and wet spots', ["Many country drives cross a roadside ditch on a culvert. The land around it may be public right-of-way or carry a drainage easement, and the pipe has to stay clear. Fences shouldn't block that flow. Look at the drive after a good rain, because soft ground is easier to plan around than to fix later."]),
                    ('Styles that suit a long view', ["Three- or four-rail board fence is the classic look, and dark colors settle into the landscape. Split rail and crossbuck are more rustic. Vinyl rail skips the painting, which counts when there's this much of it. Some owners use board for the stretch that shows from the road, then change to field fence farther in."]),
                    ('Gates off the lane', ["Add a gate into each field from the drive while the fence is being built. Place them where a tractor can swing in without a three-point turn. Stout posts are needed at gates, ends and corners, since that's where a long run of fence pulls hardest."]),
                    ('Before the first post', ["A long line calls for a current survey, because the old tree row may not be the boundary. Rules for road frontage and farm property vary from place to place, and they're updated, so we check with the office that covers your address before the design is final. If a permit applies, you submit it with the diagram we draw."]),
                ],
                faqs=[
                    ('Can we do the driveway in stages?', 'Yes. Many people build the entrance and road frontage first and extend the lane later. Plan the whole route up front so the pieces line up.'),
                    ("What's the least expensive option for a long drive?", 'Usually wire field fence. A common compromise is board fence at the entrance and wire along the rest.'),
                    ('Will the fence get in the way of deliveries?', "Not if it's set back far enough. Tell us the largest vehicle that comes in and we'll plan the width around it."),
                ],
                related=[R_SPLIT, R_DRIVEWAY, ("Pasture &amp; Livestock Fence Basics", "fence-guides/pasture-livestock-fence-basics.html", "Choosing a fence for the animals behind it.")],
            ),
        },
    ),
    "fence-guides/sun-sand-fence-material": dict(
        kicker="Fence Guides", photo='hurricane-fence-repair.webp',
        photo_alt='White vinyl privacy fence with lattice top along a Florida side yard',
        blurb='How vinyl, wood, aluminum and chain link hold up to full sun, sandy soil and sprinklers.',
        sites={
            "springhill": dict(
                name='Choosing a Fence for a Sunny, Sandy Yard',
                tagline='Full sun, dry sand and a sprinkler every other morning. Some fences mind that more than others.',
                meta_title='Best Fence for a Sunny, Sandy Yard in Spring Hill | {brand}',
                meta='Which fence suits a sunny Spring Hill yard with sandy soil: how vinyl, wood, aluminum and chain link handle UV, heat, sprinklers, mowers and well-water stains, in plain language.',
                intro=[
                    "If your yard has more sun than shade and more sand than soil, you've got a typical Spring Hill lot. It drains quickly, which is nice, but it bakes a fence all day and doesn't give the posts much to grip. The good news is that every common fence can work here. They just age in different ways, so pick the kind of upkeep you can live with.",
                ],
                glance=[
                    'Sun is harder on wood than rain',
                    'Light colors stay cooler',
                    'Posts matter as much as panels',
                    'Sprinklers leave marks',
                    'Match the fence to your upkeep',
                ],
                sections=[
                    ('Vinyl: wash it and forget it', ["Vinyl doesn't rot and never needs stain. White reflects heat and shows less fading, while darker colors get hotter to the touch in July. Ask what the manufacturer's warranty says about fading for the color you like. A hose, a soft brush and some mild soap take care of the green film that shows up on the shady side."]),
                    ('Wood: good-looking, but it needs you', ["Sun dries wood out, and boards can cup, crack and turn gray. New wood should dry for two to three months before staining, and after that it'll want another coat every few years. If you enjoy that sort of project, wood is a lovely fence. If you're reading this hoping to avoid it, look at the other options."]),
                    ('Aluminum: open and easy', ["Aluminum won't rust, and its powder-coated finish stands up well to sun. Because it's open, wind passes through and the grass on both sides still gets light. It won't give you privacy, so many people use it in back and put solid panels where the neighbors are closest."]),
                    ('Chain link: the practical one', ["It's usually the lowest-cost choice for keeping a dog in, and there's very little to maintain. Black vinyl-coated chain link almost disappears against the plants. Coated fabric also has another layer of protection over the metal, which helps where sprinklers hit it."]),
                    ('Sand changes the post work', ['Whatever you choose, the posts carry it. Loose sand moves more easily than clay, so depth and a solid footing matter, especially for tall solid panels that catch the wind. If you already have a fence that\'s tipping, our guide to <a href="fence-guides/leaning-fence-posts.html">leaning fence posts</a> explains why it happens.']),
                    ('Sprinklers and well water', ["Sandy yards get watered often, and that water lands somewhere. Well water with iron in it can leave orange stains on any light-colored fence. Turn heads away from the fence or switch to a smaller pattern along that edge. It's cheaper than scrubbing."]),
                    ('One more check', ["Your community may have a say in material and color, and the county has its own codes, which are revised from time to time. We check the current requirements for your address before you commit, so you're choosing from fences you can actually build."]),
                ],
                faqs=[
                    ('Does vinyl get brittle in the Florida sun?', "Fence-grade vinyl is made with UV protection, and quality matters. Ask to see the manufacturer's warranty before you decide."),
                    ("What's the easiest fence to look after?", 'Vinyl for privacy, aluminum for an open look. Both mostly need rinsing and a clear strip along the bottom.'),
                    ('Will grass grow along a solid fence?', 'It depends on which way the fence faces. The shaded side can get thin, and a narrow bed of mulch or stone there also keeps the string trimmer away.'),
                ],
                related=[R_VINYL, R_WOOD, R_ALUMINUM],
            ),
        },
    ),
    "fence-guides/replacing-old-wood-fence": dict(
        kicker="Fence Guides", photo="wood",
        photo_alt="New wood privacy fence along a shaded backyard",
        blurb="What turns up when an old wood fence comes out, and how to plan for it.",
        sites={
            "brandon": dict(
                name="Replacing an Old Wood Fence: What Turns Up",
                tagline="An old fence hides a few things. It's better to know about them before the new one is ordered.",
                meta_title="Replacing an Old Wood Fence in Brandon, FL | {brand}",
                meta="What Brandon homeowners find when an old wood fence comes out: lines that don't match the survey, tree roots, vines, buried concrete and shared fences, plus choosing what goes back.",
                intro=["Plenty of Brandon backyards still have a wood fence that's been patched more than once. A new picket here, a propped-up post there, and eventually there's more patch than fence. Taking it out is the simple part. What slows a job down is what the old fence was hiding, so here's what to look for while it's still standing."],
                glance=["Compare the old line to your survey", "Look for roots and vines", "Ask who owns a shared fence", "Decide on wood or a new material", "Check current local rules"],
                sections=[
                    ("The old line may not be the property line", [
                        "People tend to treat an old fence as the boundary. Often it isn't. It may have been set a foot or two inside the lot to dodge a tree, or it may have drifted over the line when someone rebuilt it years ago. Putting the new fence in the same holes repeats the mistake.",
                        "Dig out your survey before you ask for a quote. We need a copy before we build, and it settles the question of where the new fence belongs.",
                    ]),
                    ("Roots, vines and things that grew in", [
                        "Trees that were saplings when the fence went up may now have roots right where the posts need to go. Sometimes the answer is to shift a post or change the spacing. Cutting large roots can hurt the tree, so point out any tree you want to keep.",
                        "Vines are the other surprise. They can be the only thing holding a rotten panel upright. We can remove some growth, with any charge shown on your quote. A line that's badly overgrown may need a clearing company first.",
                    ]),
                    ("What's under the ground", [
                        "Old posts were often set in concrete, and a fence that's been repaired a few times can have two or three footings side by side. Irrigation lines and low-voltage lighting wires also tend to run along fences. Utility locates don't usually mark those private lines, so show us where yours are if you know.",
                    ]),
                    ("When the fence is shared", [
                        "If your neighbor's yard is on the other side, find out who owns the old fence before anyone takes it down. Check your survey and your closing papers, then have a friendly conversation. Agree on the date, who's paying, and what happens with their dog while the line is open. A short note in writing saves arguments later.",
                    ]),
                    ("Wood again, or something else?", [
                        "Wood is still a good choice if you like the look and don't mind looking after it. New wood needs two to three months to dry before it's stained. If you're replacing the fence because you're tired of the upkeep, vinyl gives you the same privacy without staining, and aluminum suits a side where you'd rather see out.",
                        "You can also mix them: privacy along the back and something open near the front. Just plan where the two styles meet so the change looks intentional.",
                    ]),
                    ("Don't assume the old rules still apply", [
                        "A fence that was fine when it was built isn't automatically fine to rebuild the same way. Local codes and ordinances change, and height, placement and permit rules can depend on your address and the type of fence. We check the current requirements with the local office before we build. If you need a permit, you submit it as the owner, and we give you the fence diagram to go with it.",
                    ]),
                ],
                faqs=[
                    ("Can the new fence go exactly where the old one was?", "Often, but not always. We compare the old line with your survey first, because old fences aren't always on the right spot."),
                    ("Can I keep part of the old fence?", "If a section is solid, sometimes. The new boards won't match the old ones in color for a while, and the older section will likely wear out first."),
                    ("How soon can I stain a new wood fence?", "Give it two to three months to dry. We offer staining for fences we installed."),
                ],
                related=[R_REPLACE, R_WOOD, R_VINYL],
            ),
        },
    ),
    "fence-guides/small-backyard-fence": dict(
        kicker="Fence Guides", photo="picket",
        photo_alt="White picket fence enclosing a small yard between two homes",
        blurb="Getting privacy and access in a small yard without making it feel boxed in.",
        sites={
            "riverview": dict(
                name="Fencing a Small Backyard",
                tagline="When every foot counts, where the fence goes matters as much as what it's made of.",
                meta_title="Small Backyard Fence Ideas in Riverview, FL | {brand}",
                meta="Fence ideas for small Riverview backyards: where to use privacy and where to stay open, colors that feel lighter, gates that save space, side yards, drainage and AC access.",
                intro=["Many newer Riverview homes sit close to their neighbors, with a compact yard behind and a narrow strip down each side. A fence can turn that into a private outdoor room, or it can make it feel like a hallway. The difference comes down to a handful of choices you make before anything is built."],
                glance=["Put privacy where you're overlooked", "Stay open where there's a view", "Choose gates that swing the right way", "Keep room around the AC", "Don't block drainage"],
                sections=[
                    ("Decide which sides need privacy", [
                        "Sit where you'd actually sit, on the patio or by the grill, and look around. Usually one or two directions feel exposed and the rest are fine. Solid panels belong on those sides. If the back of the yard faces a pond or open space, a see-through fence there makes the whole yard feel longer, and your HOA may want it anyway.",
                    ]),
                    ("Keep it from feeling closed in", [
                        "Light colors bounce sunlight around, while a dark solid fence can feel heavy up close. Horizontal lines make a short run look wider, if your association allows that style. Semi-privacy panels, or a lattice top, let in some air and light and still block most of the view.",
                        "Tall isn't always better either. In a small yard a tall solid fence also throws more shade, which matters if you're trying to grow grass along it.",
                    ]),
                    ("Gates that don't eat the yard", [
                        "A gate needs clear space to swing, and in a tight side yard that space may be your only path. Think about which way it should open and what's behind it: trash carts, a hose reel, the AC unit. Measure your mower and carts before you pick a width. It's an easy thing to check now and an annoying thing to discover later.",
                    ]),
                    ("The side yard is a work area", [
                        "Most of the equipment lives there: the AC condenser, the electric meter, cleanouts and hose bibs. Leave room for a technician to work and for air to move around the condenser, and make sure the meter can still be reached. We mark these on the site visit so a post doesn't end up in the way.",
                    ]),
                    ("Let the water through", [
                        "Homes that sit close together often share a shallow swale between them that carries rain to the street or a pond. A fence can usually cross that area, but it shouldn't dam it. Keep the bottom of the fence clear of the flow line, and don't fill the swale to level the ground. Your survey will show if a drainage easement runs there too.",
                    ]),
                    ("Check the rules for your lot", [
                        "On a small lot, a foot or two of setback is a real piece of the yard. City and county rules vary and get updated, and your HOA may have its own. We check with the local office on what applies now, before the layout is final, so the plan you approve is one you can build.",
                    ]),
                ],
                faqs=[
                    ("Will a privacy fence make my yard look smaller?", "It can if it's dark and solid on every side. Using privacy only where you need it, with lighter colors or an open section, keeps the yard feeling bigger."),
                    ("Can I connect to my neighbor's fence?", "Only with their permission, and the HOA may have a say. We generally prefer your fence to stand on its own posts so it doesn't depend on theirs."),
                    ("Do I need to fence the whole yard?", "No. Many people fence the back and sides and tie into the house, and some only screen the patio."),
                ],
                related=[("Semi-Privacy Fence", "semi-privacy-fence.html", "Airflow and light with most of the privacy."), R_GATES, R_PICKET],
            ),
        },
    ),
    "fence-guides/hoa-fence-application-mistakes": dict(
        kicker="Fence Guides", photo="hurricane-fence-repair.webp",
        photo_alt="White vinyl privacy fence with lattice top along a Florida side yard",
        blurb="The small gaps that stall an HOA fence application, and how to avoid them.",
        sites={
            "wesleychapel": dict(
                name="Why HOA Fence Applications Get Sent Back",
                tagline="Most delays aren't about the fence. They're about something missing from the paperwork.",
                meta_title="HOA Fence Application Mistakes in Wesley Chapel | {brand}",
                meta="Common reasons HOA fence applications stall in Wesley Chapel: vague descriptions, missing surveys, old guidelines, unmarked gates and easements, and what to have ready before you apply.",
                intro=["If you live in Seven Oaks, Meadow Pointe, Epperson or most other Wesley Chapel communities, your fence probably starts with an application. Reviewers can only approve what's in front of them. When something is missing or unclear, the packet comes back and you wait for another review. These are the gaps to close before you send it."],
                glance=["Use the current guidelines", "Mark the fence line on a survey", "Name the exact style and color", "Show every gate", "Wait for written approval"],
                sections=[
                    ("Working from old guidelines", [
                        "Associations revise their rules, and the copy in your closing folder may be out of date. So might your neighbor's fence, which could have been approved under an earlier version. Ask the management company for the current fence guidelines and the current form before you choose anything.",
                    ]),
                    ("A description that's too vague", [
                        "\"White vinyl fence\" leaves a reviewer guessing. Is it full privacy, semi-privacy or picket? How tall? Which white? Spell out the style, height, color and post cap, and attach a picture of that exact product. We give you those details for the fence you pick.",
                    ]),
                    ("No clear line on the survey", [
                        "A sketch on notebook paper is a common reason for questions. Use a copy of your property survey and draw the fence where it will really go, including where it meets the house and how far it sits from each property line. If you can't find your survey, look through your closing papers or ask the title company. Do that early, since it's the piece people most often have to hunt for.",
                    ]),
                    ("Gates, easements and CDD land left off", [
                        "Show each gate, its width and which way it swings. If the survey has an easement, mark it, and keep the fence out of it unless you know it's allowed. In communities with a CDD, the ground behind your lot may belong to the district. A plan that shows you've noticed gets fewer questions than one that ignores it.",
                    ]),
                    ("Mixing up HOA approval and local rules", [
                        "They're two separate checks. Your association looks at its own standards. The county or city has its own codes and ordinances, and those can change from year to year. A yes from one doesn't cover the other. We check the current local requirements for your address, and you submit any permit as the property owner, with our fence diagram attached.",
                    ]),
                    ("Starting before the answer comes back", [
                        "A verbal okay from a board member isn't approval. Wait for the written decision and read it for conditions, such as a different color or a gate moved a few feet. Building first can mean paying to change a brand-new fence.",
                    ]),
                    ("Have this ready before you apply", [
                        "Put these in one folder: the current guidelines, the completed form, your survey with the fence and gates drawn on it, a product sheet with the color, and any contractor paperwork they ask for. Our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> walks through the process step by step.",
                    ]),
                ],
                faqs=[
                    ("My neighbor has the same fence. Is mine automatically approved?", "No. Rules may have changed since theirs was approved, and your lot may be treated differently, for example if it backs up to a pond."),
                    ("Do you submit the HOA application for me?", "The application comes from you as the owner. We give you the fence diagram and product details to include."),
                    ("What if they ask for changes?", "Send us their comments. We can adjust the style, color or layout and give you an updated diagram to send back."),
                ],
                related=[R_HOA_GUIDE, R_VINYL, R_ALUMINUM],
            ),
        },
    ),
    "fence-guides/fence-on-a-slope": dict(
        kicker="Fence Guides", photo="aluminum",
        photo_alt="Black aluminum fence running along a gentle slope",
        blurb="Stepped or following the ground: how a fence handles a yard that isn't flat.",
        sites={
            "valrico": dict(
                name="Fencing a Sloped Yard",
                tagline="A fence can step down a slope or follow it. Which one suits you depends on the yard and the material.",
                meta_title="Fencing a Sloped Yard in Valrico, FL | {brand}",
                meta="How a fence handles a sloped Valrico yard: stepped panels or a line that follows the ground, which materials suit each, closing gaps for dogs, gates on a grade, and water runoff.",
                intro=["Florida has a reputation for being flat, and then you try to run a level fence across a real backyard. Some Valrico lots drop noticeably from the house to the back line, and even a gentle grade adds up over a long run. That's no reason to skip the fence. It just means deciding how the fence will deal with the slope before the posts go in."],
                glance=["Stepped or following the grade", "Some materials bend to a slope better", "Close the gaps under the steps", "Hang gates on the flattest spot", "Leave a path for rain"],
                sections=[
                    ("Two ways down a hill", [
                        "A stepped fence keeps each panel level and drops the next one a little lower, like a staircase. It looks crisp, but it leaves a triangle of open space under the low end of each panel. The steeper the ground, the bigger the triangle.",
                        "A fence that follows the grade is called racked. The posts stay upright while the rails tilt to match the ground, so the bottom stays close to the soil. It looks smoother on a long, steady slope and leaves fewer gaps.",
                    ]),
                    ("What each material can do", [
                        "Wood is the most flexible, because it can be built board by board to fit the ground. Many aluminum panels can rack, up to a limit set by the panel. Chain link handles gradual changes well. Solid vinyl panels have less give, so they're often stepped on anything more than a mild slope.",
                        "If you have your heart set on one style, tell us early. We'll measure the drop and tell you whether that panel can follow it or needs to step.",
                    ]),
                    ("Dealing with the gaps", [
                        "A small gap under a step may not bother you. It will interest a beagle. Options include shorter steps, boards trimmed to fit the ground on a wood fence, or a bit of grading. Piling soil against the fence isn't a good fix, since damp dirt shortens the life of wood and washes out anyway.",
                        "If the fence is part of a pool barrier, gaps matter for safety and inspection, so mention the pool at the start.",
                    ]),
                    ("Gates need level ground", [
                        "A gate that swings uphill will scrape. Where we can, we put gates on the flattest part of the line or have them swing toward the low side. For a wide opening on a sloping drive, a slide gate can work better, provided there's a level run beside it.",
                    ]),
                    ("Water runs downhill too", [
                        "In a summer storm, a slope sends water straight at the low end of the fence. Leave it somewhere to go. A solid fence that sits tight to the ground across that path collects leaves and mulch, and the soil around the posts can wash out. After the first few big rains, walk the line and look for bare spots around the footings.",
                    ]),
                    ("Height on a slope, and the local rules", [
                        "On uneven ground, the same fence can measure differently depending on where you hold the tape. Codes and ordinances set how height is measured and where a fence can go, and they're updated from time to time. We check what currently applies to your address with the local office before settling the design. An HOA, if you have one, may have its own answer.",
                    ]),
                ],
                faqs=[
                    ("Is a fence on a slope more expensive?", "It can be, because of extra labor, longer posts or custom cutting. We look at the grade on the site visit, and your quote shows the price for your yard."),
                    ("Can the top of the fence stay perfectly level?", "On a mild slope, sometimes. Over a bigger drop, a level top means a very tall fence at the low end, so stepping usually makes more sense."),
                    ("Should I level the yard first?", "Usually not just for the fence. If you're already planning grading or a retaining wall, do that work first so the posts go into finished ground."),
                ],
                related=[R_WOOD, R_ALUMINUM, R_GATES],
            ),
        },
    ),
    "fence-guides/fence-next-to-preserve": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="Building a fence that backs onto woods or conservation land: wildlife, plants and upkeep.",
        sites={
            "northtampa": dict(
                name="Building a Fence Along a Preserve or Conservation Area",
                tagline="Backing onto the woods is part of the appeal. The fence just has to live next to them.",
                meta_title="Fences Next to Preserves and Conservation Land in New Tampa | {brand}",
                meta="Planning a fence that backs onto wooded preserve or conservation land in Tampa Palms, Hunter's Green and New Tampa: gopher tortoises, digging animals, vines and leaf litter, and a strip for upkeep.",
                intro=["Many homes in Tampa Palms, Hunter's Green and the rest of New Tampa back onto wooded preserve or conservation land. It means shade, privacy and wildlife right behind the yard. It also means the fence line sits where the woods meet the lawn, and that edge brings a few things to plan for that a fence between two houses never sees."],
                glance=["Look for gopher tortoise burrows", "Close the gap under the fence", "Keep vines and leaves off it", "Leave a strip to maintain it", "Don't clear past your line"],
                sections=[
                    ("Gopher tortoises", [
                        f'Gopher tortoises live in yards as well as woods, and they dig wide, half-moon-shaped burrows in sandy ground. In Florida the tortoise is listed as Threatened, and both the tortoise and its burrow are protected by state law ({_link(FWC_TORTOISE, "FWC")}).',
                        f'The FWC says any work within 25 feet of a burrow counts as disturbing it, and that needs an FWC permit first ({_link(FWC_TORTOISE_PERMITS, "FWC permits")}). If you\'ve seen a burrow near where the fence will go, tell us. We check the line before we dig and plan around anything we find.',
                    ]),
                    ("Animals that dig and squeeze under", [
                        "Armadillos, raccoons and other animals that come out of the woods will use any gap under a fence. A fence set with the bottom close to the ground is harder to get under. For small dogs, puppy picket panels close the gaps between pickets near the ground on an aluminum fence.",
                        "No fence keeps out every animal, and snakes go wherever they like. But a fence without gaps at the bottom keeps most visitors out of the yard and most pets in.",
                    ]),
                    ("Vines, leaves and shade", [
                        "Vines from the woods grow onto a fence fast in the summer, and they hold moisture against it. Leaves pile up against the bottom, and heavy shade keeps wood damp for longer. Pull vines off while they're small, and rake leaves away from the base a few times a year.",
                        "Aluminum and vinyl shrug off damp shade better than wood. If you prefer wood, a good sealer and a fence that's kept clear of the soil help it last.",
                    ]),
                    ("Leave room to take care of it", [
                        "If the fence sits right against the trees, you can't reach the back side to trim, clean or repair it. Where your lot allows, set the fence a little inside the line so there's a strip you can mow and walk. Check your survey and HOA rules first, since some associations set where the fence must sit on lots backing onto conservation land.",
                    ]),
                    ("Your side of the line", [
                        "The land behind many New Tampa lots belongs to the HOA, the CDD or a conservation easement, and it's usually meant to stay natural. Trim what hangs over your own yard, but don't clear brush or cut trees past your line without checking who owns the land. We build only on your side, to the layout on your survey.",
                    ]),
                ],
                faqs=[
                    ("Will a fence keep wildlife out of my yard?", "It keeps most larger animals out, especially with no gap at the bottom. Snakes and small animals can still get through, and birds and squirrels go over."),
                    ("What if there's a gopher tortoise burrow near my fence line?", "Tell us before the install. Burrows are protected and work near them needs an FWC permit, so we plan the line around them."),
                    ("Can I clear the woods behind my fence?", "Usually not. That land often belongs to the HOA or CDD or is under a conservation easement. Check before cutting anything past your line."),
                ],
                related=[R_ALUMINUM, R_DOG, R_HOA_GUIDE],
            ),
        },
    ),
    "fence-guides/pond-lot-safety-kids-dogs": dict(
        kicker="Fence Guides", photo="dog-fence.webp",
        photo_alt="Black aluminum puppy-picket fence along a green lawn",
        blurb="Using your fence and gates to keep kids and dogs safe when the backyard faces a pond.",
        sites={
            "starkey": dict(
                name="Pond Lots: Keeping Kids and Dogs Safe",
                tagline="A pond view is a great thing to have. The fence is what keeps the water's edge out of reach.",
                meta_title="Pond Lot Fences for Kids and Dogs in Starkey Ranch | {brand}",
                meta="How Starkey Ranch, Odessa and Trinity families with pond lots use fences and gates to keep kids and dogs away from the water: self-closing gates, no gaps, alligator safety and daily habits.",
                intro=["A lot of homes around Starkey Ranch look out over a pond. It's a lovely view, but every Florida pond can have alligators, snakes and steep banks, and a toddler or a curious dog can get to the edge faster than you'd think. A well-planned fence and gate turn the backyard into a place they can play while you keep the view."],
                glance=["Close the yard on every side", "Self-closing, self-latching gates", "No gaps a small dog fits through", "Keep pets away from the water", "Never feed wildlife"],
                sections=[
                    ("Close the whole yard", [
                        "A fence on just the pond side leaves the side yards open, and kids and dogs find the gap. For safety, the fence should close the yard on every side, with the house as one wall. Most pond lots use open aluminum on the water side to keep the view, and the HOA may require it.",
                    ]),
                    ("Gates that close on their own", [
                        "Most of the time, a kid or a dog gets out because a gate was left open. Self-closing hinges and a latch that catches on its own keep the gate shut even when someone forgets. Put the latch high enough that small children can't reach it, and check every few months that it still closes firmly from any position.",
                        "If the yard has a pool, the fence and gates may also be your pool barrier, and Florida has specific rules for those. Our <a href=\"pool-fence-inspection-florida.html\">pool inspection guide</a> covers them.",
                    ]),
                    ("Close the gaps", [
                        "Small dogs can squeeze between standard pickets or under the bottom rail. Puppy picket panels add extra pickets near the ground, and keeping the bottom of the fence close to the grade stops digging and crawling. Gates should have the same spacing as the fence around them.",
                    ]),
                    ("Alligators and the water's edge", [
                        f'The FWC\'s advice is to keep pets away from the water\'s edge and never to feed alligators ({_link(FWC_GATOR_PDF, "FWC Living with Alligators")}). Walk dogs on a leash near ponds, and don\'t let them swim or drink there. A fence helps, but adults watching is still the main protection.',
                        f'If an alligator worries you, call the FWC Nuisance Alligator Hotline at 866-FWC-GATOR (866-392-4286) ({_link(FWC_GATOR, "FWC")}). Don\'t try to move it yourself.',
                    ]),
                    ("Habits that help", [
                        "Teach kids that the pond gate is a grown-ups-only gate. Keep toys and balls inside the fence so nobody climbs over to get them. Don't leave ladders, chairs or planters next to the fence where they help someone climb it.",
                    ]),
                ],
                faqs=[
                    ("Will an aluminum fence keep an alligator out?", "A solid, well-set fence makes it much harder for wildlife to wander into the yard, but no fence is a guarantee. Keep watching kids and pets near water."),
                    ("Can the gate face the pond?", "It can, if your HOA allows it. Many families choose a self-closing gate with a high latch so it stays shut."),
                    ("Will my HOA let me fence the pond side?", "Most allow it with open fencing such as aluminum. We give you the layout and details to submit."),
                ],
                related=[R_ALUMINUM, R_DOG, R_GATES],
            ),
        },
    ),
    "fence-guides/fix-sagging-gate": dict(
        kicker="Fence Guides", photo="fence-gates.webp",
        photo_alt="Wood fence and gate along a Florida backyard",
        blurb="Why gates drag and won't latch, and when a fix beats a new gate.",
        sites={
            "carrollwood": dict(
                name="Why Your Gate Sags, and How to Fix It",
                tagline="A gate that drags on the ground is telling you something. Here's how to read it.",
                meta_title="Fixing a Sagging Fence Gate in Carrollwood | {brand}",
                meta="Why fence gates in Carrollwood sag, drag and stop latching: loose hinges, a leaning hinge post, a racked frame or a gate that's too wide, plus which fixes work and when to rebuild.",
                intro=["Many Carrollwood homes have had their fences for a long time, and the gate is usually the first part to give up. It starts scraping the ground, the latch stops lining up, and you end up lifting it every time you open it. A sagging gate almost always has one of four causes, and each has its own fix."],
                glance=["Find which corner dropped", "Loose hinges are the easy fix", "A leaning post moves the whole gate", "Wood frames rack without a brace", "Wide openings need two gates"],
                sections=[
                    ("First, find out what moved", [
                        "Close the gate and look at the gap around it. If the latch side has dropped but the gate is still square, the problem is usually at the hinges or the post. If the gate itself has gone out of square, with the corners no longer at right angles, the frame has racked.",
                        "Put a level on the hinge post too. If it leans toward the opening, no amount of work on the gate will hold for long.",
                    ]),
                    ("Loose or worn hinges", [
                        "Screws work loose as wood dries and swells, and the gate slowly drops. Tightening them helps for a while. Replacing short screws with longer, heavier ones, or through-bolting the hinges, usually holds much better. If a hinge is bent or rusted, replace it with a heavier one sized for the gate.",
                    ]),
                    ("A leaning hinge post", [
                        "The hinge post carries the gate's whole weight, and it gets pulled every time the gate swings. In older fences, that post may be set too shallow or have rotted at the ground. When it leans, the gate leans with it. The fix is to reset or replace the post with a deeper footing, and gate posts are often heavier than the rest of the fence for this reason.",
                    ]),
                    ("A wood frame that has racked", [
                        "A wood gate needs a diagonal brace to stay square. It should run from the bottom corner on the hinge side up to the top corner on the latch side, so it pushes the latch side up. A brace put in the other way round does little. An anti-sag kit, a cable and turnbuckle running the opposite diagonal, can pull a racked gate back into shape.",
                        "If the boards are rotting or the frame keeps racking after it's been braced, a new gate built on a metal frame is usually the better repair.",
                    ]),
                    ("A gate that's simply too wide", [
                        "One wide wood gate puts a lot of leverage on a single post. For a mower, a trailer or a boat, two gates that meet in the middle are easier to keep level, with a drop rod into the ground to hold one side closed. Aluminum and vinyl gates are lighter and tend to stay square longer at the same width.",
                    ]),
                ],
                faqs=[
                    ("Can a sagging gate be fixed, or do I need a new one?", "Many can be fixed by tightening or upgrading hinges, adding a brace, or resetting the post. If the frame is rotting, a new gate is usually the better choice."),
                    ("Why does my gate latch in winter but not in summer?", "Wood swells and shrinks with humidity, and posts can shift a little in wet soil. A gate set with a little more clearance, and posts set firmly, helps."),
                    ("Do you repair gates on fences you didn't build?", "Yes. We look at the gate, the hinges and the post and tell you what will actually hold."),
                ],
                related=[R_REPAIR, R_GATES, R_CARE],
            ),
        },
    ),
    "fence-guides/vinyl-fence-hurricane-season": dict(
        kicker="Fence Guides", photo="hurricane-fence-repair.webp",
        photo_alt="White vinyl privacy fence with lattice top along a Florida side yard",
        blurb="How vinyl fences handle storm winds in Westchase, and how to get yours ready.",
        sites={
            "westchase": dict(
                name="Vinyl Fences and Hurricane Season in Westchase",
                tagline="Vinyl handles Florida weather well. In a storm, how it was built matters most.",
                meta_title="Vinyl Fences and Hurricane Winds in Westchase | {brand}",
                meta="How vinyl privacy fences in Westchase hold up in storm winds: posts, footings and reinforcement, solid versus semi-privacy panels, getting ready before a storm, and what to check afterward.",
                intro=["White vinyl privacy fences are everywhere in Westchase, and for good reason: they don't rot, they don't need stain, and they stay clean with a rinse. When a tropical storm or hurricane comes through, though, a solid six-foot fence takes a lot of wind. Whether it rides it out depends far more on how it was built than on the vinyl itself."],
                glance=["Solid panels catch the most wind", "Posts and footings do the real work", "Reinforced posts at gates and corners", "Latch gates and clear the yard before a storm", "Check posts and rails afterward"],
                sections=[
                    ("Why a solid fence takes so much wind", [
                        "A solid privacy panel works like a sail. Wind can't pass through it, so the force pushes the whole section and loads every post along the line. Fences on open edges, like those backing onto a pond, a preserve or a wide street, take more of it than fences tucked between houses.",
                        "If you want privacy on a very open lot, a semi-privacy style with small gaps lets some wind through while still screening the yard.",
                    ]),
                    ("What makes a vinyl fence hold", [
                        "The posts and their footings carry the load. Posts set deep enough in concrete, and spaced the way the panel system calls for, matter more than anything else. Gate posts and end posts often get a metal insert or are filled with concrete, because they carry extra strain.",
                        "Rails should be locked into the posts the way the system is designed. In very strong winds, some vinyl panels can come out of their rails instead of the posts breaking, and those can often be put back in. A post that snaps or pulls out of the ground is a bigger repair.",
                    ]),
                    ("Before a storm", [
                        "Latch every gate and add a second latch or a tie if a gate tends to blow open. Move grills, planters, trash cans and anything else that could be thrown against the fence. Trim dead branches that hang over it if you have time.",
                        "If a section is already loose or leaning, get it looked at before storm season. A weak spot is where a fence usually starts to fail.",
                    ]),
                    ("After a storm", [
                        "Walk the fence once it's safe to go outside. Stay well away from any fence touching a downed power line, and call the utility. Look for posts that lean, rails that have pulled out, cracked caps and gates that no longer latch. Take photos before you move anything in case you need them for insurance.",
                        "Our <a href=\"hurricane-fence-repair.html\">storm fence repair page</a> explains how we handle damaged sections after a storm.",
                    ]),
                ],
                faqs=[
                    ("Will a vinyl fence survive a hurricane?", "No fence is storm-proof, but a vinyl fence with well-set, properly reinforced posts handles strong winds far better than one built to the minimum."),
                    ("Should I take my fence panels down before a storm?", "Usually not. Latch the gates, clear loose items and fix any weak sections ahead of time."),
                    ("Is semi-privacy vinyl better in wind?", "It lets some wind pass through, which reduces the load on the posts. It's worth considering on open lots."),
                ],
                related=[R_VINYL, R_REPAIR, R_REPLACE],
            ),
        },
    ),
    "fence-guides/new-construction-home-fence": dict(
        kicker="Fence Guides", photo="pool-fence.webp",
        photo_alt="Black aluminum pool fence around a lit backyard pool at dusk",
        blurb="Planning the first fence on a brand-new North Tampa home, from closing day to the last post.",
        sites={
            "northtampa": dict(
                name="Your First Fence on a New-Construction Home",
                tagline="A new house comes with a bare yard. A little planning makes the first fence the only one you need.",
                meta_title="Fencing a New-Construction Home in New Tampa | {brand}",
                meta="Planning a fence for a new-construction home in K-Bar Ranch, Cross Creek and the rest of New Tampa: your survey, easements, drainage swales, utility boxes, HOA review and where the fence fits with a pool.",
                intro=["Neighborhoods like K-Bar Ranch are still adding new homes, and most of them close with no fence at all. That's actually a good place to start. There's no old fence to tear out, and you get to decide exactly where the fence runs and how the gates work. The trick is knowing what's already on the lot before the first post goes in."],
                glance=["Your survey shows the lot lines", "Easements may limit where a fence sits", "Don't block the drainage swale", "Leave room around utility boxes", "Order the work with the pool and sod"],
                sections=[
                    ("Start with your closing survey", [
                        "The survey in your closing papers shows the lot lines, the house and any easements. It's the map we build the layout from. On a new lot the corner markers may still be visible, which makes it easy to confirm the lines before anything is set.",
                        "If the survey and what you see in the yard don't seem to match, it's worth sorting out before the fence goes in. Moving a fence later costs far more than checking first.",
                    ]),
                    ("Easements and drainage", [
                        "New lots often have drainage or utility easements along the back or sides. A fence may be allowed in an easement, but the utility or the HOA may need access, and a fence there could have to come out if they dig. Your survey and HOA rules tell you what applies.",
                        "Many new lots also have a shallow swale that carries rainwater toward the street or a pond. A fence across it should let water flow freely, so we leave a gap under the bottom rail where it crosses. Changing the grading can also affect your builder's warranty, so we work with the yard as it was graded.",
                    ]),
                    ("Utility boxes and meters", [
                        "Look for green power or cable boxes, meters and pull boxes near the lot lines. Utility crews need room to reach them, so we keep the fence clear and add a gate if the box ends up inside the yard. We also have the utility lines marked before we dig.",
                    ]),
                    ("HOA review comes first", [
                        "New Tampa associations review fence requests before anything is built, and newer sections sometimes have stricter style lists than older ones. Your builder may also have rules until the neighborhood is turned over to the homeowners. We give you a layout and product details to submit, and our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> covers what to send.",
                    ]),
                    ("Getting the order right", [
                        "If a pool is coming, tell us at the start. The pool and its barrier have to work together, and the final barrier usually goes in once the pool's location is set. We can build the rest of the fence first and close the pool side later, or do it all at once.",
                        "Sod and irrigation are usually in place at closing. We note where the sprinkler lines run so posts miss them, and we clean up so the new lawn isn't left torn up.",
                    ]),
                ],
                faqs=[
                    ("Can I put my fence right on the property line?", "Often you can build close to it, but HOA rules and easements may set the fence back. We lay it out from your survey and your approved plan."),
                    ("Do I need my builder's OK?", "If the builder still runs the HOA in your section, they may review the request. Check your documents, and we'll provide what they ask for."),
                    ("Should I wait until the pool is done?", "Not always. We can build most of the fence now and finish the pool barrier once the pool is in."),
                ],
                related=[R_HOA_GUIDE, R_ALUMINUM, R_DOG],
            ),
        },
    ),
    "fence-guides/how-to-choose-a-fence-contractor": dict(
        kicker="Fence Guides", photo="fence-gates.webp",
        photo_alt="Wood fence and gate along a Florida backyard",
        blurb="What to ask, and what to look for in a written proposal, before you hire a fence company.",
        sites={
            "lutz": dict(
                name="How to Choose a Fence Contractor",
                tagline="The right fence company is easy to spot once you know what to ask.",
                meta_title="How to Choose a Fence Contractor in Lutz, FL | {brand}",
                meta="How to compare fence companies in Lutz and Land O' Lakes: licensing and insurance, written proposals, post depth and concrete, removal, permits, HOA paperwork, warranty and payment terms.",
                intro=["Most people only hire a fence company once or twice, so it's hard to know what a good one looks like. Prices can differ quite a bit between quotes, and it isn't always clear why. These are the questions we'd ask if we were the ones hiring, and the things we put in our own proposals so you can compare."],
                glance=["Check licensing and insurance", "Get every quote in writing", "Ask how the posts are set", "Know who submits permits and HOA requests", "Read the warranty before you sign"],
                sections=[
                    ("Licensing and insurance", [
                        "Ask which counties the company is licensed in and ask for a certificate of insurance. A crew working in your yard should be covered if someone gets hurt or something gets damaged. We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we'll send the certificate if you ask.",
                    ]),
                    ("A written proposal you can compare", [
                        "A good proposal lists the material, the height, the total length, each gate and its width, and the hardware. It should also say whether removing the old fence and hauling it away is included. Two quotes for \"a six-foot privacy fence\" can be very different jobs once those details are written down.",
                        "If something you discussed isn't on paper, ask for it to be added before you sign.",
                    ]),
                    ("How the posts go in", [
                        "Posts are what keep a fence standing in a summer storm. Ask how deep they're set, whether they go in concrete, and how far apart they'll be. Ask what the gate posts are like too, since gates take the most strain. Lutz has a mix of sandy soil and low, wet spots, and a good installer will tell you how they handle both.",
                    ]),
                    ("Permits, the HOA and digging", [
                        "Ask whether a permit is needed, who submits it, and what drawings you'll get for the permit and the HOA. Ask whether they call in a utility locate before digging, which Florida law requires. Our guide to <a href=\"fence-guides/call-811-before-you-dig.html\">calling 811 before you dig</a> explains how that works.",
                    ]),
                    ("Warranty, schedule and payment", [
                        "Get the warranty in writing and read what it covers, for how long, and what voids it. Ask how the schedule works. We give you an install date in writing, and if weather moves it, we call you and give you as much notice as we can.",
                        "Ask how payments are split and what's due when. If you'd like to spread the cost out, ask whether financing is offered.",
                    ]),
                    ("Reviews and real work", [
                        "Read recent reviews and look for how the company handled a problem, not just the five-star ones. Ask for photos of fences they've built nearby, or the street of one you can drive by. A company that's proud of its work is happy to show it.",
                    ]),
                ],
                faqs=[
                    ("Why are fence quotes so different?", "Usually the scope is different: post depth and spacing, gate hardware, material grade, or whether removal is included. Compare the written details, not just the total."),
                    ("Should I pay a deposit?", "Many companies ask for one to order material. Make sure the amount and the payment schedule are written in the contract."),
                    ("What should a fence warranty cover?", "Ask about both the workmanship and the materials, how long each lasts, and what you'd need to do to keep it valid."),
                ],
                related=[R_REPLACE, R_FINANCING, R_REPAIR],
            ),
        },
    ),
    "fence-guides/front-yard-fence-ideas": dict(
        kicker="Fence Guides", photo="driveway-gates.webp",
        photo_alt="Modern Florida home at dusk with a horizontal fence and driveway gate",
        blurb="Front-yard fences that suit South Tampa homes, and what to check first.",
        sites={
            "southtampa": dict(
                name="Front-Yard Fence Ideas for South Tampa Homes",
                tagline="A front fence is part of how the house greets the street. Keep it low, open and well made.",
                meta_title="Front-Yard Fence Ideas for South Tampa Homes | {brand}",
                meta="Front-yard fence ideas for South Tampa bungalows, Mediterranean revivals and new builds: picket, aluminum and horizontal styles, gates and walkways, and checking city rules before you build.",
                intro=["South Tampa has some of the most walkable streets in the city, and front yards here are seen up close every day. A front fence can frame a garden, keep a dog or a toddler from reaching the sidewalk, and give an older home a finished look. It works best when it's low, partly open, and chosen to match the house."],
                glance=["Match the fence to the house style", "Keep it low and partly open", "Plan the gate around the front walk", "Leave room for plants on both sides", "Check city rules before you build"],
                sections=[
                    ("Start with the style of the house", [
                        "Bungalows and older cottages look natural with a white or painted wood picket, or a simple aluminum picket in black. Mediterranean and Spanish-style homes often suit black aluminum or steel with a clean top rail, sometimes paired with low stucco piers. Newer modern homes look sharp with a low horizontal fence in wood or a slatted aluminum style.",
                        "If you aren't sure, look at the trim and railings already on the house. A fence that repeats their color and shape almost always looks right.",
                    ]),
                    ("Keep it low and open", [
                        "Front fences that you can see through feel welcoming and keep the house visible from the street, which many homeowners like for safety too. Front yards often have lower height limits than backyards, and the details depend on your address and zoning, so this is one place to check the rules before choosing a design.",
                        "For privacy in front, a low fence with plantings behind it often does more than a taller fence would, and it looks better from the sidewalk.",
                    ]),
                    ("The gate and the front walk", [
                        "Line the gate up with the front walk or the steps, so the path from the sidewalk to the door is straight. A gate a little wider than the walk feels generous, and a latch that's easy to open from both sides makes it practical for deliveries and guests.",
                        "If you want to keep a dog in, choose a self-closing gate and make sure the latch catches every time. If the front fence is part of a pool barrier, it has to meet Florida's pool barrier rules, and we build it to them.",
                    ]),
                    ("Leave room to plant", [
                        "Front fences look best with something growing along them. Set the fence back far enough from the sidewalk to plant on the street side if you'd like, and leave space behind it for shrubs or flowers. Keep sprinkler heads aimed away from wood so the bottom of the fence stays dry.",
                    ]),
                    ("Check the rules first", [
                        "Inside Tampa city limits, front-yard fences have their own rules on height and placement, and corner lots and driveways can have visibility requirements. Some streets are also in historic districts with their own review. We check what your address needs, and give you the fence diagram for any permit you submit before anything is built.",
                    ]),
                ],
                faqs=[
                    ("How tall can a front-yard fence be in South Tampa?", "It depends on your address, zoning and the fence design, and front yards usually allow less height than backyards. We check the current rules for your property before we quote."),
                    ("What's the most popular front fence style here?", "White wood picket on bungalows and black aluminum on Mediterranean and newer homes are the most common requests."),
                    ("Can a front fence keep my dog in?", "Yes, with a self-closing gate and a latch that catches every time. For small dogs, puppy picket panels close the gaps near the ground."),
                ],
                related=[R_PICKET, R_ALUMINUM, R_GATES],
            ),
        },
    ),
    "fence-guides/best-time-to-install-fence": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="How the seasons, the HOA calendar and a new build affect when to put in a fence.",
        sites={
            "starkey": dict(
                name="The Best Time of Year to Install a Fence",
                tagline="You can build a fence here any month. Planning around the calendar just makes it easier.",
                meta_title="Best Time of Year to Install a Fence in Starkey Ranch | {brand}",
                meta="When to install a fence in Starkey Ranch, Odessa and Trinity: hurricane season, summer rain, HOA approval time, new-build move-ins and pool timing.",
                intro=["Fences go in all year round in the Tampa Bay area. There's no frozen ground to wait out. But the calendar still matters: hurricane season, summer storms, how long your HOA takes to approve a request, and where you are in moving into a new home all affect when it's easiest to get your fence built. Here's how we'd plan it."],
                glance=["Fences go in year-round here", "Aim to finish before peak storm season", "Summer storms can shift a day", "Add HOA review time to your plan", "New build? Plan around sod and pool"],
                sections=[
                    ("Fall through spring: the easy stretch", [
                        "The drier months from late fall into spring are usually the simplest time to build. Afternoon storms are less frequent, yards are easier to work in, and the ground is firm. If you have the flexibility, it's a good time to start the conversation, get your HOA approval and get on the schedule.",
                    ]),
                    ("Hurricane season", [
                        f'The Atlantic hurricane season runs from June 1 through November 30 ({_link(NHC_SEASON, "National Hurricane Center")}). If you\'re replacing an old, leaning fence, it\'s better to do it before the stormiest part of the season than to wait for a storm to take it down. After a big storm, a lot of homeowners need fence work at the same time.',
                    ]),
                    ("Summer: still a fine time to build", [
                        "Plenty of fences go in during the summer. Afternoon thunderstorms are common, so crews start early and work around them. Sometimes a storm moves an install day. You get an install date in writing, and if weather moves it, we call you and give you as much notice as we can.",
                    ]),
                    ("Count the HOA approval time", [
                        "In Starkey Ranch and most nearby communities, the association has to approve a fence before it goes in. Review times vary, so check how often your committee meets and what it needs. Add that time to your plan. If you want the fence by a certain date, like before a new puppy comes home or a family event, start the approval early.",
                        "Our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> covers what to include so the request isn't sent back.",
                    ]),
                    ("Moving into a new home", [
                        "If you're building or just closed on a new home, think about the order of the yard work. Irrigation and sod are often in place before you move in. A pool usually comes before the final pool barrier fence, because the pool and its inspection affect where the barrier goes. Tell us what's planned and we'll fit the fence in at the right point.",
                        "Many new owners want the fence before they move a dog in. Getting the HOA request in soon after closing keeps that wait short.",
                    ]),
                ],
                faqs=[
                    ("Can you install a fence in the rainy season?", "Yes. Crews work around afternoon storms. Occasionally weather moves an install day, and we call you if it does."),
                    ("How far ahead should I plan?", "Start with your HOA's review time, then add a little room for scheduling. Starting early helps if you need the fence by a certain date."),
                    ("Should I wait until after hurricane season to replace my fence?", "If the old fence is weak or leaning, it's usually better to replace it before peak storm season rather than after a storm."),
                ],
                related=[R_REPLACE, R_HOA_GUIDE, R_DOG],
            ),
        },
    ),
    "fence-guides/vinyl-vs-wood-florida": dict(
        kicker="Fence Guides", photo="hurricane-fence-repair.webp",
        photo_alt="White vinyl privacy fence with lattice top along a Florida side yard",
        blurb="How vinyl and wood handle humidity, shade and sprinklers, and what each asks of you.",
        sites={
            "carrollwood": dict(
                name="Vinyl vs. Wood in Florida Humidity",
                tagline="Both make a good privacy fence. They age very differently in a damp, shady yard.",
                meta_title="Vinyl vs. Wood Fence in Carrollwood's Humidity | {brand}",
                meta="Vinyl or wood for a Carrollwood privacy fence? How each handles humidity, shade, mildew, heat and sprinklers, what upkeep each needs, and how repairs differ.",
                intro=["When Carrollwood homeowners replace an old wood fence, the first question is usually whether to go back to wood or switch to vinyl. Both make a solid privacy fence. The difference is how they handle our damp air, big shade trees and daily sprinklers, and how much time you want to spend on upkeep. Here's how we explain it on a visit."],
                glance=["Wood looks warm; vinyl looks crisp", "Humidity works on wood all year", "Vinyl gets mildew but washes clean", "Wood repairs are board by board", "Check your HOA's material list"],
                sections=[
                    ("How each one looks", [
                        "Wood has a natural grain and warmth that suits many of Carrollwood's older ranch and two-story homes. It can be stained to match trim or left to weather to a soft gray. Vinyl has a smooth, uniform finish in white, tan or similar colors, and it keeps that look without paint or stain. Neither is the right answer for every house, so look at the house first.",
                    ]),
                    ("What humidity does to wood", [
                        "Wood takes on moisture from humid air, rain and sprinklers, then dries out in the sun. Over the years that cycle makes boards cup, twist and split, and fasteners work loose. In shady corners the wood stays damp longer, so mildew and rot start sooner, especially at the bottom of the boards and the base of the posts.",
                        "Sealing or staining slows this down, and keeping sprinklers off the fence helps a lot. A wood fence in Carrollwood can look good for a long time, but it needs that regular care.",
                    ]),
                    ("What humidity does to vinyl", [
                        "Vinyl doesn't absorb water, so it won't rot, cup or split from moisture. What it does get, on shady sides and near sprinklers, is a green or gray film of mildew and dirt. It looks bad but washes off with a garden hose, a soft brush and mild soap.",
                        "Vinyl also expands a little in the heat. A properly installed fence leaves room for that in the rails and posts, which is one reason vinyl should be installed by someone who has done it many times.",
                    ]),
                    ("Under big oaks and near the lake", [
                        "Heavy shade and lakefront lots are where the difference shows most. Wood under a dense canopy or near the water rarely dries out, so it needs more frequent cleaning and sealing. Vinyl handles those spots better, though you'll rinse it more often than a fence in full sun.",
                        "Falling limbs can crack a vinyl panel or break wood pickets. Either way, it's usually a section repair rather than a new fence.",
                    ]),
                    ("Repairs and upkeep over the years", [
                        "Wood is easy to fix a piece at a time: a cracked picket or a loose rail can be replaced in minutes, and stain evens out the color. Vinyl is repaired by the panel or rail, and older vinyl may be slightly different in color from new parts.",
                        "For upkeep, wood needs cleaning and a fresh coat of stain or sealer every few years. Vinyl needs a wash once or twice a year. Our <a href=\"fence-care.html\">fence care guide</a> covers both.",
                    ]),
                    ("Before you decide", [
                        "If you're in Carrollwood Village or another neighborhood with an association, check which materials and colors are allowed. Then think about how long you plan to stay and how much upkeep you want. We bring samples of both so you can see them next to your house.",
                    ]),
                ],
                faqs=[
                    ("Is vinyl or wood better in a shady yard?", "Vinyl usually holds up better in heavy shade because it can't rot. It will need rinsing more often to keep mildew off."),
                    ("Will a vinyl fence turn green?", "The surface can collect mildew in shade or near sprinklers. It washes off with a hose, soft brush and mild soap."),
                    ("Can I replace my wood fence with vinyl on the same line?", "Usually, yes. We remove the old fence and footings, haul them away and set new posts for the vinyl. Check your HOA's material list first."),
                ],
                related=[R_VINYL, R_WOOD, R_REPLACE],
            ),
        },
    ),
    "fence-guides/good-neighbor-fence": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="How to build a new fence without starting a feud next door.",
        sites={
            "westchase": dict(
                name="Good-Neighbor Fence Tips",
                tagline="A new fence goes better when the neighbors hear about it from you first.",
                meta_title="Good-Neighbor Fence Tips for Westchase Homes | {brand}",
                meta="How Westchase homeowners can plan a new fence that keeps the peace next door: talking first, the property line, which side faces out, shared costs, access during the work and tying into existing fences.",
                intro=["In Westchase, houses sit close together and most fences run right along the line between two yards. That means your new fence is also your neighbor's new view. A few conversations and a little planning before the work starts can save a lot of tension afterward. Here's what we suggest."],
                glance=["Talk to the neighbors first", "Confirm the line with your survey", "Plan which side faces out", "Put any cost sharing in writing", "Ask before working from their yard"],
                sections=[
                    ("Talk before you submit anything", [
                        "Let the neighbors know you're planning a fence before you send your request to the association. Tell them the style, height and roughly when the work will happen. Most neighbors are fine with it. Some will want to share the cost, and some will have a dog, a gate or a sprinkler line you'll want to know about.",
                    ]),
                    ("Know where the line is", [
                        "Your survey shows the property line. Building the fence just inside your own line keeps it clearly yours and avoids arguments later. If there's an old fence, don't assume it sits on the line; older fences are often off by a little.",
                        "If you and the neighbor disagree about where the line is, sort that out before anything is built. A surveyor can stake the corners.",
                    ]),
                    ("Which side faces out", [
                        "Most wood and many vinyl fences have a finished side and a side that shows the posts and rails. Many associations require the finished side to face out toward neighbors and the street, and it's the friendlier choice anyway. Check your community's guidelines when you prepare your <a href=\"hoa-fence-approval-guide.html\">approval request</a>.",
                        "Board-on-board and many vinyl privacy styles look nearly the same from both sides, which avoids the question entirely.",
                    ]),
                    ("If you're sharing the cost", [
                        "When a neighbor offers to split the cost of a fence on the shared line, agree on the details in writing: who pays what, who owns it, who maintains it, and what happens if one of you sells. It doesn't need to be formal. A short signed note or email that both of you keep is far better than a handshake you remember differently in five years.",
                    ]),
                    ("During the work", [
                        "Taking out an old fence and setting new posts sometimes means a crew needs to step into the neighbor's yard. Ask the neighbor ahead of time, and let them know when the old fence will come down so they can keep pets inside. We keep the work tidy on both sides and haul away the old fence.",
                        "If your new fence will meet a neighbor's existing fence, don't attach to their posts without asking. A separate end post next to theirs usually looks cleaner and keeps each fence independent.",
                    ]),
                    ("After it's up", [
                        "Ask the neighbor to walk the finished fence with you. Point their sprinklers away from it if they're hitting it, and agree on how you'll handle trimming plants along the line. A fence that both households are happy with is one that lasts.",
                    ]),
                ],
                faqs=[
                    ("Does my neighbor have to pay for half the fence?", "Not unless they agree to. If they offer, put the arrangement in writing, including who maintains it."),
                    ("Can the ugly side face my yard?", "Many associations require the finished side to face out. Board-on-board and many vinyl styles look good on both sides, which avoids the issue."),
                    ("Can you build if the neighbor's old fence is on the line?", "Yes. We can build a new fence just inside your line, or replace a shared fence if both owners agree. We'll go over the options on site."),
                ],
                related=[R_PRIVACY, R_HOA_GUIDE, R_REPLACE],
            ),
        },
    ),
    "fence-guides/privacy-fence-busy-road": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="What a privacy fence does for a yard that backs up to traffic, and what it doesn't.",
        sites={
            "brandon": dict(
                name="Privacy Fences for Homes Near Busy Roads",
                tagline="It will hide the traffic. It won't silence it. Here's how to get the most from it.",
                meta_title="Privacy Fences Near Busy Roads in Brandon, FL | {brand}",
                meta="A straight-talk Brandon guide to privacy fences for yards that back up to busy roads: what a fence does for view, headlights and noise, materials, height, gaps and where the line can go.",
                intro=["A lot of Brandon backyards face a road that never really quiets down. A solid privacy fence is the most common fix we're asked for, and it does a lot: it hides the cars, blocks headlights at night, and makes the yard feel like yours again. It does less for noise than people hope. Here's what to expect, and how to get the most out of the fence you build."],
                glance=["Great for view and headlights", "Modest help with noise", "Solid panels, no gaps", "Know where your line ends", "Plan for road grime and wind"],
                sections=[
                    ("What a privacy fence actually does", [
                        "A full-height solid fence takes the traffic out of view from the patio and the ground floor. It blocks headlight sweep across the yard and the windows at night, and it keeps people on the sidewalk or road shoulder from looking in. For most families, that's the main thing they wanted.",
                    ]),
                    ("The honest answer about noise", [
                        f'Highway sound walls are built to strict rules, and even they don\'t stop all traffic noise. The Federal Highway Administration says a wall starts to help once it\'s tall enough to break the line of sight between the road and the home, it has to be long with no openings, and gaps for driveways or streets ruin its effect ({_link(FHWA_NOISE, "FHWA")}).',
                        "A backyard fence is much shorter and thinner than a sound wall, and the road is usually open at the ends. So expect it to take the edge off, not to make the yard quiet. Anyone who tells you otherwise is selling something.",
                    ]),
                    ("Getting the most out of it", [
                        "Choose solid panels with no gaps between boards. Board-on-board wood or solid vinyl privacy panels work better than spaced pickets. Keep the bottom close to the ground, and run the fence the full length of the side facing the road, wrapping the corners where you can, so sound and light don't come around the ends.",
                        "Landscaping on your side helps soften the rest. Shrubs and plantings won't block much noise either, but together with the fence they make the yard feel more closed in and private.",
                    ]),
                    ("Where the fence can go", [
                        "The land along a road often includes a strip that belongs to the county or the road, not to you, even if you've been mowing it for years. Your survey shows where your lot ends. There may also be a utility easement along the back line. We check the survey and build on your side of the line.",
                        "On corner lots and near driveways, visibility rules can limit fence height so drivers can see each other. We check what your address needs, and give you the fence diagram for any permit you submit.",
                    ]),
                    ("Living with a fence on a busy road", [
                        "A solid fence facing a road catches wind, so posts and footings matter more here. Road dust and exhaust leave a film that shows most on white vinyl, so a darker color or wood stain can hide it better. A rinse with the hose a couple of times a year keeps any finish looking clean.",
                    ]),
                ],
                faqs=[
                    ("Will a privacy fence block road noise?", "Somewhat. A tall, solid fence with no gaps takes the edge off, but it won't make a yard next to a busy road quiet. It does block the view and headlights."),
                    ("Wood or vinyl for a road-facing fence?", "Both work. Solid vinyl panels have no gaps and need little upkeep; board-on-board wood also closes gaps and can be stained a darker color that hides road grime."),
                    ("Can I fence the strip between my yard and the road?", "Only if it's actually your property. That strip often belongs to the county. Your survey shows where your lot ends."),
                ],
                related=[R_PRIVACY, R_VINYL, R_WOOD],
            ),
        },
    ),
    "fence-guides/pasture-livestock-fence-basics": dict(
        kicker="Fence Guides", photo="horse-pasture-fence.webp",
        photo_alt="Black four-rail board fence in a green Florida pasture with a horse in the distance",
        blurb="Choosing a pasture fence for the animals you keep, and keeping them off the road.",
        sites={
            "dadecity": dict(
                name="Pasture and Livestock Fence Basics",
                tagline="Start with the animals and the road out front. The fence follows from there.",
                meta_title="Pasture &amp; Livestock Fence Basics in Dade City, FL | {brand}",
                meta="A Dade City guide to pasture and livestock fencing: Florida's statewide livestock law, matching wire and boards to cattle, horses and goats, corners and gates, and walking the line.",
                intro=["The country around Dade City still runs cattle, horses and goats, and plenty of newer owners are fencing their first few acres. A pasture fence has one main job: keep the animals where they belong. Here's what we think through on a property walk before recommending a fence."],
                glance=["Florida has a statewide livestock law", "The animals decide the fence", "Corners and gates carry the load", "Mind the road frontage first", "Walk the line after storms"],
                sections=[
                    ("Florida's livestock law", [
                        f'Florida has had a statewide livestock law since 1949, applying across the whole state ({_link(FL_588_12, "Fla. Stat. 588.12")}). An owner who intentionally, knowingly or negligently lets livestock run at large or stray onto public roads can be charged with a misdemeanor ({_link(FL_588_24, "Fla. Stat. 588.24")}).',
                        "In practice, that makes road frontage the most important fence on the property. If you're fencing in stages, start with the lines along the road and the driveway gate.",
                    ]),
                    ("Let the animals pick the fence", [
                        "Cattle lean and push, so they need tight wire and strong posts. Many owners use barbed wire or woven wire for cattle. Horses tend to run into or along a fence, so they do better with something they can see, like boards or a smooth, visible wire, and barbed wire isn't a good choice for them. Goats and sheep test every gap and climb, so woven wire with small openings is the usual answer.",
                        "If you keep more than one kind of animal, or might later, build for the hardest one to hold. Changing a whole fence line later costs far more than building it right once.",
                    ]),
                    ("Corners, braces and gates", [
                        "A wire fence is only as tight as its corners. Corner and end posts take the pull of every strand, so they're braced and set deeper than line posts. Gate posts carry the weight of the gate too. Most sagging pasture fences we see started with a corner or gate post that wasn't braced.",
                        "Put gates where you'll actually move animals and equipment, often in a corner rather than the middle of a long run, and make drive gates wide enough for your trailer and tractor.",
                    ]),
                    ("The land itself", [
                        "Rolling pasture, low wet spots and old fence rows all affect where posts go. Low ground stays soft in the rainy season, and old fence lines often hide buried wire and stumps. We walk the line with you before quoting so the plan fits the ground.",
                        "Many addresses with a Dade City mailing label are outside city limits in unincorporated Pasco County. We check what your address needs, and give you the fence diagram for any permit you submit.",
                    ]),
                    ("Keep an eye on it", [
                        "Walk the fence after big storms and when you move animals between pastures. Look for fallen limbs on the wire, posts starting to tip, slack strands and gaps under the bottom wire where the ground has washed out. Fixing a small gap today is easier than rounding up cattle on the road tomorrow.",
                    ]),
                ],
                faqs=[
                    ("Is barbed wire okay for horses?", "It's generally not recommended for horses. Boards or a smooth, visible wire are safer choices."),
                    ("What fence holds goats?", "Woven wire with small openings, kept tight and close to the ground. Goats test gaps and climb, so we avoid anything they can step up on."),
                    ("Can you fence part of the property now and the rest later?", "Yes. Start with the road frontage and main gate, and we'll plan corners and gate openings so the next phase ties in cleanly."),
                ],
                related=[R_SPLIT, R_GATES, R_REPAIR],
            ),
        },
    ),
    "fence-guides/pond-preserve-lot-fence": dict(
        kicker="Fence Guides", photo="pool-fence.webp",
        photo_alt="Black aluminum pool fence around a lit backyard pool at dusk",
        blurb="What to check before fencing a lot that backs up to water or a preserve.",
        sites={
            "wesleychapel": dict(
                name="Fencing a Pond or Preserve Lot",
                tagline="Check four things before the fence line is drawn: survey, easements, HOA and the ground.",
                meta_title="Fencing a Pond or Preserve Lot in Wesley Chapel | {brand}",
                meta="A Wesley Chapel checklist for fencing a pond or preserve lot: reading your survey, easements and common land, HOA rules for open fencing, wet ground, and keeping the view.",
                intro=["Lots that back up to a pond or a preserve are some of the most popular in Wesley Chapel. They also take the most planning to fence. The back line may not be where you think it is, someone else may own or maintain the land behind it, and your HOA probably has rules for that side of the yard. Here's the order we work through it."],
                glance=["Start with your survey", "Find any easements on the back line", "Check HOA rules for water-facing lots", "Plan for wet and soft ground", "Open fencing keeps the view"],
                sections=[
                    ("Step 1: Read the survey", [
                        "Your property survey from closing shows where your lot actually ends. On pond lots, the line is often well short of the water, and the land between your yard and the pond belongs to someone else, such as the HOA or a Community Development District. Don't assume the mowed grass is yours.",
                        "If you can't find your survey, check your closing papers or ask your title company. We use it to lay out the fence before anything is ordered.",
                    ]),
                    ("Step 2: Look for easements", [
                        "Surveys and plats often show drainage, maintenance or conservation easements along the back of pond and preserve lots. An easement can limit what you build there, or give someone else the right to reach the pond with equipment. What's allowed depends on the wording of that easement and your community's rules.",
                        "When an easement crosses the back of the lot, the usual answer is to keep the fence on your side of it. We mark it on the plan so everyone, including your HOA, can see where the fence stops.",
                    ]),
                    ("Step 3: Check the HOA rules", [
                        "Many Wesley Chapel associations want open fencing on lots that face water or preserve, so neighbors keep their view across the pond. Solid privacy fencing may be limited to side lines between homes. Get your community's fence guidelines before choosing a style, and expect to submit a drawing for approval.",
                        "Our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> covers what to include. We prepare the drawing and product details for you.",
                    ]),
                    ("Step 4: Plan for the ground", [
                        "The ground near a pond can be soft, wet or sloped, and it changes with the rainy season. Posts there may need deeper holes, and the fence may need to step down the bank rather than follow every dip. We look at the slope and soil on the site visit and plan the posts for them.",
                        "Leave room between the fence and the bank to mow and trim, and keep irrigation from soaking the base of the fence every day.",
                    ]),
                    ("Keeping the view, and the yard closed", [
                        "Open aluminum is the usual choice for water-facing lines: it keeps the view, doesn't rot, and holds up to sprinklers and humidity. If you have a small dog, <a href=\"puppy-picket-fence.html\">puppy picket</a> panels close the gaps near the ground without changing the look much. If the fence is part of a pool barrier, it also has to meet Florida's pool barrier law, and we build the gates to match.",
                        "Even with a fence, keep an eye on pets and kids near the water's edge.",
                    ]),
                ],
                faqs=[
                    ("Can I fence all the way to the water?", "Usually not. The land near the pond is often owned by the HOA or a CDD, or covered by an easement. Your survey and community rules decide where the fence can go."),
                    ("Do pond lots have to use aluminum?", "Many associations require open fencing on water-facing lots, and aluminum is the usual choice. Check your guidelines; we confirm before ordering."),
                    ("Who submits the permit?", "You do, as the property owner. Wesley Chapel is in unincorporated Pasco County, so any permit goes to the county. We check what your address needs, and give you the fence diagram for any permit you submit."),
                ],
                related=[R_ALUMINUM, R_HOA_GUIDE, R_DOG],
            ),
        },
    ),
    "fence-guides/backyard-to-acreage-fence-plan": dict(
        kicker="Fence Guides", photo="horse-pasture-fence.webp",
        photo_alt="Black four-rail board fence in a green Florida pasture with a horse in the distance",
        blurb="How to plan one fence layout for the yard near the house and the land beyond it.",
        sites={
            "valrico": dict(
                name="Planning a Fence from Backyard to Acreage",
                tagline="One property, several jobs for the fence. Plan them all together.",
                meta_title="Planning a Fence from Backyard to Acreage in Valrico | {brand}",
                meta="How Valrico-area owners plan fencing for a lot that's part yard and part acreage: dividing the property into zones, choosing materials for each, gates between them, and doing it in phases.",
                intro=["Plenty of Valrico-area properties are two places in one: a patio, pool and lawn near the house, then open ground, pasture or woods toward the back. Fencing each part on its own, years apart, often leaves odd gaps, mismatched gates and a tractor that can't get through. Planning the whole property at once, even if you build it in stages, avoids that."],
                glance=["Divide the property into zones", "Match each zone to its fence", "Plan gates between zones", "Find the true property corners", "Build in phases if you need to"],
                sections=[
                    ("Sketch the zones first", [
                        "Walk the property and sketch what happens where. Near the house you might have a pool, a dog yard and a place where you want privacy from the neighbors. Farther out there may be pasture for animals, a garden, a storage area for a trailer or equipment, and a back line along woods or a road.",
                        "Each of those areas asks something different of the fence. Writing them down first keeps you from paying for privacy where you only need a boundary, or putting light wire where an animal will lean on it.",
                    ]),
                    ("Match the fence to each zone", [
                        f'Close to the house, privacy fencing in vinyl or wood, and aluminum around a pool, are the usual choices. A pool fence has its own legal requirements under Florida law ({_link(POOL_LAW, "Fla. Stat. 515.29")}). Farther out, wire field fence, split rail or board fence suits pasture and open ground at a lower cost per foot.',
                        "Where the yard fence meets the field fence, plan a clean transition: a strong post where the two styles join, and heights that make sense side by side.",
                    ]),
                    ("Gates hold the plan together", [
                        "Think about everything that has to move between zones: the mower, a truck and trailer, a tractor, animals, and you with a wheelbarrow. Put drive gates where the vehicle paths already run, and make them wide enough for the biggest thing that will use them. A walk gate near the house saves opening the big gate every time.",
                    ]),
                    ("Find the real property lines", [
                        "On larger lots, the property line isn't always where the old fence or the tree line sits. Look for the corner markers from your survey, and if they can't be found, have a surveyor re-stake them before a long fence goes in. It's much cheaper than moving a fence later.",
                        "Brush and small trees along the line usually need clearing before posts go in. We can remove some of it, and any charge for that is on your quote. Heavy clearing may need a professional clearing company. We'll tell you what the fence line needs during the property walk.",
                    ]),
                    ("Build it in phases if you need to", [
                        "You don't have to build everything at once. A common approach is to do the pool barrier and the yard first, then the pasture or back line later. Laying out the full plan now means the first phase leaves the right gate openings and corner posts for the next.",
                        "Depending on the property, there may be an HOA, deed restrictions or neither. We check what your address needs, and give you the fence diagram for any permit you submit.",
                    ]),
                ],
                faqs=[
                    ("Can you quote the yard and the acreage together?", "Yes. We walk the whole property and send one written quote that breaks out each section, so you can build it all at once or in phases."),
                    ("What's the most affordable fence for a few acres?", "Wire field fence usually costs the least per foot for long runs. Board and split rail cost more but look more finished near the road or house."),
                    ("Do I need a survey for a long back-line fence?", "Yes. We need a copy of your property survey to confirm the property lines. If the corner markers can't be found, a surveyor can re-stake them before we build."),
                ],
                related=[R_SPLIT, R_GATES, R_PRIVACY],
            ),
        },
    ),
    "fence-guides/leaning-fence-posts": dict(
        kicker="Fence Guides", photo="hurricane-fence-repair.webp",
        photo_alt="White vinyl privacy fence with lattice top along a Florida side yard",
        blurb="Why fence posts lean in sandy ground, and when a fix makes sense.",
        sites={
            "springhill": dict(
                name="Why Fence Posts Lean, and What to Do About It",
                tagline="A leaning post is telling you something. Here's how to read it.",
                meta_title="Leaning Fence Posts in Spring Hill, FL | {brand}",
                meta="Why fence posts lean in Spring Hill's sandy soil, how to tell a loose footing from a rotted post, when a repair works, and when the whole fence is due for replacement.",
                intro=["Drive down almost any older street in Spring Hill and you'll see it: a fence that's started to tip, a section bowed out toward the neighbor, a gate that no longer meets its latch. A leaning post is one of the most common calls we get here. Sometimes it's a simple fix. Sometimes it's the first sign the whole fence is wearing out."],
                glance=["Find out why it's leaning first", "Sand shifts when water moves it", "Rot starts right at the ground line", "Gates and wind add extra load", "One post is a repair; many is a pattern"],
                sections=[
                    ("Sandy ground gives posts less to hold onto", [
                        "Much of Spring Hill sits on sandy soil. Sand drains fast, which is good for wood, but it doesn't grip a post the way heavier soil does. A post set too shallow, or with too little concrete around it, can start to rock after a few years of wind and rain. Heavy summer storms can also wash sand out from around the base, especially where a downspout or a low spot sends water along the fence.",
                    ]),
                    ("Rot at the ground line", [
                        "On wood fences, the weak spot is usually right at the ground, where the post stays damp and air can't dry it. Push gently on the post near the bottom. If the wood is soft or crumbles, the post has rotted, and no amount of straightening will fix it. It has to be replaced.",
                        "Sprinklers that hit the bottom of the fence every morning speed this up. Turning the heads away is one of the easiest things you can do for a wood fence.",
                    ]),
                    ("Gates and wind put extra strain on posts", [
                        "A gate hangs its whole weight from one post, so gate posts lean before line posts do. A solid privacy fence also catches wind like a sail, and in a strong storm that force goes straight into the posts. A fence that's leaned in one direction along its whole length after a storm usually points to wind and footings, not just one bad post.",
                    ]),
                    ("Repair or replace?", [
                        "If one or two posts are leaning and the rest of the fence is sound, resetting or replacing those posts is usually worth it. We dig out the old footing, set a new post properly, and tie the panels back in. If the gate post is the problem, fixing it often fixes the dragging gate too.",
                        "If posts are leaning all along the line, the boards are gray and loose, or it's an older chain link fence that's rusted, repairs tend to chase one problem after another. At that point, replacing the fence is usually the better money. We take down the old one, haul it away and build the new one on posts set for the ground they're in.",
                    ]),
                    ("What you can do now", [
                        "Don't push a leaning fence back upright and wedge it with bricks or wood. It can hide the problem and make the post harder to fix. Fill any washed-out spots at the base with soil, keep water moving away from the fence, and take a photo so you can see if it gets worse. Then give us a call, and we'll tell you honestly whether it needs a repair or a replacement.",
                    ]),
                ],
                faqs=[
                    ("Can one leaning post be fixed without replacing the fence?", "Usually, yes. If the rest of the fence is in good shape, we reset or replace the post and reattach the fence."),
                    ("Why is my gate post leaning but not the others?", "Gate posts carry the gate's weight and the strain of every swing. They need a bigger footing than line posts, and older fences often didn't get one."),
                    ("Do you fix fences you didn't install?", "Yes. We repair most fence types in Spring Hill, no matter who built them."),
                ],
                related=[R_REPAIR, R_REPLACE, R_CARE],
            ),
        },
    ),
    "fence-guides/matching-fence-to-home": dict(
        kicker="Fence Guides", photo="pool-fence.webp",
        photo_alt="Black aluminum pool fence around a lit backyard pool at dusk",
        blurb="Choosing a style, color and hardware that look right with the house.",
        sites={
            "fishhawk": dict(
                name="Matching Your Fence to Your Home",
                tagline="The best fence looks like it came with the house. Here's how to get there, and get it approved.",
                meta_title="Matching a Fence to Your Home in FishHawk | {brand}",
                meta="How FishHawk and Lithia homeowners choose a fence style, color and hardware that suit the house, the pond view and the neighbors, and how that ties into association review.",
                intro=["In FishHawk, a fence is something people see every day: from the street, from the pond, from the neighbor's lanai. The houses are carefully designed, and a fence that ignores the design stands out. A fence that matches the house looks like it belongs there. Here's how we think through style, color and hardware before anything goes to the association."],
                glance=["Start with the house, not the catalog", "Compare colors in daylight, outdoors", "Use open fencing where the view matters", "Details: caps, hinges and latches", "Plan the corners where fences meet"],
                sections=[
                    ("Start with the house", [
                        "Look at the house before you look at fence samples. Notice its strongest lines: the roof, window trim, columns and paver edges. A simple, straight-topped fence usually suits a clean, modern exterior. Homes with more detail, such as arched windows or decorative columns, can carry a little more detail in the fence, like a decorative top or finial caps. When in doubt, simpler looks better longer.",
                    ]),
                    ("Color is judged outdoors", [
                        "Fence colors look different on a showroom sample than they do next to stucco in afternoon sun. Hold samples against the house wall, the trim and the pavers, outside, at different times of day. Black and bronze aluminum tend to recede into landscaping. White and tan vinyl stand out more, so make sure they match the trim rather than fighting it.",
                        "Your association may have an approved color list. We check it first and only show you colors that can be approved.",
                    ]),
                    ("Pond and preserve lots", [
                        "If your yard backs up to a pond or preserve, the view is part of what you paid for. Open aluminum or steel picket fencing keeps it, while still enclosing a pool or a dog. Solid privacy fencing is usually saved for side yards between homes, where it makes more sense. On a sloping bank, a stepped or racked fence keeps the top line clean instead of following every dip in the ground.",
                    ]),
                    ("The details you see up close", [
                        "Gate hardware is what you touch every day, so choose hinges and latches that work smoothly and match the fence color. Post caps should be consistent along the whole run. The finished side of the fence faces out toward the street and neighbors. Small things like straight gaps, matching screws and a level top line are what make a fence look custom.",
                    ]),
                    ("Where fences meet", [
                        "Many FishHawk yards already have a neighbor's fence on one or two sides. Plan how the new fence meets it: matching heights where they join, a clean end post rather than a gap, and a color that doesn't clash where the two fences sit side by side. Talking to the neighbor first helps.",
                    ]),
                    ("Then the association", [
                        "Once you've picked a style, color and layout, the association's architectural review usually has to approve it before installation. We put together the drawing and product details for the application, and our <a href=\"hoa-fence-approval-guide.html\">approval guide</a> explains what's usually included. You get an install date in writing once the approval is in hand.",
                    ]),
                ],
                faqs=[
                    ("Which fence color goes best with a stucco home?", "It depends on the stucco and trim. Black and bronze tend to blend into landscaping; white and tan stand out more. We check samples against your house outdoors and against your association's approved colors."),
                    ("Can my fence match my neighbor's?", "Often, yes, if the association allows it. Matching the height and color where two fences meet looks cleaner."),
                    ("Who submits the association application?", "You do, as the owner. We prepare the drawing and product details your association asks for, and schedule the install after approval."),
                ],
                related=[R_ALUMINUM, R_VINYL, R_HOA_GUIDE],
            ),
        },
    ),
    "fence-guides/farm-ranch-gates": dict(
        kicker="Fence Guides", photo="horse-pasture-fence.webp",
        photo_alt="Black four-rail board fence in a green Florida pasture with a horse in the distance",
        blurb="How to size, place and hang a farm gate so it still swings right years from now.",
        sites={
            "plantcity": dict(
                name="Farm and Ranch Gates That Hold Up",
                tagline="A farm gate gets more use than any other part of the fence. Build it for that.",
                meta_title="Farm &amp; Ranch Gates in Plant City, FL | {brand}",
                meta="A Plant City guide to farm and ranch gates: sizing for trucks and equipment, where to put them, bracing the hinge post, latches, and keeping a long gate from sagging.",
                intro=["On a farm or a few acres around Plant City, the fence line mostly just stands there. The gate is what gets worked: opened from the truck seat, pushed by cattle, left swinging in the wind and dragged through sand. When a farm fence gives trouble, it's usually the gate or the post it hangs on. Here's how we plan one so it keeps closing square."],
                glance=["Measure your widest equipment", "Put gates where you actually drive", "Brace the hinge post, every time", "Pick a latch you can work from the truck", "Keep the bottom clear of the ground"],
                sections=[
                    ("Size it for the biggest thing coming through", [
                        "Measure the widest piece of equipment that will use the gate: the tractor with its implement, the hay trailer, or the cattle trailer behind the truck. Then add room to spare, because nobody pulls a trailer through a gate dead center every time. A gate that's just wide enough gets clipped, and a clipped gate starts to sag.",
                        "Where people and animals also walk through, a separate walk gate next to the drive gate saves opening the big one for every trip.",
                    ]),
                    ("Put it where the traffic already goes", [
                        "Look at the ruts. Trucks and tractors already have a path, and a gate set to one side of it means a tight turn every day. Set drive gates back from the road far enough that a truck and trailer can pull completely off the pavement before anyone gets out to open it.",
                        "For stock, a gate in a corner of the pasture is easier to work than one in the middle of a long run, because animals drift along the fence toward it rather than piling up.",
                    ]),
                    ("The hinge post carries the load", [
                        f'A long gate hangs its whole weight off one post and pulls on it every time it swings. On wire and pasture fences, the usual fix is an H-brace: a second post set in line with a horizontal brace and a tensioned diagonal wire, so the two posts share the load ({_link(NRCS_HBRACE, "USDA NRCS")}). A single post on its own, however deep, tends to lean over time.',
                        "On board, vinyl or ornamental fences, the gate post gets a heavier size and more concrete than the line posts. Either way, this is the part of the job we don't cut corners on.",
                    ]),
                    ("Latches, chains and hinges", [
                        "Pick a latch you can work from where you'll be standing. A chain with a slot is simple and cattle have a hard time working it loose. Spring latches and two-way latches are quicker for gates you open many times a day. Horses and goats learn to work some latches, so ask about one they can't figure out.",
                        "Adjustable hinges let you take out small amounts of sag later without rehanging the gate. Leave enough clearance at the bottom that the gate doesn't drag across sand or grass as it opens.",
                    ]),
                    ("Keep it working", [
                        "Walk out to the gates after heavy rain. Look for a hinge post that has started to tip, a gap opening at the latch, or a bottom corner starting to drag. Catching those early is a hinge adjustment. Waiting turns it into a new post.",
                        "Inside Plant City limits, permits go through the city; outside, through Hillsborough County. We check what your address needs, and give you the fence diagram for any permit you submit.",
                    ]),
                ],
                faqs=[
                    ("How wide should a farm gate be?", "Wide enough for your widest equipment plus room to spare. Measure the tractor and implement or the trailer, and tell us what will use it."),
                    ("Why does my farm gate keep sagging?", "Usually the hinge post is leaning, not the gate itself. A braced hinge post and adjustable hinges fix most sagging gates."),
                    ("Can you add a gate to an existing pasture fence?", "Yes. We cut it in, set and brace new gate posts, and tie the fence back in tight on both sides."),
                ],
                related=[R_GATES, R_SPLIT, R_DRIVEWAY],
            ),
        },
    ),
    "fence-guides/fences-55-plus-communities": dict(
        kicker="Fence Guides", photo="dog-fence.webp",
        photo_alt="Black aluminum puppy-picket fence along a green lawn",
        blurb="Checking the rules and choosing a fence that's easy to live with.",
        sites={
            "zephyrhills": dict(
                name="Fences in 55+ and Manufactured-Home Communities",
                tagline="Find out what your community allows, then choose a fence that's easy to live with.",
                meta_title="Fences in 55+ &amp; Manufactured-Home Communities | Zephyrhills | {brand}",
                meta="A Zephyrhills guide to fences in 55+ and manufactured-home communities: finding the park or association rules, owned vs. leased lots, and fence details that make daily life easier.",
                intro=["Zephyrhills has a lot of 55+ neighborhoods and manufactured-home communities, and they don't all play by the same rules. Some allow a small fenced yard behind the home, some allow only certain styles, and some don't allow fences at all. Before you pick a style, find out which rules apply to your lot. Then build something that's easy to use every day."],
                glance=["Find the rules first, in writing", "Know whether you own or lease the lot", "Small pet yards are a common request", "Choose easy latches and wide gates", "Away part of the year? We plan around it"],
                sections=[
                    ("Own or lease? It changes whose rules apply", [
                        f'If you own your home but lease the lot it sits on, in a park with ten or more lots offered for rent, Florida treats that as a mobile home park tenancy under Chapter 723 ({_link(FL_723_002, "Fla. Stat. 723.002")}). The park\'s rules and regulations have to be posted in the recreation hall or another conspicuous place in the park ({_link(FL_723_035, "Fla. Stat. 723.035")}), so that\'s the first place to look.',
                        "If you own the land too, as in many 55+ subdivisions, the association's covenants and architectural rules usually decide what's allowed. Either way, get the fence rules in writing before we draw anything.",
                    ]),
                    ("What to ask the office or board", [
                        "Ask whether fences are allowed on your lot, and where: behind the home only, along the side, or not at all. Ask about height limits, approved materials and colors, and how far a fence must stay from the street, the neighbor's home and any utility access. Some communities also want to know who will do the work and see proof of insurance.",
                        "If a written approval is required, we provide the drawing and product details they ask for. Our <a href=\"hoa-fence-approval-guide.html\">approval guide</a> walks through a typical request.",
                    ]),
                    ("The small pet yard", [
                        "The most common fence we're asked about in these communities is a small yard off the back door, so a dog can go out without a leash. A short run of aluminum or vinyl with a gate, sized to the space the rules allow, usually does it. For small dogs, <a href=\"puppy-picket-fence.html\">puppy picket</a> panels close the gaps near the ground.",
                    ]),
                    ("Details that make daily life easier", [
                        "Choose a latch you can open easily with one hand, at a comfortable height, and a gate wide enough for a walker, a wheelchair or a garden cart if you'll need it. A gate that closes on its own keeps a pet from slipping out when your hands are full. Pool gates are different and must meet Florida's pool barrier rules, so tell us if a pool is involved.",
                        "Vinyl and aluminum skip the painting and staining that wood needs, which is one less chore. Keep the area along the fence easy to mow and trim, and leave room for anyone who needs to reach meters or utility connections.",
                    ]),
                    ("Away part of the year?", [
                        "Many Zephyrhills residents spend summers up north. Tell us your dates. We can plan the visit and your approval paperwork while you're here, and keep you updated with photos if the install happens after you leave. You get an install date in writing, and if weather moves it, we call you and give you as much notice as we can.",
                    ]),
                ],
                faqs=[
                    ("Can I put a fence around a manufactured home?", "It depends on your community's rules. Many allow a small fenced area, some limit styles and heights, and some don't allow fences. Ask the office for the written rules first."),
                    ("I lease my lot. Who approves a fence?", "The park's rules apply. Ask the park office, and get any approval in writing before work starts."),
                    ("Who submits the permit?", "You do, as the property owner. Depending on your address, it goes to the City of Zephyrhills or Pasco County. We check what your address needs, and give you the fence diagram for any permit you submit."),
                ],
                related=[R_DOG, R_ALUMINUM, R_HOA_GUIDE],
            ),
        },
    ),
    "fence-guides/replacing-builder-fence": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="What happens when the fence that came with the house is torn out and rebuilt.",
        sites={
            "riverview": dict(
                name="Replacing a Builder Fence: What to Expect",
                tagline="The fence that came with the house did its job. Here's how the swap to a new one works.",
                meta_title="Replacing a Builder Fence in Riverview, FL | {brand}",
                meta="What Riverview homeowners can expect when replacing the fence that came with the house: signs it's time, HOA approval, neighbors, tear-out and haul-away, and install day.",
                intro=["A lot of Riverview homes were built in the last twenty years, and many still have the fence the builder or first owner put up. That fence was usually chosen to finish the lot quickly, not to last as long as the house. When it starts leaning, rotting or rattling in the wind, the answer is usually not another repair. It's tearing it out and building a new one, and that's a big part of the work we do in Riverview."],
                glance=["Know when repair stops making sense", "Get HOA approval before anything comes down", "Talk to neighbors on shared lines", "Tear-out and haul-away are part of the job", "Plan for dogs and pools on install day"],
                sections=[
                    ("Signs it's time to replace, not repair", [
                        "One broken board is a repair. A fence where several posts lean, rot shows at the ground line, or panels flex when you push them is near the end of its life. Fixing one section at a time tends to cost more over a few years than replacing the whole run once, and the patched fence never quite looks right.",
                        "If you're not sure, ask us to look at it. We'll tell you honestly whether a repair buys you real time or just puts off a replacement.",
                    ]),
                    ("Start with your HOA", [
                        "Most Riverview neighborhoods have an association, and many have their own rules for fence style, color, height and where a fence can sit on the lot. Pond lots and corner lots often have extra limits. A replacement usually needs approval just like a first fence, even if you're swapping like for like.",
                        "We give you the layout and product details your HOA asks for, and our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> walks through what to send. Nothing comes down until the approval is in hand.",
                    ]),
                    ("Shared fences and the neighbors", [
                        "Builder fences often run along the line between two yards, so your neighbor has been looking at the same fence for years. Let them know before the work starts. Some neighbors want to share the cost, and most just want to know when their side of the yard will be open.",
                        "If anyone is unsure where the property line is, your survey from closing is the place to start. We build to the layout you approve.",
                    ]),
                    ("Tear-out and haul-away", [
                        "Removing the old fence is part of the job, not something you have to arrange. We pull the panels and posts, break out the old concrete footings, and haul all of it away. Old footings are often in the way of the new post spacing, so they come out rather than being left in the ground.",
                        "Your proposal lists removal as its own line, so you can see what it costs. Once the old fence is gone, the new posts go in on the layout your HOA approved.",
                    ]),
                    ("Install day, dogs and pools", [
                        "You get an install date in writing. If weather moves it, we call you and give you as much notice as we can. Between tear-out and the new fence being finished, part of the yard will be open, so plan ahead if you have a dog that can't be left loose outside.",
                        "If the fence is part of your pool barrier, tell us up front. We plan the order of the work around it, and the finished gate has to close and latch on its own. Our <a href=\"pool-fence-inspection-florida.html\">pool inspection guide</a> covers what an inspector checks.",
                    ]),
                    ("Picking the new fence", [
                        "This is the chance to choose a fence for how you use the yard now: more privacy, a better gate for the mower or trailer, or a material with less upkeep. Vinyl and aluminum skip the staining that wood needs, and a well-built wood fence is still a good choice where the HOA prefers it. Whatever you pick, we'll show you samples that match your HOA's list.",
                    ]),
                ],
                faqs=[
                    ("Do I have to remove the old fence myself?", "No. Tear-out and haul-away are part of the job, and the cost is listed on your proposal."),
                    ("Does a like-for-like replacement need HOA approval?", "Usually, yes. Most associations want to see any fence work, even a swap. Check your rules, and we'll give you the fence diagram and product details they ask for."),
                    ("Will you need a permit?", "Most Riverview homes are in unincorporated Hillsborough County. We check what your address needs. If it takes a permit, you submit it as the owner, with the fence diagram we give you."),
                ],
                related=[R_REPLACE, R_HOA_GUIDE, R_VINYL],
            ),
        },
    ),
    "fence-guides/fence-near-oak-trees": dict(
        kicker="Fence Guides", photo="fence-gates.webp",
        photo_alt="Wood fence and gate along a Florida backyard",
        blurb="How to replace a tired fence without hurting the big trees around it.",
        sites={
            "templeterrace": dict(
                name="Replacing a Fence Around Old Oaks and Roots",
                tagline="A new fence can refresh the whole yard. The trees just need a little planning.",
                meta_title="Replacing a Fence Near Oak Trees in Temple Terrace | {brand}",
                meta="How Temple Terrace homeowners can replace an old fence near large oaks: why fences fail near trees, protecting roots, moving post spots, and the city's tree permit rules.",
                intro=["Temple Terrace is known for its tree canopy, and many yards here have oaks that are older than the houses. Those trees are a big part of why the neighborhoods look the way they do. They are also hard on fences. If yours is leaning, heaved or stained green, a new fence can bring the look of the yard back, as long as it's built with the trees in mind."],
                glance=["Roots and shade are hard on old fences", "Avoid cutting large roots", "Move a post instead of fighting a root", "Plan for falling limbs", "Check city tree rules before trimming"],
                sections=[
                    ("Why fences near big trees wear out", [
                        "As roots grow, they push posts out of line and lift sections of fence. Deep shade keeps wood damp, so boards grow mildew and rot faster than they would in the sun. Fallen limbs crack pickets and bend rails. Sometimes the tree has grown right into the old fence line.",
                        "None of that means you can't have a good fence under an oak. It means the new one should be laid out differently from the one that failed.",
                    ]),
                    ("Treat the roots as part of the tree", [
                        f'Big structural roots hold the tree up. Oregon State University Extension notes that roots over about four inches across are likely to be structural, and cutting them can affect the tree\'s stability ({_link(OSU_ROOTS, "OSU Extension")}). A common rule of thumb protects a zone around the trunk of one foot for every inch of trunk diameter ({_link(FC_CRZ, "City of Fort Collins Forestry")}).',
                        "That doesn't mean no fence can go near the tree. It means we dig post holes carefully near the trunk, and when we hit a large root, we shift the post rather than cut through it.",
                    ]),
                    ("Laying out the new fence", [
                        "Fence panels and rails can span a little farther or a little shorter than standard, so there's usually room to move a post a foot or so to miss a root. Where a trunk sits on the line, the fence can jog around it with room to grow, rather than being built tight against the bark.",
                        "Taking out the old fence is part of the job. We pull the old posts and footings, but where a footing is wrapped in roots, it can be gentler on the tree to cut the post off at the ground and set the new one beside it.",
                    ]),
                    ("Choosing a material for a shady yard", [
                        "Vinyl and aluminum don't rot, so they hold up well in damp shade and only need an occasional wash. If you prefer wood, plan to clean and seal it more often than a fence in full sun, and keep sprinklers from spraying the bottom boards. Under heavy limbs, a fence with panels that are easy to replace one at a time saves trouble after a storm.",
                    ]),
                    ("Temple Terrace tree rules", [
                        f'The City of Temple Terrace requires permits to prune large limbs and to remove protected and grand trees. On residential land, a protected tree generally means a protected species over ten inches in diameter at chest height, and a grand tree is 24 inches or more. The city\'s definition of removing a tree includes damaging it ({_link(TT_TREES, "City of Temple Terrace")}).',
                        "The City Arborist offers free inspections before tree work. If your fence plan involves trimming limbs or taking out a tree, ask the city first. We plan the fence so it works around the trees you keep.",
                    ]),
                ],
                faqs=[
                    ("Can you build a fence right up against a tree?", "We don't recommend it. A fence tight against the trunk gets pushed as the tree grows. We leave space and jog the fence around it."),
                    ("What if a root is right where a post needs to go?", "We move the post. Panels and rails can be adjusted a little, so we rarely need to cut a large root."),
                    ("Do I need a permit to trim a tree over my fence line?", "The city requires permits for pruning large limbs and removing protected trees. Ask the City Arborist for a free inspection before any tree work."),
                ],
                related=[R_REPLACE, R_VINYL, R_ALUMINUM],
            ),
        },
    ),
    "fence-guides/choosing-commercial-fence": dict(
        kicker="Fence Guides", photo="commercial-fence.webp",
        photo_alt="Black chain link fence and rolling gate around a Florida warehouse lot",
        blurb="What to decide before you request a commercial fence bid.",
        sites={
            "northtampa": dict(
                name="Choosing a Commercial Fence",
                tagline="Start with what the fence has to do, then pick the material.",
                meta_title="How to Choose a Commercial Fence in North Tampa | {brand}",
                meta="How North Tampa property owners and managers choose a commercial fence: security level, traffic flow, materials, gates and what to include in a bid.",
                intro=["Most commercial fence decisions start with the wrong question. Before you compare materials, write down what the fence has to do: stop theft, direct traffic, hide equipment, or just mark a property line. That one sentence narrows your options quickly and gets you better bids."],
                glance=["Define the job before the material", "Plan gates around daily traffic", "Chain link, steel, aluminum or vinyl", "Automatic gates are an add-on", "Get bids on the same scope"],
                sections=[
                    ("Match the fence to the risk", [
                        "A storage yard with equipment outdoors needs something different from a medical office that wants a clean edge along the parking lot. Security fences are about delay and visibility: height, strong posts, and little to grab or climb. Screening fences are about what people can see. Boundary fences mostly need to look right and last.",
                        "Be honest about which one you need. Paying for high security on a site that only needs screening wastes budget, and a decorative fence around a yard full of copper won't do much.",
                    ]),
                    ("North Tampa sites we think about differently", [
                        "North Tampa mixes warehouses and contractor yards with apartment communities, offices and shops, often close together. A fence behind a shopping strip may back up to homes, so the look from the neighbor's side matters. Sites with ponds or retention areas also need the fence line planned around the water and any drainage easement.",
                        "Trucks are the other local issue. If delivery vehicles or trailers use the lot, we walk the turning path before anything is drawn, because a gate in the wrong spot gets hit.",
                    ]),
                    ("The main materials", [
                        "<strong>Chain link</strong> is the workhorse: affordable, strong and easy to repair, with optional privacy slats. <strong>Ornamental steel or aluminum</strong> looks better from the street and suits offices, retail and community entrances. <strong>Vinyl</strong> gives you full screening with little upkeep, which is useful around dumpsters and equipment.",
                    ]),
                    ("Gates decide how the site works", [
                        "Count who comes through every day and how. A slide gate needs clear space along the fence line, and a swing gate needs room to open. If you want an automatic gate, plan power and access control from the start and make sure the operator meets UL 325, the safety standard for gate operators.",
                    ]),
                    ("Getting bids you can compare", [
                        "Give every contractor the same scope: a site plan, fence height, material, gate count and sizes, and any requirements from your landlord, association or the city. Ask each one to confirm permits, removal of the old fence, and a certificate of insurance. Bids on different scopes aren't comparable, whatever the price.",
                    ]),
                ],
                faqs=[
                    ("What's the most affordable commercial fence?", "Chain link usually costs the least per foot and holds up well. Privacy slats add screening for a modest extra cost."),
                    ("Can you work around our business hours?", "Tell us your hours and busy periods up front. We'll plan the phases so that access stays open where it needs to."),
                    ("Can you add an automatic gate later?", "Yes, if the gate and posts are built for it. Tell us at the start so we can plan for power and a gate that suits an operator."),
                ],
                related=[R_COMMERCIAL, R_SECURITY, R_INDUSTRIAL],
            ),
            "westchase": dict(
                name="Choosing a Commercial Fence",
                tagline="A short guide for property managers, business owners and boards.",
                meta_title="Choosing a Commercial Fence in Westchase | {brand}",
                meta="A Westchase guide to choosing a commercial fence for offices, retail and community properties: appearance, screening, gates and how to scope a bid.",
                intro=["If you manage an office park, a retail center or a community amenity around Westchase, a fence is usually part of how the property looks as much as how it's protected. Here's how we'd approach the decision if we were in your seat."],
                glance=["Appearance often comes first", "Screen dumpsters and equipment", "Keep sight lines at driveways", "Check owner and association rules", "Write one scope for all bidders"],
                sections=[
                    ("Decide who the fence is for", [
                        "Customers, tenants, neighbors and residents all see a commercial fence differently. Along a storefront or a clubhouse entrance, the fence is part of the first impression, so finish and proportion matter. Behind the building, the job may just be to keep people out of a service area and keep carts and dumpsters out of view.",
                        "Many properties need both, and there's no reason to use one fence for the whole site. Using nicer fencing where people look and simpler fencing where they don't is a sensible way to spend the budget.",
                    ]),
                    ("Well-kept properties, shared rules", [
                        "Around Westchase, commercial sites often sit next to established neighborhoods, and many answer to a landlord, an owners' association or a management company. Before picking a style, get any written requirements for color, height and placement. It's much cheaper to learn them before the drawing than after the install.",
                    ]),
                    ("Style choices that age well", [
                        "Black ornamental aluminum or steel is the safe choice for visible frontage: it looks clean and doesn't compete with the building. White or tan vinyl gives solid screening around utility areas and needs only occasional washing. Coated chain link is practical for back-of-house areas and sport courts.",
                    ]),
                    ("Don't forget gates and sight lines", [
                        "Delivery drivers, trash trucks, maintenance crews and emergency access all need a way through. List them before you choose gate locations. Near driveways, keep fencing and landscaping from blocking a driver's view of the sidewalk or street. Your site plan and local rules determine exactly what's allowed, so we check that for your address.",
                    ]),
                    ("Scope it once, then bid it", [
                        "Write one scope and send it to everyone: the footage, height, finish, gates, old-fence removal, and working hours. If tenants are open during the work, say so. Ask for a certificate of insurance and a clear warranty. Then you're comparing prices, not guesses.",
                    ]),
                ],
                faqs=[
                    ("Do you work with property managers and associations?", "Yes. Send us the site plan and any written requirements, and we'll write the proposal so it's easy to take to an owner or board."),
                    ("What fence works best around a dumpster?", "Solid vinyl or a similar screening panel with a sturdy gate is the usual answer. Our dumpster enclosures page has more detail."),
                    ("Can a fence be installed while we're open?", "Usually. We plan the work in sections and keep entrances open. Tell us your busiest days and any tenant needs."),
                ],
                related=[R_COMMERCIAL, R_HOA, R_DUMPSTER],
            ),
        },
    ),

    "fence-guides/dog-fence-problems": dict(
        kicker="Fence Guides", photo="dog-fence.webp",
        photo_alt="Black aluminum puppy-picket fence along a green lawn",
        blurb="Why dogs get out, and the fence fix for each kind of escape.",
        sites={
            "starkey": dict(
                name="Why Dogs Escape, and How to Fix It",
                tagline="Diggers, jumpers and squeezers each need a different fix.",
                meta_title="Dog Fence Problems and Fixes in Starkey Ranch | {brand}",
                meta="Why dogs get out of fenced yards in Starkey Ranch and Odessa, and the fence fix for digging, jumping, squeezing through gaps and slipping past gates.",
                intro=["If your dog keeps getting out, the fence is telling you how. Look at where and how the escape happens, because the right fix for a digger does nothing for a jumper. Here are the most common problems we see, and what we'd do about each one."],
                glance=["Find the escape route first", "Dig guards stop tunneling", "Height and footholds stop jumpers", "Close-set pickets stop squeezers", "Gates are the most common weak spot"],
                sections=[
                    ("The digger", [
                        "Look for loose soil or a shallow trench along the fence line, usually where your dog can smell or see something on the other side. The fix is a dig guard: wire mesh or a similar barrier along the bottom of the fence, turned out or set below the soil so there's nothing to tunnel past.",
                    ]),
                    ("Preserve views and curious noses", [
                        "Many Starkey Ranch homes look out over a preserve or a trail. That's lovely for you, but it's a lot of smells and movement for a dog. Open fences keep the view, so the bottom edge matters more here. On aluminum, puppy-picket panels and a tight gap at the ground handle most small dogs. Check your community's fence rules before you change the style, and see our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> if you need to send a request.",
                    ]),
                    ("The jumper", [
                        "If your dog clears the fence, or scrambles up it, you need more height or fewer places to push off. Check for AC units, benches, planters and woodpiles beside the fence first. Moving those can solve the problem for free. Horizontal rails on the inside can also work as a ladder, so ask us about turning rails toward the outside where your rules allow it.",
                    ]),
                    ("The squeezer", [
                        "Puppies and small dogs fit through gaps you wouldn't expect. Hold a tape to the space between pickets, the space under the fence and the gap at each gate post. Puppy-picket panels close the lower gaps on aluminum, and a low rail or trim board can close a gap at the ground on other fences.",
                    ]),
                    ("The gate slipper", [
                        "Plenty of dogs never touch the fence. They wait for the gate. A self-closing hinge and a latch that catches every time fix a surprising number of escapes, especially with kids, landscapers and pool crews in and out. If a gate sags or drags, have it adjusted before it stops latching.",
                    ]),
                ],
                faqs=[
                    ("How tall should a fence be for my dog?", "It depends on the dog more than the breed. A 4' fence is fine for many small dogs, while strong jumpers often need 6' with nothing nearby to push off from. Your community's rules may also limit height."),
                    ("Do you train dogs not to escape?", "No, we fix the fence. If your dog is anxious or determined, a trainer or your vet can help with the behavior while we close the gaps."),
                    ("Can you fix my fence, or does it need replacing?", "Most escape problems can be solved with repairs or add-ons. If the fence has reached the end of its life, we'll tell you."),
                ],
                related=[R_DOG, R_ALUMINUM, R_HOA_GUIDE],
            ),
            "carrollwood": dict(
                name="Fixing an Older Fence for Your Dog",
                tagline="Most escapes come down to a few weak spots you can find yourself.",
                meta_title="Fixing Dog Escape Problems on Older Fences in Carrollwood | {brand}",
                meta="How Carrollwood homeowners can find and fix the weak spots dogs use on older fences: gaps at the ground, loose boards, tree roots, and bad gate latches.",
                intro=["You don't always need a new fence to keep a dog home. On older Carrollwood lots, the usual culprit is one or two weak spots that a determined dog has found. Walk the fence with a tape measure and a critical eye, and you'll often find the answer in about ten minutes."],
                glance=["Walk the whole fence line", "Check gaps at the ground", "Look for rot and loose boards", "Test every gate latch", "Repair first, replace if needed"],
                sections=[
                    ("Start at the bottom", [
                        "Wood fences settle, soil washes away and bottom edges rot. A gap that started at one inch may be big enough for a small dog after a few rainy seasons. Measure along the ground, especially at low spots where water runs. Filling a washout, adding a rot board or fitting wire mesh along the bottom closes most of these gaps.",
                    ]),
                    ("Big oaks, lifted fences", [
                        "Mature oaks are one of the best parts of living in Carrollwood, but their roots can lift posts and force the fence up. That leaves gaps at the ground and leaning sections your dog can push against. We work around roots rather than through them, often by moving a post or spanning the root with a custom section instead of cutting it.",
                    ]),
                    ("Loose boards and hidden holes", [
                        "Push on the pickets as you walk. If one swings aside, a dog has probably already noticed. Pickets that have lost their fasteners are a quick fix. Soft, dark wood at the rails or the base is a sign of rot, and that section may need replacing so that new boards have something solid to attach to.",
                    ]),
                    ("Gates: the first thing to test", [
                        "Close each gate, then pull on it. A sagging gate often looks closed even when the latch hasn't caught. Tightening hinges, adding an anti-sag kit or resetting the post usually solves it. Self-closing hinges are worth adding if the gate gets left open. Our <a href=\"fence-care.html\">fence care guide</a> covers the simple fixes you can try first.",
                    ]),
                    ("Dogs that dig or climb", [
                        "If there's digging along one stretch, a dig guard can stop it. If your dog gets over, look for what's helping: a stacked woodpile, an AC unit or a low roofline beside the fence. Moving them is free. Adding height is possible on some fences, but check the rules for your address and the condition of the posts first.",
                    ]),
                    ("When replacing makes more sense", [
                        "If posts are rotted through, most sections lean, or you're patching the same fence every year, repairs stop being a bargain. We'll give you an honest answer either way, and if it's time, a <a href=\"fence-replacement.html\">fence replacement</a> lets you choose a fence that suits your dog from the start.",
                    ]),
                ],
                faqs=[
                    ("Can you just fix one section?", "Yes. We repair single sections, posts and gates all the time. We'll match the existing fence as closely as we can, though aged wood will look a little different at first."),
                    ("Will tree roots damage a new fence too?", "They can, over time. We plan post locations around big roots and tell you where future movement is likely."),
                    ("What's the fastest fix for a small dog?", "Usually closing the gaps at the ground and at the gate posts, with mesh or a low board. A proper latch is often the other half."),
                ],
                related=[R_DOG, R_REPAIR, R_PRIVACY],
            ),
        },
    ),

    "horse-pasture-fence": dict(
        kicker="Fence Types", photo="horse-pasture-fence.webp",
        photo_alt="Black four-rail board fence in a green Florida pasture with a horse in the distance",
        blurb="Rail, board, vinyl and mesh options for horses and livestock.",
        sites={
            "brooksville": dict(
                name="Horse &amp; Pasture Fences",
                tagline="Rail, board, vinyl and mesh fences for horses and livestock.",
                meta_title="Horse &amp; Pasture Fences in Brooksville, FL | {brand}",
                meta="Horse and pasture fence options for Brooksville and Hernando County: 3-rail and 4-rail black fences, vinyl, wood board, stable matching, sheep and goat fencing.",
                intro=["There's no single right pasture fence. A paddock for a young horse, a long boundary line, and a pen for goats all ask different things of a fence. This overview walks through the main options we can build around Brooksville, and how to choose between them."],
                glance=["3-rail and 4-rail black fences", "Vinyl or wood board", "Match an existing stable", "Sheep and goat fencing", "Gates sized for trucks and trailers"],
                sections=[
                    ("Start with the animal", [
                        f'Height comes first. University of Georgia Extension recommends a minimum of 5 feet for horse perimeter pasture fences, with dividing fences as low as 4.5 feet. For paddocks and pens, it suggests a top rail about 4 to 6 inches above the withers ({_link(UGA_HORSE, "UGA Extension, Fences for Horses")}). Young, tall or spirited horses can push those numbers up, so tell us who will be living behind it.',
                        "Horses also run into fences, lean over them and chew on them. Visible rails, no sharp wire ends, and nothing a hoof can get caught in matter more than they do with almost any other fence.",
                    ]),
                    ("Hernando County acreage", [
                        "Long fence lines change the math. On a few acres, the price per foot matters, and so does how much upkeep you're signing up for. A common approach is to use a nicer rail fence along the road and around the house and barn, then a practical mesh or wire fence for the back boundary. Sandy ground and low spots also affect post depth and placement, so we walk the line before we quote it.",
                    ]),
                    ("3-rail and 4-rail black fences", [
                        "Black rail fencing is the classic farm look, and it hides dirt and wear well. Three rails suit open pastures and frontage. Four rails give you a tighter, taller fence, which helps with smaller animals, foals and busy paddocks. Boards need repainting over time to stay black, so plan on that upkeep.",
                    ]),
                    ("Wood or vinyl", [
                        "<strong>Wood board</strong> is strong and easy to repair one rail at a time, and you can stain or paint it to suit the property. <strong>Vinyl rail</strong> skips the painting and won't rot, and a washdown keeps it looking clean. Either one can have a mesh added on the inside if you need to keep smaller animals or dogs in.",
                    ]),
                    ("Matching your stable", [
                        "If you have a barn or stable, the fence should look like it belongs there. We can match its color and trim, repeat the rail count from an existing section, or carry a single style from the entrance through to the paddocks. Bring photos and we'll work out what fits the budget.",
                    ]),
                    ("Sheep and goats", [
                        f'Goats treat most fences as a puzzle. A horse rail won\'t hold them, so sheep and goat fences use woven wire or mesh with small openings. UC Cooperative Extension advises at least 48 inches of height to stop animals climbing over ({_link(UC_GOATS, "UC ANR")}). If predators are a concern, tell us, because that changes the mesh and may add a bottom strand.',
                    ]),
                ],
                faqs=[
                    ("What's the best fence for horses?", "It depends on the horses and the land. Rail fences are highly visible and suit paddocks and frontage, while no-climb mesh is a common choice for long boundaries. We'll help you weigh them."),
                    ("Should I use barbed wire for horses?", "We don't recommend it. Horses that run into or reach through barbed wire can be badly cut, and there are safer options at similar costs."),
                    ("Can one fence hold horses and goats?", "Yes, with mesh on a taller fence, usually topped with a rail so that horses can see it. Tell us everything you plan to keep."),
                    ("Can you build gates for trucks and trailers?", "Yes. Tell us what needs to get through, and we'll size the gate and plan the turning room."),
                ],
                related=[R_SPLIT, R_GATES, R_SOLAR],
            ),
            "lutz": dict(
                name="Horse &amp; Pasture Fences",
                tagline="Fences for small farms and horse properties north of Tampa.",
                meta_title="Horse &amp; Pasture Fences in Lutz, FL | {brand}",
                meta="Horse and pasture fences for Lutz, Land O' Lakes and Pasco County: black rail, vinyl and wood board styles, stable matching, and sheep and goat fencing.",
                intro=["Small horse properties need a fence that works hard and still looks good beside the house. Whether you're fencing two acres in Lutz or a larger parcel farther into Pasco County, here's a quick guide to the styles available and what each one is good at."],
                glance=["Black rail in 3 or 4 rails", "Low-upkeep vinyl rail", "Wood board, painted or stained", "Fences to match your barn", "Sheep and goat mesh"],
                sections=[
                    ("How tall is tall enough?", [
                        f'A good starting point is the guidance from University of Georgia Extension: a 5-foot minimum around the outside of a horse pasture, 4.5 feet between pastures, and about 4 to 6 inches above the withers for paddocks and pens ({_link(UGA_HORSE, "Fences for Horses, UGA")}). A pony and a big warmblood don\'t need the same fence, so we start with your animals, then design from there.',
                    ]),
                    ("Small acreage, close neighbors", [
                        "Around Lutz and Land O' Lakes, horse properties often sit near homes, roads and lakes rather than in the middle of open land. That makes visibility and strength important, because a loose horse quickly reaches a street. It's also why the frontage matters: your fence is what the neighborhood sees. A double line or an extra rail along a busy road is worth discussing.",
                    ]),
                    ("Black rail fences", [
                        "A black 3-rail fence gives you the open look you see on horse farms, and a 4-rail version closes up the spacing for foals, ponies and smaller animals. Painted board needs recoating from time to time, so if you'd rather not, a vinyl version is worth pricing.",
                    ]),
                    ("Vinyl and wood board compared", [
                        "Vinyl rail stays looking new with a wash and doesn't need paint, and it won't rot in our wet summers. Wood board usually costs less up front, feels solid, and lets you replace one broken rail in a few minutes. On many farms the answer is both: vinyl at the front, wood where horses actually lean on it.",
                    ]),
                    ("Tying it into your barn", [
                        "A fence that matches your barn makes the whole property feel planned. We can pick up the trim color, match a rail style you already have, or help you choose a look for both if you're building new.",
                    ]),
                    ("Sheep, goats and mixed pastures", [
                        f'Small flocks and herds need a different fence: woven wire or mesh with small openings, and at least 48 inches tall to discourage climbing, according to {_link(UC_GOATS, "UC Cooperative Extension")}. If you keep goats beside horses, mesh on a rail fence can do both jobs. We\'ll also ask about coyotes and dogs, since that may change the plan.',
                    ]),
                ],
                faqs=[
                    ("Do I need a permit for a pasture fence?", "It depends on the property and where it sits. We'll check the rules for your address before we build, so you're not guessing."),
                    ("How long does a farm fence take to install?", "It depends on footage, terrain and gates. We'll give you a schedule with your estimate once we've walked the line."),
                    ("Will black paint fade in Florida sun?", "It can, over time. Recoating is part of owning a painted board fence. If you want less upkeep, ask us about vinyl."),
                    ("Can you fence around a pond or lake edge?", "Usually, yes. Tell us what's on your survey, and we'll plan around water, wet ground and any easements."),
                ],
                related=[R_GATES, R_VINYL, R_WOOD],
            ),
        },
    ),

    "fence-guides/ground-mounted-solar-fence": dict(
        kicker="Fence Guides", photo="ground-mounted-solar-fence.webp",
        photo_alt="Ground-mounted solar array in a large yard with a low black fence around it",
        blurb="What to plan before you fence a ground-mounted solar array.",
        sites={
            "lutz": dict(
                name="Fencing Around Ground-Mounted Solar",
                tagline="Keep kids, pets and mowers clear without shading your panels.",
                meta_title="Fencing Around Ground-Mounted Solar in Lutz, FL | {brand}",
                meta="How to fence a ground-mounted solar array in Lutz: avoiding shade, keeping service access, working around buried wiring, and choosing the right fence.",
                intro=["Ground-mounted solar means photovoltaic racking set directly on the earth rather than on a roof. That's good for access, but the panels and wiring end up within reach of children, pets, mowers and wildlife. A fence solves that, as long as it's planned around the array rather than simply added afterward."],
                glance=["Keep the fence from shading panels", "Leave room for service and mowing", "Locate buried solar wiring first", "Keep the fence off the racking", "Ask your installer before you build"],
                sections=[
                    ("Why fence an array at all?", [
                        "Ground-mounted panels often have exposed wiring on the back, sometimes at a height a child or a dog can reach. A fence keeps people, pets and mowers at a distance. Whether your system or your local rules actually require one depends on the installation, so ask your solar installer and check with the local building department before you decide on a design.",
                    ]),
                    ("Shade is the first thing to check", [
                        "A fence can cast a shadow across the bottom row of panels, especially in winter when the sun sits low. Solid privacy fencing is the worst offender. On most arrays, an open style like aluminum or coated chain link, set well back from the panels, is the safer choice. Ask your installer how much clearance your array needs, and we'll lay out the fence to match.",
                    ]),
                    ("Lutz lots and lake edges", [
                        "Larger lots around Lutz give you room for an array, but also bring lake edges, wet ground and trees to plan around. Walk the spot with us after a heavy rain if you can. It tells you where water sits, and that affects posts and gates. Check your community's rules too, if you have an HOA, because they may want screening or a certain style.",
                    ]),
                    ("Leave room to work", [
                        "Your solar company will need to get in, and so will your mower. Weeds and tall grass can shade panels just as a fence can, so a clear strip inside the fence is useful. We plan gates wide enough for whatever needs to reach the array, and that strip wide enough to mow.",
                    ]),
                    ("What's under the ground", [
                        f'A buried line usually runs from the array back to the house. Call 811 before any digging, but remember that utilities mark public lines, and Sunshine 811 says it\'s the owner\'s job to have private lines marked ({_link(SUNSHINE_811, "Sunshine 811")}). Get the wiring plan from your installer, and consider a private locator if you don\'t have one.',
                    ]),
                    ("Keep the fence separate", [
                        "We set the fence on its own posts and don't attach anything to the racking. If you're using a metal fence close to the array, ask your solar installer or electrician whether it needs to be bonded or grounded. That's an electrical question, and they should answer it.",
                    ]),
                ],
                faqs=[
                    ("What fence works best around solar panels?", "Usually an open style such as aluminum or coated chain link, because it casts less shadow. The right height depends on your array and how far back the fence sits."),
                    ("Will a fence keep rodents away from the wiring?", "Not by itself. Small animals pass through most fences. Ask your solar installer about guards for the wiring."),
                    ("Can I add a fence after the array goes in?", "Yes, and that's the most common case. We'll need the layout of the buried wiring first."),
                ],
                related=[R_ALUMINUM, R_HORSE, R_GATES],
            ),
            "brooksville": dict(
                name="Fencing Around Ground-Mounted Solar",
                tagline="Protect an array from livestock, wildlife and wandering mowers.",
                meta_title="Fencing a Ground-Mounted Solar Array in Brooksville | {brand}",
                meta="Fencing ground-mounted solar on rural Brooksville property: keeping livestock and wildlife away, avoiding shade, service access, and buried wire safety.",
                intro=["Acreage is a natural fit for ground-mounted solar, where photovoltaic racking stands directly on the ground instead of on a roof. In rural Hernando County, though, the array shares the land with animals, tractors and brush. Here's what to think about before you fence one in."],
                glance=["Keep livestock off the racking", "Open fences cast less shade", "Gates wide enough for equipment", "Mark buried lines before digging", "Check rules with your installer"],
                sections=[
                    ("Animals are the main reason out here", [
                        "Horses rub, goats climb and cattle lean. Any of them can damage racking or reach wiring on the back of the panels. Near livestock, the fence has to be built to hold that animal, not just to mark off the array. If you already have a pasture fence style you like, we can often extend it around the array so that everything matches.",
                    ]),
                    ("Deer, hogs and smaller visitors", [
                        "Larger wildlife is a fair reason to fence, but be realistic about what a fence does. Mesh at the bottom helps with hogs and armadillos. Very small animals still get through, so ask your installer about wire guards under the panels. Fencing and wire guards work together.",
                    ]),
                    ("Don't shade your own power", [
                        "It's easy to forget that a fence throws a shadow. In winter the sun is low, and even a few feet of shade along the bottom of a row can reduce output. Stick with open fence styles and keep the line back from the panels. Your solar company can tell you how much clearance your layout needs.",
                    ]),
                    ("Getting equipment in and out", [
                        "Plan the gate for the biggest thing that will need to reach the array, whether that's a service truck or a tractor with a mower deck. Keep a mowable strip inside the fence, because brush grows fast here and will shade the panels as surely as a fence will.",
                    ]),
                    ("Before anyone digs", [
                        f'Buried solar wiring often runs a long way on rural property. Calling 811 is required, but utilities mark public lines, and private lines are the owner\'s responsibility according to {_link(SUNSHINE_811, "Sunshine 811")}. Ask your installer for the as-built drawing. If there isn\'t one, a private locating company can help.',
                    ]),
                    ("Rules and electrical questions", [
                        "Whether a fence is required, and what type, can depend on the system and on local rules, so check with your solar installer and the building department. We keep the fence on its own posts, separate from the racking. If it's metal, ask your installer or an electrician whether it should be bonded or grounded.",
                    ]),
                ],
                faqs=[
                    ("Will my solar array need a fence?", "It depends on your system, your animals and the local rules. Your solar installer and the building department can tell you what's required. We'll build to that."),
                    ("Can you fence the array into my pasture?", "Yes, as long as the fence is built for what's grazing there and leaves room for service and mowing."),
                    ("Can you match my existing farm fence?", "In most cases. Send us photos, and we'll tell you how close we can get."),
                ],
                related=[R_HORSE, R_GATES, R_SPLIT],
            ),
        },
    ),

    "fence-guides/garbage-bin-enclosures": dict(
        kicker="Fence Guides", photo="garbage-bin-enclosure.webp",
        photo_alt="White vinyl enclosure screening two rolling garbage carts beside a Florida home",
        blurb="How to size and place a screen for your home's trash carts.",
        sites={
            "southtampa": dict(
                name="Garbage Bin Enclosures",
                tagline="Hide the carts, keep the side yard, and still make it to the curb.",
                meta_title="Garbage Bin Enclosures in South Tampa | {brand}",
                meta="Garbage bin enclosures for South Tampa homes: sizing for City of Tampa carts, tight side yards, gate widths, materials, and checking historic district rules.",
                intro=["On a South Tampa street where the houses sit close together, trash carts are often parked in plain view. A simple enclosure tidies that up. It doesn't take much material, but a few measurements decide whether it works, or whether you end up dragging carts around it every week."],
                glance=["Measure your actual carts", "Leave room for lids to open", "Plan a clear path to the curb", "Keep meters and AC units clear", "Check historic district rules"],
                sections=[
                    ("Measure before you design", [
                        f'The City of Tampa has issued both 95-gallon and 65-gallon carts ({_link(TAMPA_CARTS, "Fox 13")}). A large rolling cart is typically around 44 to 46 inches tall, about 30 inches wide, and about 36 inches deep, though sizes vary. Measure yours with the lid closed, and again with it open. Add a few inches of clearance on each side so that carts roll out without scraping.',
                    ]),
                    ("Tight side yards and alleys", [
                        "Many South Tampa lots have narrow side yards, and some homes back up to alleys. Before you pick a spot, check that you aren't blocking a gas meter, an electrical panel, an AC unit or a gate you rely on. If the side yard is tight, a three-sided screen with no gate can do the job in less space than a full enclosure.",
                    ]),
                    ("Historic homes and street views", [
                        "If you're in a local historic district such as Hyde Park, check whether a new structure or fence needs review before you build. An enclosure that's visible from the street should look like part of the house, so we usually match the existing fence, trim color or picket style. We'll check for your address before we design.",
                    ]),
                    ("Choosing a material", [
                        "<strong>Vinyl</strong> is the easy choice, because it wipes clean and won't soak up odors. <strong>Wood</strong> matches older homes well, but it needs sealing and should sit off the wet ground. <strong>Aluminum with screening panels</strong> suits a modern home. Any of them can be built with a bit of air at the bottom, which helps it dry out.",
                    ]),
                    ("Details that make it easy to live with", [
                        "A hard surface such as pavers or a small slab keeps wheels out of the mud. Give the enclosure a gate at least as wide as your cart plus a comfortable margin. If you add a lid or roof, make sure it clears the open cart lids. Before a storm, bring carts inside the garage if you can. An enclosure is a screen, not a tie-down.",
                    ]),
                ],
                faqs=[
                    ("How big should an enclosure be for two carts?", "Plan for about 6 feet wide by 4 feet deep, then adjust for your carts and gate. We'll measure on site."),
                    ("Do I need a permit?", "It depends on what you're building and where. We check the City of Tampa and historic district requirements for your address first."),
                    ("Will it keep raccoons out?", "A closed gate and a lid can help, but open-top screens only hide the carts. Latching cart lids are the other half of the answer."),
                ],
                related=[R_VINYL, R_PRIVACY, R_GATES],
            ),
            "westchase": dict(
                name="Garbage Bin Enclosures",
                tagline="A tidy spot for your carts that keeps neighbors and your HOA happy.",
                meta_title="Garbage Bin Enclosures in Westchase | {brand}",
                meta="Trash can screens and enclosures for Westchase homes: HOA approval, matching your fence, sizing for rolling carts, placement and easy upkeep.",
                intro=["Trash carts are a common complaint in deed-restricted neighborhoods. A small screen or enclosure keeps them out of sight between collection days, and it adds a bit of polish to the side of the house. Here's how to get one right the first time."],
                glance=["Ask your HOA first", "Match your existing fence", "Size it for carts and open lids", "Keep a straight path to the street", "Choose an easy-to-clean material"],
                sections=[
                    ("Start with your HOA", [
                        "If you live in a deed-restricted community, check the guidelines before you buy anything. Many associations care about where carts sit and what can be seen from the street, and some have rules on enclosure materials, colors or placement. Send a sketch, a photo of the spot and the material with your request. Our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> shows you what to include.",
                    ]),
                    ("Smaller lots, smart placement", [
                        "With homes close together around Westchase, the best spot is usually beside the garage, behind the front corner of the house. That keeps the walk to the curb short. Watch out for meters, the AC unit, hose bibs and side gates, and don't crowd your neighbor's path along the property line.",
                    ]),
                    ("Make it match", [
                        "An enclosure looks best when it looks like it came with the house. If you already have a white vinyl fence, use the same panels. If your fence is wood, stain the screen to match. Low screens need only hide the carts, so they often look better than tall, boxy ones, and they cost less.",
                    ]),
                    ("Getting the size right", [
                        "A large rolling cart is typically around 30 inches wide, 36 inches deep and 44 to 46 inches tall, but measure your own with the lid open. For two carts, allow space between them and on either side. If you recycle, leave room for that as well. A few spare inches now will save you from scraping panels every week.",
                    ]),
                    ("Easy to keep clean", [
                        "Carts leak and attract bugs, so plan for washing. Vinyl hoses off easily. A paver pad or small slab keeps the spot from turning muddy, and a slight slope carries water away from the house. Leave a little air under the panels so that the area can dry out between rains.",
                    ]),
                    ("Sturdy enough for Florida", [
                        "A screen acts a bit like a sail in strong wind, so the posts need to be properly set. We build enclosures with the same care as a fence. When a storm is coming, move carts into the garage. A loose cart can do more damage than the enclosure would.",
                    ]),
                ],
                faqs=[
                    ("Will my HOA allow a trash enclosure?", "Many do, but rules differ. Ask before you build, and send a sketch. We can provide the details your request will need."),
                    ("Do I need a gate?", "Not always. A two- or three-sided screen is simpler and quicker to use. A gate gives you a neater look from every angle."),
                    ("Can you build one when you install my fence?", "Yes, and that's the easiest time, because the materials and crew are already on site."),
                ],
                related=[R_VINYL, R_HOA_GUIDE, R_DUMPSTER],
            ),
        },
    ),
    "fence-guides/call-811-before-you-dig": dict(
        kicker="Fence Guides", photo="fence-gates.webp",
        photo_alt="Wood fence and gate along a Florida backyard",
        blurb="Why every fence starts with a locate ticket, and what 811 won't mark.",
        sites={
            "lutz": dict(
                name="Call 811 Before You Dig",
                tagline="Every fence post is a hole in the ground. Here's how to dig them safely.",
                meta_title="Call 811 Before Installing a Fence in Lutz | {brand}",
                meta="How Sunshine 811 works for a fence project in Lutz: how far ahead to call, what the paint and flags mean, the lines 811 won't mark, and what we handle for you.",
                intro=["A fence looks like an above-ground project, but every post means a hole two feet or more into the ground, often dozens of them. Florida runs a free one-call system, Sunshine 811, so the companies with buried lines can mark them before anyone digs. Here's how it works and what it leaves out."],
                glance=["Free: call 811 or file online", "At least 2 full business days ahead", "Tickets are good for 30 days", "Dig by hand within 24\" of a mark", "Private lines aren't marked"],
                sections=[
                    ("How the ticket works", [
                        f'Florida law asks for notice "not less than 2 full business days" before digging ({_link(FL_556, "Florida Statutes, Chapter 556")}). Weekends and legal holidays don\'t count, so a ticket called in on a Thursday afternoon usually means marks by the following Tuesday. You can call 811 or file online through {_link(SUNSHINE_HOME, "Sunshine 811")}, and it costs nothing.',
                        "The information on a ticket is valid for 30 calendar days. If the project slips past that, a new ticket is needed before digging starts again.",
                    ]),
                    ("Reading the marks in your yard", [
                        "Utility locators mark their lines with colored paint on the grass and small flags. Each color stands for a type of utility. Florida also sets a tolerance zone of 24 inches on either side of a marked line. Inside that zone, holes have to be dug carefully by hand or with soft-digging methods, not with an auger.",
                        "If a planned post lands on a mark, we move the post. Shifting a post a foot or two is easy before the fence goes up. Repairing a cut line isn't.",
                    ]),
                    ("What 811 doesn't mark", [
                        f'Member utilities mark the lines they own. Lines you own aren\'t included ({_link(SUNSHINE_PRIVATE, "Sunshine 811 on private lines")}). In Lutz backyards that usually means sprinkler pipe and valves, power to a pool pump, shed or dock, landscape lighting, invisible dog fence wire and gas to a grill or pool heater.',
                        "Tell us where those run, or show us the valve boxes and the panel. For anything you're unsure of, a private locator can mark it before the crew arrives.",
                    ]),
                    ("Lakes, oaks and sandy ground", [
                        "Many Lutz lots run down to a lake or sit under big oaks. Older homes may have lines that were moved or added over the years, and lake lots often have power or water running toward a dock or pump. Sandy soil makes digging fast, which is exactly why a hidden line can be hit before anyone notices.",
                    ]),
                    ("What we handle for you", [
                        "When 76 FENCE installs your fence, we file the 811 ticket, wait for the marks and plan post locations around them. We still ask about private lines at the estimate, because no ticket covers those.",
                    ]),
                ],
                faqs=[
                    ("Do I need to call 811 if my contractor is digging?", "The excavator files the ticket. On our jobs, that's us."),
                    ("Is there an exemption for homeowners?", "Florida's exemption for owners of a single-family home only covers digging up to 10 inches deep. Fence post holes go much deeper."),
                    ("What if a mark is right where I want the fence?", "We'll adjust the post spacing or the line. A fence can almost always work around a utility."),
                ],
                related=[R_REPLACE, R_REPAIR, R_GATES],
            ),
            "brooksville": dict(
                name="Call 811 Before You Dig",
                tagline="On rural land, the lines 811 marks are only half the story.",
                meta_title="Call 811 Before You Dig a Fence in Brooksville | {brand}",
                meta="Fencing acreage in Brooksville or Spring Hill? How Sunshine 811 tickets work, how long they last, and the wells, septic and barn lines you have to find yourself.",
                intro=["A long pasture or property-line fence can mean hundreds of post holes. Before any of them are dug, Florida's free Sunshine 811 service lets utilities mark their buried lines. On rural property, though, many of the lines that matter belong to you, and nobody will mark those unless you ask."],
                glance=["Ticket at least 2 full business days ahead", "Free by phone or online", "Good for 30 calendar days", "24\" hand-dig zone around marks", "Wells, septic and barn power are yours to find"],
                sections=[
                    ("The basics of a locate ticket", [
                        f'State law requires notice at least 2 full business days before digging, counting Monday through Friday and leaving out legal holidays ({_link(FL_556, "Chapter 556, Florida Statutes")}). You can call 811 or use {_link(SUNSHINE_HOME, "Sunshine 811 online")}. There\'s no charge.',
                        "A ticket stays valid for 30 calendar days. Long rural jobs sometimes run in phases, so we watch the dates and renew before a ticket runs out.",
                    ]),
                    ("The lines that belong to you", [
                        f'Utilities mark only what they own and maintain. Sunshine 811 lists the kinds of lines owners are responsible for, such as power to barns and sheds, electric fence feeds, well water, septic and irrigation ({_link(SUNSHINE_PRIVATE, "Sunshine 811")}). On acreage those can run a long way from the house.',
                        "Before we lay out a fence line, walk it with us and point out the well, pump, septic tank and drainfield, any buried power to outbuildings and water lines to troughs. If you don't know where something runs, a private locator can find it for a fee, which costs far less than a repair.",
                    ]),
                    ("Long fence lines and phased work", [
                        "On a big parcel the marks may be spread out, and grass and rain wear paint down over a few weeks. We flag post locations once the marks are in and check them again before the crew digs. If a stretch of fence has to wait, it waits for a fresh ticket.",
                    ]),
                    ("Rock, roots and hand digging", [
                        "Ground around Brooksville can change from sand to clay or rock over a short distance, and hard spots tempt people to push harder with machines. Florida's tolerance zone is 24 inches on each side of a marked line. Inside it, holes are dug by hand or with soft-digging methods, however slow the ground is.",
                    ]),
                ],
                faqs=[
                    ("Does 811 mark my well or septic lines?", "No. Those belong to you. Show us where they are, or have a private locator mark them."),
                    ("Who files the ticket on a fence job?", "The company doing the digging. When we build your fence, we file it and wait for the marks."),
                    ("Can I skip 811 for a few hand-dug posts?", "Florida's homeowner exemption only covers digging up to 10 inches. Fence posts go deeper, so call first."),
                ],
                related=[R_HORSE, R_SPLIT, R_GATES],
            ),
        },
    ),
    "fence-guides/how-long-do-fences-last-florida": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="What to expect from wood, vinyl, aluminum and chain link in Florida weather.",
        sites={
            "lutz": dict(
                name="How Long Do Fences Last in Florida?",
                tagline="Sun, rain, sprinklers and sand all take their toll. Here's what lasts.",
                meta_title="How Long Does a Fence Last in Florida? | {brand}",
                meta="How long wood, vinyl, aluminum and chain link fences last in Lutz and Pasco, what wears them out, and the build choices that add years.",
                intro=["Florida is hard on fences. Strong sun fades and dries, heavy summer rain and sprinklers keep the bottom wet, and storms push on every panel. How long yours lasts depends mostly on the material, then on how it was built. Here are the ranges we see in practice, and what moves a fence to the long end of them."],
                glance=["Wood: often 10 to 15 years", "Vinyl: 20 years or more", "Aluminum: decades, no rust", "Chain link: long-lived if galvanized or coated", "Posts and drainage matter most"],
                sections=[
                    ("Typical lifespans by material", [
                        "<strong>Pressure-treated wood</strong> commonly lasts 10 to 15 years here, sometimes longer with care, and boards often outlast the posts if the posts weren't rated for ground contact. <strong>Vinyl</strong> usually goes 20 years or more without rotting. Its weak points are impact damage and sagging rails on long spans. <strong>Aluminum</strong> doesn't rust or rot, and with a good powder coat it can last for decades. <strong>Chain link</strong> lasts well when the wire is galvanized or vinyl-coated, and its first sign of age is usually rust at the ties and bottom wire.",
                        "These are ranges from experience, not guarantees. A fence in full sun with sprinklers hitting it every morning will age faster than the same fence in light shade.",
                    ]),
                    ("What wears fences out around Lutz", [
                        "Sprinklers are the big one. A wood fence sprayed daily stays damp at the bottom, which is where rot starts. Lake lots add humidity and the occasional high water. Sandy soil drains well but holds posts loosely if they aren't set deep enough, so leaning shows up before rot does. Oaks drop limbs in storms and lift posts with their roots over time.",
                    ]),
                    ("Build choices that add years", [
                        "The parts you can't see make the difference. Posts set deep in concrete that sheds water away from the wood, ground-contact treated lumber for wood posts, a small gap between the boards and the ground, and stainless or coated fasteners all slow down the damage. For gates, a stronger frame and good hinges keep them from sagging.",
                    ]),
                    ("Small habits that help", [
                        "Aim sprinkler heads away from the fence. Keep mulch and soil from piling against the boards. Seal or stain wood every few years. Rinse vinyl and aluminum now and then. Our <a href=\"fence-care.html\">fence care guide</a> covers the rest.",
                    ]),
                    ("Repair or replace?", [
                        "A few loose boards or one leaning post is a repair. When posts are rotting along a whole run, or you're replacing pieces every season, replacement usually costs less over time. We'll tell you honestly which one you're looking at.",
                    ]),
                ],
                faqs=[
                    ("Which fence lasts longest in Florida?", "Aluminum and vinyl, since neither rots. Aluminum also handles impacts better, while vinyl gives full privacy."),
                    ("Does cedar last longer than pressure-treated pine?", "Not usually in ground contact. Even cedar fences often use treated posts for that reason."),
                    ("Can I make my old wood fence last longer?", "Yes. Fix drainage and sprinkler spray, reset loose posts and seal the boards. That buys years if the posts are still sound."),
                ],
                related=[R_CARE, R_REPLACE, R_VINYL],
            ),
            "carrollwood": dict(
                name="How Long Do Fences Last in Florida?",
                tagline="If your fence came with the house, it may be closer to the end than you think.",
                meta_title="How Long Does a Fence Last? A Carrollwood Guide | {brand}",
                meta="How long wood, vinyl, aluminum and chain link fences last in Carrollwood and Northdale, the signs an older fence is near the end, and how to make a new one last.",
                intro=["Plenty of Carrollwood homes still have the fence that was there when they were bought, and some of those fences are well past their best years. Knowing how long each material usually lasts helps you decide whether to keep patching or plan for something new."],
                glance=["Treated wood: about 10 to 15 years", "Vinyl and aluminum: 20 years or more", "Shade and roots age fences differently", "Posts fail before boards", "Plan replacement before storm season"],
                sections=[
                    ("What each material usually gives you", [
                        "Here's what we typically see in Tampa conditions. <strong>Pressure-treated pine</strong> lasts around 10 to 15 years, and the posts at ground level usually go first. <strong>Vinyl</strong> doesn't rot and commonly lasts 20 years or more, though it can crack from hard impacts. <strong>Aluminum</strong> won't rust and keeps its finish for many years. <strong>Chain link</strong> lasts a long time if it's galvanized or coated, until rust works into the ties and the bottom wire.",
                        "Those numbers shift with care, sun and water. Treat them as a guide, not a promise.",
                    ]),
                    ("Signs an older fence is near the end", [
                        "Push on a few posts. If they rock at the base or the wood is soft at the ground line, the posts are failing. Other signs include boards splitting faster than you can replace them, gates that need lifting to latch, panels that lean after every storm and fasteners rusting out. One sign is a repair. Several along the same run usually mean replacement.",
                    ]),
                    ("Mature trees: shade, moisture and roots", [
                        "Carrollwood's big oaks are part of its appeal, but they shorten fence life. Heavy shade keeps wood damp so it grows mildew and rots sooner. Roots lift and tilt posts as they grow, and falling limbs break panels in storms. When we replace a fence under trees, we set posts around major roots rather than through them, and we often suggest vinyl or aluminum where wood keeps rotting.",
                    ]),
                    ("Getting more years from a new fence", [
                        "Ask how deep the posts will go, whether wood posts are rated for ground contact, and how the concrete is finished so water runs off. Keep sprinklers off the fence and leave a gap under the boards. Our <a href=\"fence-care.html\">fence care guide</a> covers yearly upkeep.",
                    ]),
                    ("Timing a replacement", [
                        "If the fence is clearly near the end, try to replace it before hurricane season, not after a storm when every crew in town is booked. Replacing it on your schedule also gives you time to clear HOA approval.",
                    ]),
                ],
                faqs=[
                    ("My fence is 15 years old. Should I replace it?", "Not automatically. Check the posts first. If they're solid, repairs and sealing may give you years more."),
                    ("Is vinyl worth it over wood?", "If you plan to stay a long time and want low upkeep, it usually is. Wood costs less up front and is easier to repair."),
                    ("Can you replace just the worst sections?", "Yes, if the rest is sound and the new sections can match. We'll tell you if they won't."),
                ],
                related=[R_REPLACE, R_REPAIR, R_CARE],
            ),
        },
    ),
    "fence-guides/after-fence-installation-checklist": dict(
        kicker="Fence Guides", photo="fence-gates.webp",
        photo_alt="Wood fence and gate along a Florida backyard",
        blurb="What to check on a new fence, and how to treat it while the concrete cures.",
        sites={
            "starkey": dict(
                name="After Your Fence Is Installed: What to Check",
                tagline="A short walk-through on day one, and a little patience while the concrete cures.",
                meta_title="New Fence Checklist: What to Check After Installation | {brand}",
                meta="A homeowner checklist for a new fence in Starkey Ranch, Odessa and Trinity: walking the line, testing gates, giving the concrete time to cure, and what to watch after the first big rain.",
                intro=["The crew has packed up and the new fence is standing. Before you move on, take fifteen minutes to walk it, and go easy on it for the first couple of weeks. Concrete hardens quickly, but it keeps getting stronger for weeks after the posts are set, and how you treat the fence early on matters."],
                glance=["Walk the whole fence line", "Test every gate and latch", "Go easy on gates for the first week", "Don't push, lean or hang things on posts", "Check again after the first heavy rain"],
                sections=[
                    ("Give the concrete time", [
                        f'Concrete feels hard within hours, but it isn\'t at full strength. Most of its strength gain happens over the first month ({_link(PCA_CURING, "Portland Cement Association")}). A post that\'s pushed, pulled or swung on while the footing is young can loosen in the hole, and it won\'t tighten up again on its own.',
                        "For the first week, open and close gates gently and only as much as you need to. Don't let kids swing on them, and don't prop them wide open in the wind. Keep heavier stress for later: hammocks, dog tie-outs, ladders leaning on the fence and planters hung from the rails. Your crew will tell you if your job needs longer.",
                    ]),
                    ("Walk the line", [
                        "Look down the fence from each end. The top should follow a clean line, whether it's level or stepped down a slope, and the posts should look straight up and down. Check that the gaps between pickets or panels are even, that the bottom clears the ground the way you agreed, and that the fence sits where it was planned along your property line or HOA setback.",
                        "Look closely for screws or nails standing proud, sharp edges on cut metal, and scratches in powder-coated aluminum. Small touch-ups are easy to sort out now.",
                    ]),
                    ("Test every gate", [
                        "Open each gate fully, then let it go from different positions. It should swing without dragging on the ground and latch on the first try. If you have a pool, the pool gate should close and latch on its own from any open position. Check it before anyone uses the pool, and see our <a href=\"pool-fence-inspection-florida.html\">pool inspection guide</a> for what an inspector looks at.",
                        "If a gate rubs or a latch misses, don't adjust the hinges yourself. Call us, because adjustments by others aren't covered by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
                    ]),
                    ("New-build yards and HOA details", [
                        "Many Starkey Ranch-area homes are new, and the yard may still be settling from construction. Fresh sod, recently graded soil and new irrigation all shift a little over the first months. Check that sprinkler heads near the fence weren't knocked out of line, and turn any that spray the fence, especially wood.",
                        "Keep a copy of your HOA approval with your closing papers. If your community does a final look at new fences, the approval and our invoice are usually what they ask for.",
                    ]),
                    ("After the first heavy rain", [
                        "Walk the fence again after the first big summer storm. Look for posts that lean, soil washed out at the base of a post, or water pooling along the fence. Settling in fresh soil isn't unusual, and it's easier to deal with when it's caught early.",
                    ]),
                    ("Wood fences: wait before you stain", [
                        "New pressure-treated wood is often still damp from treatment. Sealing it too soon can trap that moisture. A common test is to sprinkle water on a board: if it beads up, the wood isn't ready, and if it soaks in, it's dry enough to stain. Ask us if you're unsure, or have us stain it for you.",
                    ]),
                ],
                faqs=[
                    ("How long should I wait before using the gate normally?", "Use it gently for the first week. After that, normal daily use is fine."),
                    ("Can I put my dog out right away?", "Usually, yes. Check the gaps and the gate latch first, and supervise the first few times."),
                    ("What should I do if something isn't right?", "Take a photo and contact us with your address. We'll look at it and tell you what's covered."),
                ],
                related=[R_GATES, R_CARE, R_HOA_GUIDE],
            ),
            "southtampa": dict(
                name="After Your Fence Is Installed: What to Check",
                tagline="What to look at on day one, and how to treat the fence for its first few weeks.",
                meta_title="New Fence Checklist for South Tampa Homes | {brand}",
                meta="What South Tampa homeowners should check after a new fence goes in: gates and latches, the line along tight lot boundaries, curing concrete, sidewalk-side details and when to stain.",
                intro=["A new fence looks finished the moment the crew leaves, but the footings under it are still curing. A short inspection now catches small problems while they're easy to fix, and a few weeks of gentle use helps the posts stay solid for years."],
                glance=["Check the line along tight lot boundaries", "Make sure gates latch on the first try", "Keep loads off posts while concrete cures", "Look at the sidewalk side too", "Hold off on stain until wood dries"],
                sections=[
                    ("Treat the posts gently at first", [
                        f'Concrete sets fast but keeps strengthening, with most of its strength gained over the first month ({_link(PCA_CURING, "Portland Cement Association")}). Until then, avoid putting big loads on the posts. That means no pushing on posts to test them, no ladders leaning on the fence, and no heavy planters, hooks or shade sails attached to it yet.',
                        "Gates need the most patience, because they put the most strain on a single post. For the first week, open and close them gently, latch them rather than letting them slam, and don't leave them swinging open in the wind.",
                    ]),
                    ("Check the line on a tight lot", [
                        "On narrow South Tampa lots, a few inches matter. Make sure the fence sits where we planned it along the property line, leaves the access you need beside the house, and keeps meters, the AC unit and any alley gate clear. Look at the posts from each end of the run to confirm they're straight and the top line is clean.",
                    ]),
                    ("Gates and latches", [
                        "Test every gate from fully open and half open. It should swing freely, clear the ground and pavers, and latch without being lifted or pushed. If you have a pool, the pool gate must close and latch on its own every time. Check it before anyone swims, and read our <a href=\"pool-fence-inspection-florida.html\">pool inspection guide</a>.",
                        "If anything is off, call us rather than adjusting hardware yourself. Work by others isn't covered by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
                    ]),
                    ("The street-facing side", [
                        "Front fences in South Tampa are seen from the sidewalk every day. Walk the outside of the fence too. Look for even pickets, clean post caps, no concrete splashed on the pickets, and the finished side facing out where that was agreed. In a historic district, keep the approval paperwork in case anyone asks.",
                    ]),
                    ("Salt air, sprinklers and the first storm", [
                        "Near the bay, rinse aluminum and vinyl now and then to wash off salt. Point sprinkler heads away from wood fences, because constant wetting at the bottom is where rot starts. After the first heavy rain, look for posts that have shifted or soil that's washed out at the base.",
                    ]),
                    ("When to stain a new wood fence", [
                        "Pressure-treated boards often arrive damp and need time to dry before they'll take stain. Try sprinkling a little water on the wood. If it beads, wait. If it soaks in, it's ready. If we installed the fence, we can check it for you or handle the staining ourselves.",
                    ]),
                ],
                faqs=[
                    ("Should I push on the posts to see if they're solid?", "Not in the first few weeks. A hard shove on a young footing can loosen it. If a post looks off, call us instead."),
                    ("When can I hang planters or lights on the fence?", "Give the concrete a few weeks first, and ask us about the load. Some fences aren't built to carry much weight."),
                    ("What if a gate starts to sag?", "Call us. A sagging gate is usually a hinge or post issue we can fix, and it may be covered."),
                ],
                related=[R_GATES, R_CARE, R_REPAIR],
            ),
        },
    ),
    "fence-guides/vinyl-vs-aluminum": dict(
        kicker="Fence Guides", photo="hurricane-fence-repair.webp",
        photo_alt="White vinyl privacy fence with lattice top along a Florida side yard",
        blurb="Privacy or a view? How the two low-upkeep fences compare.",
        sites={
            "northtampa": dict(
                name="Vinyl vs. Aluminum Fencing",
                tagline="Both skip the painting and the rot. The real choice is what you want to see.",
                meta_title="Vinyl vs. Aluminum Fence: Which Fits Your North Tampa Yard? | {brand}",
                meta="Vinyl or aluminum for a North Tampa home? How they compare on privacy, pond and preserve views, pools, HOA rules, wind, upkeep and cost.",
                intro=["Vinyl and aluminum are the two fences North Tampa homeowners ask about most, and for good reason: neither one rots, rusts or needs paint. Beyond that they're very different. Vinyl is a wall you can't see through, and aluminum is an outline you can. Start with that, and the rest of the decision usually falls into place."],
                glance=["Vinyl: full privacy", "Aluminum: open views", "Both handle Florida weather", "Pools and HOAs often favor aluminum", "Vinyl usually costs a bit less per foot"],
                sections=[
                    ("Privacy versus view", [
                        "If you want to block out a neighbor's yard, a busy road or a two-story house that overlooks your patio, vinyl is the answer. A solid privacy panel hides almost everything. If your yard faces a pond, a conservation area or a golf course, aluminum keeps that view while still giving you a secure edge.",
                        "Some homes use both: vinyl along the sides where neighbors are close, and aluminum across the back where the view is.",
                    ]),
                    ("Ponds, preserves and HOA rules", [
                        "Many New Tampa and North Tampa communities are built around retention ponds and preserves, and plenty of their HOAs ask for open fencing on lots that face the water. Check your community's guidelines before you choose. If solid fences are limited to certain lot lines, our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> explains what to send with your application.",
                    ]),
                    ("Pools", [
                        f'Either material can be part of a pool barrier. Florida requires a residential pool barrier to be at least 4 feet high on the outside ({_link(POOL_LAW, "s. 515.29")}), with gates that close and latch on their own. Aluminum is the more common pool fence here because it lets you see the pool from the house, which matters when kids are swimming. Vinyl works too, if you value privacy around the pool more than sightlines.',
                    ]),
                    ("Wind and weather", [
                        "Aluminum lets wind pass between the pickets, so it puts less load on the posts during a storm. A solid vinyl panel catches the wind like a sail, which is why post depth, concrete and reinforced rails matter so much with vinyl. Neither will survive a direct hit from a falling tree, but both shrug off heat, humidity and summer rain far better than wood.",
                    ]),
                    ("Upkeep and cost", [
                        "Both need little more than an occasional rinse. White vinyl can show mildew in shady spots and is easy to wash. Powder-coated aluminum can be touched up if it gets scratched. On price, a 6-foot vinyl privacy fence and a 4- or 5-foot aluminum fence often land in a similar range, but height, gates and style change the numbers a lot, so compare quotes on the same layout.",
                    ]),
                ],
                faqs=[
                    ("Which lasts longer?", "Both commonly last 20 years or more. Aluminum handles knocks from mowers and balls a little better, while vinyl can crack from a hard hit."),
                    ("Will aluminum keep my dog in?", "For most dogs, yes. For small dogs and puppies, ask about puppy picket panels with tighter gaps at the bottom."),
                    ("Can I mix vinyl and aluminum on one property?", "Yes, if your HOA allows it. It's a common way to get privacy on the sides and a view out the back."),
                ],
                related=[R_VINYL, R_ALUMINUM, R_HOA_GUIDE],
            ),
        },
    ),
    "fence-guides/pressure-treated-vs-cedar": dict(
        kicker="Fence Guides", photo="fence-replacement.webp",
        photo_alt="Long board-on-board wood privacy fence beside a green Florida lawn",
        blurb="Which wood makes sense for a fence in Hernando County, and where each one fits.",
        sites={
            "brooksville": dict(
                name="Pressure-Treated Pine vs. Cedar",
                tagline="Both make a good wood fence. They just spend your money in different places.",
                meta_title="Pressure-Treated Pine vs. Cedar Fence in Brooksville | {brand}",
                meta="Choosing between pressure-treated pine and cedar for a fence in Brooksville, Spring Hill or rural Hernando County: cost, rot and termites, looks, long runs and upkeep.",
                intro=["If you've settled on a wood fence, the next question is usually pine or cedar. Pressure-treated pine is the workhorse of Florida fencing. Cedar costs more and looks it. Here's how they compare out here, where fences run long and the ground stays damp half the year."],
                glance=["Treated pine: lower cost, built for ground contact", "Cedar: nicer grain, less shrinking and warping", "Posts are usually treated either way", "Long rural runs favor pine", "Both need sealing to last"],
                sections=[
                    ("What each wood is", [
                        "<strong>Pressure-treated pine</strong> is southern yellow pine that has had preservative forced deep into the wood to resist rot and termites. It's strong, widely available and the most affordable wood fence. <strong>Cedar</strong> gets its resistance naturally, mostly from the heartwood. It's lighter, smells great, and tends to stay straighter as it dries.",
                    ]),
                    ("Where it touches the ground", [
                        "The bottom of the posts is where wood fences fail in Florida. For that reason, we normally set treated posts rated for ground contact, even on a cedar fence. Cedar boards and rails then sit above the ground where they dry out between rains. It's the best of both: a cedar look with a post that's built for wet sand.",
                    ]),
                    ("Long runs and acreage", [
                        "On a big Hernando County parcel, a fence can run hundreds of feet, and the price difference adds up fast. Treated pine is usually the practical choice for long property lines, pastures and back fences. Many owners put cedar where it's seen up close, around the house, the patio or the front entry, and use pine everywhere else.",
                    ]),
                    ("Looks and movement", [
                        "Fresh treated pine often has a green or brown tint and arrives wet, so expect some shrinking, twisting and gaps as it dries over the first months. Cedar starts a warm reddish color, moves less and weathers to a silver gray if left alone. Either can be stained to the color you want once it's dry enough.",
                    ]),
                    ("Upkeep", [
                        "Neither wood is maintenance-free. Sealing or staining every few years slows graying, cracking and mildew on both. Keep sprinklers off the boards and soil away from the bottom. Our <a href=\"fence-care.html\">fence care guide</a> covers the routine.",
                    ]),
                ],
                faqs=[
                    ("Which one lasts longer here?", "With treated posts under both, the boards on either can last many years. In direct ground contact, treated pine usually outlasts cedar."),
                    ("Is cedar worth the extra cost?", "If the fence is close to the house and you care about the look, often yes. For long runs, most people choose pine."),
                    ("Will termites go after cedar?", "Cedar heartwood resists them better than untreated pine, but treated pine is specifically protected. That's another reason we use treated posts."),
                ],
                related=[R_WOOD, R_PRIVACY, R_CARE],
            ),
        },
    ),
}

# Guides on every site, listed on each site's /fence-guides/ hub after its own articles.
SHARED_GUIDES = [
    ("Pool Inspection Guide", "pool-fence-inspection-florida.html", "What an inspector checks on a pool barrier."),
    ("HOA Approval Guide", "hoa-fence-approval-guide.html", "What to send your HOA before you build."),
    ("Fence Care &amp; Easy Fixes", "fence-care.html", "Keep your fence in shape, and fix the small things."),
]

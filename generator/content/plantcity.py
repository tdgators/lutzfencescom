# -*- coding: utf-8 -*-
"""plantcityfences.com — its own look and its own words.

Voice: the working-town site. Plant City is an incorporated city in east Hillsborough with a
historic downtown, older in-town streets, Walden Lake, new subdivisions along the main roads and
farm, strawberry and cattle country all around it. The angle is "built for the job it does":
every fence here gets used hard (dogs that push, kids that swing on gates, cattle that lean,
trucks and trailers that pass through every day), so we plan it around that load, and the crew
shows up when we said it would. Direct, plain-spoken, a little blue-collar proud. Not Valrico's
back-porch-to-back-acre, not Dade City's county-seat "know the place", not Brooksville's rock and
acreage, not Zephyrhills' "which Zephyrhills", not Spring Hill's neighborly honest price.
Strawberries are mentioned only in passing, as common knowledge; no festival names or dates.

Permits: Plant City is incorporated (town 1885, city 1911 per Wikipedia), so inside the limits
permits go through the City of Plant City; unincorporated areas go through Hillsborough County.
No official City of Plant City fence rule was found online (Dec 2026), so nothing beyond the hedge
"we tell you what your address calls for and give you the diagram for any permit you submit" is said. Never name manufacturers or
quote numbers, heights or setbacks beyond the state pool law. Licensing and insurance wording must
match sites.py. Licensing covers Hillsborough, Pasco, Hernando, Pinellas and Polk (Dec 2026).

Town locations checked Dec 2026:
- Plant City: incorporated city in Hillsborough County (Wikipedia "Plant City, Florida").
- Knights: unincorporated community just north of Plant City on SR 39 at CR 582, settled in 1844
  by the Knight and Summerlin families (Wikipedia "Knights, Florida").
- Walden Lake: planned community annexed into the City of Plant City in the 1970s, 2,000+ homes;
  the Walden Lake Community Association LGNID is a dependent special district of the city
  (plantcitygov.com Walden Lake PD documents; OPPAGA LGNID review). Its golf courses have closed
  (city code-enforcement page "Former Walden Lake Golf Course"), so golf is not mentioned.
- Turkey Creek: rural unincorporated community about three miles west-southwest of Plant City
  (Wikipedia "Turkey Creek, Florida"; listed in Wikipedia's Hillsborough County communities).
- Hopewell: unincorporated community where SR 39 meets SR 60, south of Plant City (Wikipedia
  "Hopewell, Hillsborough County, Florida"; Plant City article puts it about 6 miles south via SR 39).
- Bealsville: unincorporated community south of Plant City near Horton Road and SR 60, founded
  after the Civil War by freed families who homesteaded the land (Wikipedia "Bealsville, Florida")."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Order matters: town_permit below has one entry per town index (6 entries, 6 towns). Plant City
# and Walden Lake (inside the city limits) are 0 and 2; the rest are unincorporated Hillsborough.
TOWNS = [
    ("Plant City", "plant-city"), ("Knights", "knights"), ("Walden Lake", "walden-lake"),
    ("Turkey Creek", "turkey-creek"), ("Hopewell", "hopewell"), ("Bealsville", "bealsville"),
]

AREA_LIST = "Plant City, Walden Lake, Knights, Turkey Creek, Hopewell, and Bealsville"

LOCAL_SECTION = dict(
    eyebrow="Built for the Load",
    title="We Ask What the Fence Has to Put Up With",
    intro="Around Plant City, a fence rarely just sits there. Something is always pushing on it, rubbing it, driving through it or climbing it, so that's where our planning starts.",
    cards=[
        ("Dogs That Test It", "A Lab that hits the boards at full speed, a terrier that digs, a hound that finds the one loose picket. We build the bottom edge, the height and the latch around the dog you actually own."),
        ("Stock That Leans", "Cattle push, horses rub and goats look for any gap. Post size, wire type and how the corners are braced all follow from the animals on the other side."),
        ("Gates That Get Used", "The gate at the end of a farm drive may swing a dozen times on a busy day. We hang it on posts heavy enough that it still closes square years from now."),
        ("Equipment Coming Through", "Mowers, trucks, trailers and the occasional tractor need room. We measure the widest thing you own and set the openings and turning space from there."),
    ],
)

COPY = dict(
    hero_lead="Privacy, farm, dog and pool fencing for Plant City and east Hillsborough, planned around the work each fence does and installed on the day we schedule.",
    why_local=("Owners Who Answer the Phone", "Tom &amp; Kate Donnelly own 76 FENCE Tampa, so a Plant City customer with a question reaches the people responsible for the job."),
    about_lead="Plant City Fences is how 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly, works in east Hillsborough.",
    about_story=[
        "Plant City Fences is a local name for 76 FENCE Tampa, a company Tom &amp; Kate Donnelly own and operate.",
        "We build for in-town lots, newer subdivisions, Walden Lake homes and the farm and pasture land surrounding the city.",
    ],
    service_areas_meta=f"Plant City Fences by 76 FENCE Tampa installs privacy, farm, dog, pool and gate fencing in {AREA_LIST}.",
    faq_lead="Straight answers for Plant City owners about replacing old fences, farm lines, gates, dogs, pools and permits.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Fences in {town} take a beating from sun, rain, dogs and daily traffic. {brand} plans each one around the hardest use it will see, not the easiest.",
        "{brand} builds in {town} for owners who expect a fence to do a job: hold the dog, stop the calves, screen the neighbors or let the truck through without a fight.",
        "Whether it's a tired wood privacy fence in {town} or a brand-new pool enclosure, {brand} sizes the posts, gates and hardware for how hard the fence will be worked.",
        "{brand} measures every {town} job on site, asks who and what will lean on the fence, and gives you an install date before any digging starts.",
        "Out around {town}, plenty of fences have to keep animals in and equipment moving. {brand} lays out gates where you actually drive and corners that stay tight.",
        "For a {town} property, {brand} starts with the practical questions: what's inside, what's outside, and what has to pass through the gate.",
    ],
    town_why=[
        "Tom &amp; Kate Donnelly own {brand}, and the same owners who sign the {town} quote are the ones who hear about it if something needs fixing.",
        "Workmanship on every {town} job is covered by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; the materials carry their makers' own coverage.",
        "{brand} serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and we confirm which office governs a {town} address before the price is locked.",
    ],
    town_permit=[
        "{town} is an incorporated city, so fence work inside its limits goes through the City of Plant City. Some addresses with a Plant City mailing label sit outside those limits in unincorporated Hillsborough County. We tell you what your address calls for and give you the diagram for any permit you submit.",
        "{town} lies in unincorporated Hillsborough County, so the county is the permitting authority there. Whether a permit is required depends on the fence and whether it encloses a pool; we tell you what your address calls for and give you the diagram for any permit you submit.",
        "{town} sits inside Plant City's limits, so the City of Plant City reviews fence permits there, and the community association has its own say on style and color, so we give you drawings for that approval too. We tell you what your address calls for and give you the diagram for any permit you submit.",
        "{town} is outside any city limits, which puts fence work under Hillsborough County. What's required depends on the project; we tell you what your address calls for and give you the diagram for any permit you submit.",
        "Fence work in {town} falls under Hillsborough County because the community isn't incorporated. We check what your address needs, including pool barriers, and give you the fence diagram for any permit you submit.",
        "{town} is an unincorporated part of Hillsborough County, so county rules apply rather than city ones. We tell you what your address calls for and give you the diagram for any permit you submit.",
    ],
)

THEME = dict(
    body_class="theme-rugged",
    fonts_href="https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@600;700&family=Manrope:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Zilla Slab', 'Rockwell', Georgia, serif",
        "--font-body": "'Manrope', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--head-spacing": "0",
        "--accent": "#a82337",
        "--accent-dark": "#1d3320",
        "--eyebrow": "#4b7326",
        "--alt-bg": "#f3f4ea",
        "--hero-eyebrow": "#f4aab4",
        "--hero-bg": "linear-gradient(135deg, #1d3320 0%, #2c4a26 55%, #5e1a26 100%)",
        "--btn-radius": "2px",
        "--section-pad": "68px",
    },
    hero="split",
    hero_image="hero/carrollwood-hero.webp",  # reused from carrollwood (AI scenery)
    hero_video="carrollwood-hero.mp4",
    home_sections=[
        ("local", False), ("services", True), ("why", False), ("process", True), ("neighborhoods", False),
        ("reviews", True), ("warranty", False), ("budget", True), ("faq", False), ("areas", True),
    ],
    detail_layout="longform",
    town_sections=["intro", "materials", "faq", "nearby"],
)

LICENSED = "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties; licensed and insured, carrying general liability and workers' compensation coverage for our crews."

CONTENT = {
    "labels": {"estimate": "Line Up a Free Quote", "glance": "The Main Points", "or_call": "or ring us at", "read_more": "See how it works &rarr;",
               "related_materials": "Materials to Weigh Against It", "related_styles": "Styles Built Nearby",
               "related_commercial": "More Business &amp; Farm Fencing", "related_other": "Other Jobs We Handle",
               "related_new": "Read This Next", "page_faq": "What Owners Ask Us",
               "modal_title": "Line Up Your Free Plant City Quote"},
    "trust": [
        ("Serving Five Counties", "Hillsborough, Pasco, Hernando, Pinellas &amp; Polk counties"),
        ("Built for Hard Use", "Dogs, stock, kids and trucks"),
        ("76 Weeks on Workmanship", '<a href="warranty.html">See the warranty</a>'),
        ("Owners on Call", "Tom &amp; Kate Donnelly"),
    ],
    "reviews": {"picks": ['craig', 'michael_c', 'margarita', 'gooch', 'michael_g', 'daniel'],
                "title": "Plant City Fences Reviews",
                "lead": "Google reviews left for 76 FENCE Tampa, the company that runs Plant City Fences.",
                "intro": "76 FENCE Tampa keeps two Google Business Profiles, one for its Lutz office and one for its Tampa office, each rated 5.0 stars. Here are a few of them; Google has the complete set.",
                "leave_title": "Did 76 FENCE Build Yours?",
                "leave_text": "A quick Google review tells other east Hillsborough owners what to expect from us. Every review gets read, and we're grateful for each one.",
                "cta_title": "Got a Fence That Needs Doing?",
                "cta_sub": "Line up a free quote and we'll come measure, then put the price in writing.",
                "meta_title": "Reviews | Plant City Fences by 76 FENCE Tampa",
                "meta": "Google reviews of 76 FENCE Tampa, the company behind Plant City Fences, plus a link to leave your own."},
    "financing": {"title": "Monthly Payments for a Plant City Fence",
                  "lead": "Wisetack financing for replacements, farm lines and new backyard fences.",
                  "intro": "Replacing a long run of old wood or fencing several acres is a big bill to pay at once. If monthly payments make it easier, ask about Wisetack financing when we come out, and weigh the offer against your written quote before you commit. Financing is subject to credit approval.",
                  "cta_title": "Bring Up Financing When We Measure",
                  "cta_sub": "Tell us you'd like to see payment options and we'll include them with your quote.",
                  "meta_title": "Plant City Fence Financing with Wisetack | Plant City Fences",
                  "meta": "Pay for a Plant City fence over time with Wisetack financing, subject to credit approval. Ask about it at your free quote visit."},
    "care": {"title": "Fence Upkeep for Plant City Properties",
             "lead": "Simple routines for fences that get pushed, rubbed, rained on and driven past.",
             "intro": "A fence that works for a living wears faster than one that only looks nice. A little attention a few times a year keeps it doing its job.",
             "local": {"title": "Working Fences Need Checking", "paragraphs": [
                 "On farm and pasture lines, walk the fence after heavy rain and after you move stock. Look for posts that have started to tip, wire that has gone slack where animals lean, and vines or brush pulling at the top. Catching it early is far cheaper than chasing cattle down the road.",
                 "On backyard fences, the weak points are the gate and the bottom edge. Tighten hinge screws, check that latches still catch, keep sprinkler spray and soil off the lowest boards, and fill any spot where a dog has started digging."]},
             "cta_title": "Something Sagging, Leaning or Loose?",
             "cta_sub": "We repair farm and backyard fences around Plant City, no matter who built them.",
             "meta_title": "Fence Care Around Plant City | Plant City Fences",
             "meta": "How to keep wood, vinyl, aluminum, wire and farm fences around Plant City working: line checks, gate adjustments and dig spots."},
    "footer_about": f"Plant City Fences (plantcityfences.com) is the Plant City website of 76 FENCE Tampa, part of the national 76 FENCE network. We install fences for homes, farms and businesses in {AREA_LIST}.",
    "cta": {"title": "What's Your Fence Up Against?", "sub": "Line up a free quote anywhere around Plant City. We'll measure, talk through the hard use and put the price in writing."},
    "warranty_box": {
        "eyebrow": "If It Fails, We Return",
        "title": "Covered for 76 Weeks After We Leave",
        "text": "Once the last post is set, the {issuer} {name} kicks in for {weeks} weeks ({approx}). Should {context} show an installation fault during that stretch (a post that loosens, a gate that won't shut square), our crew returns and corrects it free of charge. Product defects fall under each manufacturer's own warranty.",
    },
    "hoa_guide": {
        "title": "HOA Rules &amp; Your Plant City Fence",
        "lead": "How to tell whether an association or recorded restriction reviews your fence before the work starts.",
        "intro": "Plenty of Plant City-area land has no association at all, while Walden Lake and many newer subdivisions do. Here's how to find out where you stand and what a review committee usually wants to see.",
        "local": {
            "title": "Associations Around Plant City",
            "paragraphs": [
                "Walden Lake has a community association, and the newer neighborhoods along the main roads around the city usually come with written architectural standards. Get the current version from the association before picking a height, color or style, since older copies may have been revised.",
                "Farm parcels and older in-town lots often have no association, but a deed restriction can still exist. Check your closing documents. If a review is needed, we prepare the site drawing and product information for the application.",
            ],
        },
        "cta_title": "Need Paperwork for the Committee?",
        "cta_sub": "We'll put the drawing and product details together and book the install once you're approved.",
        "meta_title": "HOA Fence Approval in Plant City | Plant City Fences",
        "meta": "How Plant City-area owners can check HOA standards and deed restrictions and what to submit for fence approval.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Plant City Fences | Fence Company in Plant City, FL — 76 FENCE Tampa",
        "meta_description": "Privacy, farm and field fencing, driveway gates, dog and pool fences for Plant City, Walden Lake, Knights and east Hillsborough. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Plant City Fences · 76 FENCE Tampa",
            "h1": "Fences Built to Take a Beating",
            "lead": "Dogs that charge the boards, cattle that lean on the wire, trucks through the gate every morning. We plan around the hard use and show up on the day we schedule.",
            "cta": "Line Up a Free Quote",
            "badges": ["Farm, Field &amp; Backyard", "Gates for Trucks &amp; Tractors",
                       '<a href="warranty.html" style="color:inherit">Workmanship Backed 76 Weeks</a>', "Owner-Operated"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Plant City Calls Us",
            "title": "Sturdy Work and a Crew That Keeps Its Word",
            "intro": "Plant City Fences is 76 FENCE Tampa: owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed, Insured, On Record", LICENSED),
                ("Sized for Real Wear", "Gate posts, bracing and hardware are picked for how hard the fence gets used, not the lightest option that would pass."),
                ("A Date You Can Plan Around", "You get an install date in writing. If weather moves it, we call you, and we give you as much notice as we can."),
                ("Workmanship Covered 76 Weeks", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> backs the installation; the manufacturer backs the materials."),
                ("City Limits or County", "Part of Plant City is inside the city and part isn't. We tell you what your address calls for and give you the diagram for any permit you submit."),
                ("Pay Over Time", "Bigger jobs can be split into monthly payments with <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "East Hillsborough",
            "title": "Where We Build Around Plant City",
            "intro": "The city itself, Walden Lake, and the rural communities to the north and south. Pick one for local details.",
            "more": "Read local notes &rarr;",
        },
        "process": {
            "eyebrow": "Start to Finish",
            "title": "Measure, Price, Permit, Install",
            "intro": "No guesswork and no disappearing act. Here's what happens between your call and a finished fence.",
            "steps": [
                ("We Come Out and Measure", "We walk the line, note the dog, the stock and the vehicles, and ask what has gone wrong with the old fence."),
                ("You Get a Written Price", "Every run, gate and upgrade is listed with a price, so you can see exactly where the money goes."),
                ("We Help With the Paperwork", "City of Plant City or Hillsborough County, plus any association: we sort out who reviews it and give you the fence diagram to submit."),
                ("We Build on the Set Day", "The crew arrives when scheduled, installs, cleans up, and walks the finished fence and every gate with you."),
            ],
        },
        "services": {
            "eyebrow": "Fence Materials",
            "title": "What Holds Up Around Plant City",
            "intro": "Each material handles hard use differently. Here's how they stack up for yards, farms and everything between.",
            "more": "How it holds up &rarr;",
        },
        "styles": {
            "eyebrow": "Looks",
            "title": "Fence Styles Plant City Owners Choose",
            "intro": "Pick the look and tell us what the fence has to stand up to. We'll match a material to both.",
            "more": "Look closer &rarr;",
        },
        "reviews": {
            "eyebrow": "From Our Customers",
            "title": "What 76 FENCE Tampa Customers Say",
            "intro": "A few reviews from our Lutz and Tampa Google profiles, both rated 5.0 stars.",
        },
        "budget": {
            "eyebrow": "Where the Money Goes",
            "title": "Where a Plant City Fence Budget Goes",
            "intro": "Material is only part of the bill. The work the fence has to do moves the number just as much.",
            "button": "Check the Price Guide",
            "cards": [
                ("Pulling the Old Fence", "Many jobs here start by removing tired wood or rusted wire. Removal and hauling are priced on their own line so you can see them."),
                ("Stouter Posts at Gates and Corners", "Gates that swing all day and corners that hold tension on wire need stouter posts and bracing than a plain run."),
                ("Footage and Fence Type", "A long field line in wire and a short privacy run in vinyl cost very different amounts per foot. The mix decides the total."),
            ],
        },
        "pricing": {
            "eyebrow": "Ballpark Figures",
            "title": "Typical Costs in Plant City",
            "intro": "These figures fit a normal backyard. Farm and field work depends on footage, bracing and gates, so treat your written quote as the real number.",
            "button": "Check the Price Guide",
        },
        "gallery": {
            "eyebrow": "Our Usual Builds",
            "title": "Common Fences Around Plant City",
            "intro": "The materials we're asked for most, in town and out in the fields. Tap one for more.",
            "button": "Every Fence We Build",
            "tiles": [
                ("Wood Privacy", "wood", "wood-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"),
                ("Chain Link", "chain-link", "chain-link-fence.html"), ("Rail &amp; Board", "split-rail", "split-rail-fence.html"),
                ("Aluminum", "aluminum", "aluminum-fence.html"), ("Picket", "picket", "picket-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "No-Cost Quote",
            "title": "Tell Us What You're Fencing In (or Out)",
            "intro": "Dogs, kids, cattle, a pool, a nosy neighbor or a busy road. Give us the details and we'll come measure and send a written price.",
            "points": ["Hard use talked through on site", "Gate widths measured, not guessed", "City or county rules checked", "Itemized price in writing"],
        },
        "commercial": {
            "eyebrow": "Business &amp; Farm",
            "title": "Fencing for Shops, Yards and Working Farms",
            "intro": "We also build fences for storefronts, packing and storage yards, churches, schools and farm operations around Plant City.",
        },
        "diy": {
            "eyebrow": "Do-It-Yourself",
            "title": "Want to Build Some of It?",
            "intro": "Lots of farm owners run their own wire. We can help with the parts that are hardest to get right.",
            "tiles": [
                ("Materials at Contractor Cost", "Buy posts, wire, panels and hardware through us and put them up on your own schedule."),
                ("Holes Drilled for You", "We auger every post hole along your marked line, then you take it from there."),
                ("Layout and Shopping List", "On a paid visit we mark the line, size the gates and write out exactly what to buy."),
            ],
        },
        "areas": {
            "eyebrow": "Our Territory",
            "title": "Plant City, Walden Lake &amp; the Country Around Them",
            "intro": "We work across east Hillsborough County, from downtown Plant City out along the farm roads.",
        },
        "faq": {"eyebrow": "Questions", "title": "What Plant City Owners Ask"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Plant City Fences",
        "lead": "A locally owned fence company working in Plant City and east Hillsborough, run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Our Company",
        "story_title": "Fences for a Town That Works",
        "story": [
            f"Plant City Fences is a local name for 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and a member of the national 76 FENCE network. We build and repair fences in {AREA_LIST}.",
            "Plant City has a historic downtown and older streets, a long-established community in Walden Lake, new subdivisions going up along the main roads, and farmland all around, with strawberry fields, cattle pasture and horse property. What ties it together is that people here put their fences to work. We design for that: posts and gates heavy enough for daily use, layouts that let the equipment through, and bottoms that keep the dog in.",
            "From the 76 FENCE network we get tested building methods and a steady flow of materials. From local ownership you get Tom or Kate on the phone, and a crew that pulls up on the morning we scheduled.",
        ],
        "owners_eyebrow": "Who Runs It",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom's first career was two decades and then some in finance and banking technology, where he worked as a principal engineer and ran teams on several continents. Systems that carry real load taught him to look for the weak point first, which is exactly how he sizes a gate post or a corner brace today.",
        "kate": "Kate put in over twenty years as an intelligence analyst for the federal government, and she has a master's degree. Here she runs the calendar, keeps track of permits and HOA approvals, and calls customers with updates so nobody is left wondering when the crew arrives.",
        "cta_title": "Have Us Come Measure",
        "cta_sub": "Line up a free quote and talk through what your fence needs to handle.",
        "meta": "Plant City Fences is 76 FENCE Tampa, owned by Tom and Kate Donnelly, building farm, backyard, dog, pool and gate fencing in Plant City, Walden Lake, Knights and nearby.",
    },
    "areas": {
        "title": "Plant City Service Area",
        "lead": f"Backyard, farm, dog, pool and gate fencing in {AREA_LIST}.",
        "h2": "Towns and Communities We Reach",
        "intro": "Pick a community to see whether the city or the county handles fence permits there. Nearby but not on the list? Give us a call.",
    },
    "contact": {
        "title": "Get a Free Quote",
        "lead": "Tell us what the fence has to handle and roughly where it goes, and we'll set a time to come measure.",
        "side_html": "<div class=\"divider\"></div><h3>Useful Details to Send</h3><p>The rough length of fence, what it has to hold in or keep out, and the widest vehicle or implement that will use the gate. If you know whether you're inside Plant City limits, mention it. A survey helps on larger parcels.</p><h3>Replacing an Old Fence?</h3><p>Tell us what failed: rotted posts, a sagging gate, boards pushed out by the dog. Knowing what broke tells us what to build stronger.</p>",
    },
    "faq": {
        "title": "Plant City Fences FAQ",
        "lead": "Replacements, farm and field fence, gates, dogs, pools and permits.",
        "cta_title": "Didn't See Your Question?",
        "cta_sub": "Call and ask. We'll give you a straight answer even if you're not ready to build yet.",
    },
    "faqs": [
        ("Do you handle both backyard fences and farm fencing?",
         "Yes. One week it's a privacy fence in a newer subdivision, the next it's a cross fence splitting a pasture. Either way we start by asking what the fence has to withstand, then build to that."),
        ("Is your company licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, with general liability and workers' compensation. We'll send a certificate of insurance on request."),
        ("Who issues fence permits in Plant City?",
         "That depends on the exact address. Inside city limits, including Walden Lake, permits go through the City of Plant City. Outside them, Hillsborough County is the authority, even when the mailing address reads Plant City. We tell you what your address calls for and give you the diagram for any permit you submit."),
        ("My wood fence is rotting at the bottom. Repair or replace?",
         "If only a few boards or one post have gone, repair is fine. When posts are soft along a whole run or the fence leans in several spots, replacing it costs less in the long run. We'll tell you which after we look."),
        ("What works for a cross fence or field fence?",
         "Woven field fence or wire on wood or steel posts, with braced corners and gates where you move animals or equipment. Tell us what's grazing and we'll suggest the wire and post spacing."),
        ("What should I use around horses?",
         "Something they can see and won't tangle in, such as board, rail or tight-mesh wire. Barbed wire is a poor choice around horses. We'll go over options on site."),
        ("How wide should my driveway or farm gate be?",
         "Wide enough for the biggest thing you'll pull through, plus room to swing in. We measure your truck, trailer or tractor during the visit and set the posts to carry the gate's weight."),
        ("What fence stops a dog that digs or jumps?",
         "For diggers, we bury wire along the inside of the line. For jumpers, we go taller and avoid anything the dog can use as a step. Tell us the breed and what it has already escaped from."),
        ("Which fence should go around my pool?",
         "Aluminum if you want to see through it, vinyl if you want privacy. Either way, gates must close and latch by themselves under Florida's pool barrier law."),
        ("Which fence holds up best with the least care?",
         "Vinyl and aluminum need almost none. Wood needs sealing or staining every few years, and farm wire needs walking and tightening now and then."),
        ("What's covered by the workmanship warranty?",
         "The <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers problems caused by our installation. Material defects fall under the manufacturer's warranty."),
        ("Can I pay for the fence over time?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> when we come out. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types We Install Around Plant City",
        "lead": "Options for in-town lots, Walden Lake yards, new subdivisions and working farm land.",
        "meta": "Wood, vinyl, aluminum, chain link, rail, composite and more: the fence types 76 FENCE Tampa installs in Plant City, Walden Lake, Knights and Turkey Creek.",
        "label": "{cat} &middot; Plant City",
        "intro_html": "<p class=\"hub-intro\">For backyards, wood and vinyl privacy do most of the work, with aluminum around pools. On farm land, rail, board and wire handle the long runs and chain link covers dog runs, barns and equipment areas. Choose a type for the details.</p>",
        "tiles": [("Wood", "wood", "wood-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "What Fences Cost Around Plant City",
        "lead": "Rough ranges for a typical backyard, plus what changes the price on farm land and replacements.",
        "intro_html": "<p style=\"max-width:760px\">The table covers an average residential yard. Removing an old fence, wire for pasture and heavy gates are priced separately, and your written quote breaks each of those out.</p>",
        "factors": [
            ("Pulling Out What's There", "Pulling and hauling away an existing fence is its own line item, and it depends on how long and how buried the old posts are."),
            ("Gate and Corner Posts", "Openings that get heavy daily use and wire corners under tension need larger posts and bracing."),
            ("Mix of Fence Types", "Most farm properties combine a backyard fence near the house with wire or rail farther out, each priced by the foot."),
        ],
        "cta_title": "Get a Price for Your Property",
        "cta_sub": "We'll come measure, ask what the fence has to handle and send an itemized quote.",
        "meta": "Typical fence prices in Plant City, FL by material and yard size, plus what changes costs for farm fencing, gates and old-fence removal.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "How each material stands up to dogs, livestock, weather and daily use.",
        "intro": ["We pick materials by what the fence has to endure. Privacy around a backyard, wire across a pasture and aluminum around a pool all face different kinds of wear. Here's where each one earns its place around Plant City."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Privacy that shrugs off sun, rain and sprinklers.",
            "meta": "Vinyl privacy fence installation in Plant City, Walden Lake and Knights.",
            "intro": ["Vinyl doesn't rot, doesn't need paint and doesn't give a termite anything to eat. For owners tired of replacing wood every several years, it's the usual next step, and it's common in Walden Lake and the newer subdivisions."],
            "sections": [
                ("With big dogs", ["A large dog that throws itself at the fence can pop a vinyl board loose if the panels are lightweight. We use sturdy panels and set posts so the fence can take repeated hits."]),
                ("HOA color and height rules", ["Associations often set the allowed colors and heights. We check before quoting so the fence you pick is one they'll approve."]),
            ],
            "glance": ["Nothing to paint", "Won't rot or feed termites", "Strong panels for big dogs", "HOA colors available"],
        },
        "aluminum-fence": {
            "tagline": "See-through, rust-free fencing for pools, fronts and small dogs.",
            "meta": "Aluminum fence installation in Plant City and Walden Lake.",
            "intro": ["Aluminum gives an open, finished look and won't rust in Florida rain. It's the go-to for pool enclosures and front yards, and with tighter pickets at the bottom it keeps small dogs home."],
            "sections": [
                ("Around the pool", ["Every aluminum pool barrier we build gets gates that swing shut and latch on their own, meeting Florida's pool barrier law."]),
                ("Little dogs", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add short pickets near the ground so small breeds can't slip between the bars."]),
            ],
            "glance": ["Rust-proof", "See-through", "Gates rated for pools", "Small-dog bottom option"],
        },
        "wood-fence": {
            "tagline": "Privacy boards, pickets and farm board fence.",
            "meta": "Wood privacy, picket and board fence installation in Plant City and Turkey Creek.",
            "intro": ["Wood is still the most common fence we replace around Plant City, and plenty of owners want wood again. Done right, with good posts and a finish, it gives solid privacy and a natural look, and board fence remains a classic for paddocks."],
            "sections": [("Making wood last", ["Most failed wood fences we tear out rotted at the ground first. We set posts properly, keep boards off the soil, and recommend sealing early, then every few years after."])],
            "glance": ["Privacy, picket or board", "Paint or stain", "Posts set to resist rot"],
        },
        "composite-fence": {
            "tagline": "The look of wood without the rot or the staining.",
            "meta": "Composite fence installation in Plant City and Walden Lake.",
            "intro": ["Composite looks like a wood fence but doesn't rot at the bottom, warp in the heat or need a new coat of stain. It costs more up front, which pays off for owners who never want to deal with a failing wood fence again."],
            "sections": [
                ("Where we suggest it", ["Composite makes the most sense around patios and pools in town and in Walden Lake, where the fence is seen every day. For long farm runs, rail or wire does the job for much less."]),
            ],
            "glance": ["Wood grain without wood", "No rot at the ground", "Never needs stain", "Shines close to the house"],
        },
        "chain-link-fence": {
            "tagline": "Tough, affordable fencing for dog runs, barns and back lines.",
            "meta": "Chain link fence installation in Plant City, Knights and Hopewell.",
            "intro": ["Chain link is hard to beat for cost and toughness. It's what we use for dog runs, barn and equipment yards, and long back property lines where looks matter less than function."],
            "sections": [("Coated mesh", ["Black or green vinyl-coated chain link blends into fields and tree lines better than bare galvanized, and it's easier on dogs that rub against it."])],
            "glance": ["Low cost per foot", "Takes hard use", "Black or green coating"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Heavy ornamental steel for entrances and security.",
            "meta": "Ornamental steel fence and gate installation in Plant City.",
            "intro": ["Powder-coated ornamental steel is the strongest decorative fence we install. It's a common pick for farm and ranch entrances, gated driveways and businesses that need a strong but presentable perimeter."],
            "sections": [
                ("Entrances that last", ["On a farm drive, a steel gate between solid columns marks the entrance and stands up to years of trucks and trailers. In town, the same material gives a property a firm edge without blocking the view."]),
            ],
            "glance": ["Powder-coated steel", "Drive gates to match", "Strong and good-looking"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "From backyard privacy to rail along a field, these are the styles we put up most around Plant City."},
    "styles": {
        "privacy-fence": {"desc": "Solid panels that block the view and stop the dog from seeing what to bark at.", "tagline": "Your yard, out of sight.", "meta": "Privacy fence installation in Plant City and Walden Lake.", "intro": ["A privacy fence blocks the view from the road and the neighbors and gives a dog less to react to. It's the fence most often replaced in Plant City's established neighborhoods."],
                          "sections": [("Replacing an old one", ["When we swap out a worn privacy fence, we set new posts rather than reusing old ones, and we can switch you to vinyl or composite if you're finished with rot."])], "glance": ["Wood, vinyl or composite", "Common replacement job"]},
        "semi-privacy-fence": {"desc": "Boards with small gaps: screening with airflow.", "tagline": "Blurs the view, lets air in.", "meta": "Semi-privacy fence installation in Plant City.", "intro": ["Leaving narrow gaps between boards cuts the view while letting air and light through, which helps on hot afternoons and in gardens."],
                               "sections": [("Gardens and side yards", ["Owners with vegetable gardens like the way sun still reaches the beds. It also handles wind a bit better than a solid wall, since the air has somewhere to go."])], "glance": ["Lets the breeze through", "Vinyl or wood"]},
        "horizontal-fence": {"desc": "Boards run sideways for a modern look.", "tagline": "Straight lines, newer homes.", "meta": "Horizontal fence installation in Plant City.", "intro": ["Horizontal boards give newer homes a clean, modern edge, and they look sharp along a patio or pool deck."],
                             "sections": [("Before you choose it", ["Horizontal fences need firm posts and careful spacing so long boards don't sag. In association neighborhoods, the style isn't always permitted, so we check first."])], "glance": ["Contemporary lines", "Check HOA rules"]},
        "picket-fence": {"desc": "Spaced pickets for front yards, gardens and older homes.", "tagline": "A front yard with an edge.", "meta": "Picket fence installation in Plant City.", "intro": ["A picket fence suits Plant City's older streets near downtown and marks a front yard without hiding the house. We build it in wood, vinyl or aluminum."], "sections": [], "glance": ["In wood, vinyl or aluminum", "Front yards and gardens"]},
        "split-rail-fence": {"desc": "Open rail fence that marks the land and keeps the view.", "tagline": "Mark the line, keep the view.", "meta": "Split rail fence installation in Plant City, Knights and Bealsville.", "intro": ["Rail fence along a farm road shows where your land starts without walling it off. It's a natural fit for the country parcels north and south of the city."],
                             "sections": [("Adding mesh", ["On its own, rail won't stop a dog or a calf. Wire mesh fastened to the inside turns it into a working enclosure without changing how it looks from the road."])], "glance": ["Country look", "Wire mesh optional"]},
    },

    "commercial_hub": {
        "title": "Business, Farm &amp; Institutional Fencing",
        "lead": "Perimeters, yards and pasture lines for Plant City companies, farms, churches and schools.",
        "intro": "Plant City runs on businesses that move product and equipment, and their fences take a pounding. We put up storefront and office frontage, storage and packing yard perimeters, church and school grounds, and long stretches of field and cross fence on working farms. Proposals itemize every stretch and opening, so a manager, owner or board knows precisely what's included. Crews work around shift changes, the school calendar and the farm's own routine. Whether the job is a short decorative line downtown or a pasture boundary with a heavy gate at the county road, it starts the same way: someone comes out, measures it and asks what the fence will be up against.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Perimeters and heavy gates for yards, lots and farm operations.", "tagline": "Built for traffic and equipment.", "meta": "Commercial and farm perimeter fencing in Plant City.", "intro": ["Chain link, steel and wire perimeters with heavy gates for contractor yards, storage lots and farm headquarters."],
                               "sections": [("Gates that take the traffic", ["Trucks, forklifts and trailers in and out all day are hard on a gate. We size openings around the largest vehicle on the site and set heavier posts and bracing at every one."])], "glance": ["Gates built for trucks", "Openings sized to vehicles"]},
        "security-fencing": {"desc": "Fences and gates that control who gets in.", "tagline": "Keep the site locked down.", "meta": "Security fencing in Plant City.", "intro": ["Ornamental steel and chain link security fencing with strong locks and hardware for sites that need limited access."],
                             "sections": [("Fit the location", ["A downtown business and a rural equipment yard both need security, but they shouldn't look the same. We choose a style suited to the street and hardware suited to the risk."])], "glance": ["Controlled access", "Look suited to the site"]},
        "hoa-fencing": {"desc": "Entrance, amenity and perimeter fencing for associations.", "tagline": "Neighborhood-scale fencing.", "meta": "HOA fencing in Plant City-area neighborhoods.", "intro": ["We price and build entrance, amenity and perimeter fencing for associations, with proposals laid out for board review."],
                        "sections": [("New and established communities", ["Whether it's an older community replacing a worn perimeter or a new subdivision fencing its pond and pool, we break each piece out in the proposal so the board can approve it all at once or in stages."])], "glance": ["Itemized for the board", "Phased work possible"]},
        "dumpster-enclosures": {"desc": "Screened, gated enclosures for dumpsters and service areas.", "tagline": "Hidden from view, open to the truck.", "meta": "Dumpster enclosures in Plant City.", "intro": ["We build enclosures that screen containers from customers and the street and stand up to daily use."],
                                "sections": [("Made for daily pickups", ["Gates are wide enough for the collection truck to reach the container, and hinges and drop rods are heavy enough to survive being slammed every day. The finish can match your building."])], "glance": ["Wide service gates", "Heavy hinges"]},
    },
    "other": {
        "fence-repair": {"tagline": "Get a damaged fence working again.", "meta": "Fence repair in Plant City.", "intro": ["Leaning posts, dragging gates, broken boards and loose wire can usually be fixed, whoever built the fence."],
                         "sections": [("Yard and farm repairs", ["In backyards, we often replace rotted posts or rehang a gate so it latches again. On farms, it's usually a failed corner brace or wire pushed down by cattle, and we rebuild the brace and tighten the line."])], "glance": ["Posts, gates, boards, wire", "Whoever built it"]},
        "fence-staining": {"tagline": "Protect wood from sun and rain.", "meta": "Fence staining in Plant City.", "intro": ["Stain or sealer slows the graying, cracking and rot that Florida weather brings to wood fences and board fence."],
                           "sections": [("How often", ["New wood should get its first coat once it has dried out, then a fresh coat every few years. We'll tell you when yours is due and whether stain or paint suits it better."])], "glance": ["Stain, sealer or paint", "Timing advice"]},
        "artificial-grass": {"tagline": "Turf where dogs and shade beat real grass.", "meta": "Artificial grass installation in Plant City.", "intro": ["Synthetic turf covers dog runs, shady spots and worn paths where grass won't grow, and it never needs mowing."],
                             "sections": [("Dog runs", ["Combined with a new dog fence, turf ends the mud and keeps the run clean. We plan the base so it drains properly."])], "glance": ["No mud", "Drains well"]},
        "diy-fence": {"tagline": "Support for owners who'd rather build it themselves.", "meta": "DIY fence help in Plant City.", "intro": ["Contractor-cost materials, drilled post holes and layout visits for owners doing some or all of the work themselves."],
                      "sections": [("Farm owners building their own", ["Many farm owners like to run their own wire. We can supply posts and hardware, drill the holes, or set only the corner and gate posts, which carry the most load and are hardest to get right."])], "glance": ["Contractor cost", "Corner and gate posts set"]},
        "retaining-walls": {"tagline": "Hold the soil and steer the water.", "meta": "Retaining walls in Plant City.", "intro": ["Where a yard changes height, a retaining wall keeps soil in place and directs runoff, so the fence above it stays solid."],
                            "sections": [("Heavy rain", ["Summer downpours can wash soil out from under a fence on a slope. A low wall levels the fence line and keeps the ground around the posts where it belongs."])], "glance": ["Stops washouts", "Steady fence line"]},
    },
    "towns": {
        "title": "Fence Company in {town}, FL",
        "lead": "Backyard, farm, dog, pool and gate fencing for {town} from 76 FENCE Tampa.",
        "materials_eyebrow": "Options",
        "materials_title": "What We Install in {town}",
        "nearby_title": "More Communities Close By",
        "faq_title": "{town} Fence FAQ",
        "cta_title": "Get a {town} Quote",
        "cta_sub": "We'll come measure, talk through what the fence needs to handle and send a written price.",
        "meta_title": "{town} Fence Company | Plant City Fences by 76 FENCE Tampa",
        "meta_description": "Fencing in {town}, FL: privacy, farm, dog, pool and driveway gate work from 76 FENCE Tampa. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", built for {town} use.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy that won't rot",
            "wood-fence": "Wood privacy, picket and farm board",
            "aluminum-fence": "Aluminum for pools and small dogs",
            "chain-link-fence": "Chain link for dog runs and barns",
            "composite-fence": "Composite with a wood finish",
            "steel-wrought-iron-fence": "Ornamental steel and drive gates",
        },
        "faq_picks": [2, 0, 4, 6],
        "notes": {
            "plant-city": "Plant City is an incorporated city in east Hillsborough County, first incorporated as a town in 1885, with a historic downtown, older in-town streets and farmland around it that is known for strawberries. Many addresses that say Plant City are outside the city limits in unincorporated Hillsborough County, which changes who reviews the permit.",
            "knights": "Knights is an unincorporated community just north of Plant City along State Road 39, where it meets County Road 582. It was settled in the 1840s, and today it's mostly rural homes and acreage where farm fencing and wide gates are common.",
            "walden-lake": "Walden Lake is a large planned community inside the Plant City limits, with thousands of homes and an active community association. Fence work there is usually replacing older privacy fences, with association guidelines in play.",
            "turkey-creek": "Turkey Creek is a rural unincorporated community a few miles west-southwest of Plant City. Larger lots, livestock and long property lines make field fence, rail and farm gates typical requests.",
            "hopewell": "Hopewell is an unincorporated community south of Plant City where State Road 39 meets State Road 60. Properties there tend to be rural, with pasture, horses and long drives.",
            "bealsville": "Bealsville is an unincorporated community south of Plant City near State Road 60, founded after the Civil War by freed families who homesteaded the land. Homes sit on country parcels where farm fence, dog yards and gates are the usual work.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool enclosures for Plant City homes that pass inspection and survive the dog.",
        intro=["The state's pool barrier rules apply equally to a Walden Lake backyard and a pool behind a farmhouse. The difference is everything else that fence has to cope with: dogs, visiting kids, lawn equipment, a gate that swings all summer."],
        local=("One fence, several jobs", [
            "In town and in the subdivisions, the pool enclosure usually is the backyard fence. That means it holds the dog, keeps neighborhood kids out and still has a pool-rated latch on every opening. Behind a farmhouse, we wrap just the pool, because cattle wire and farm gates were never meant to stop a toddler. City lot or county parcel, we tell you what your address calls for and give you the diagram for any permit you submit.",
        ]),
        cta_title="Pool Going In? Get the Fence on the Calendar",
        cta_sub="We'll measure, line up the barrier with your pool builder's schedule and quote it in writing."),
    "pool-fence-inspection-florida": dict(
        tagline="A pre-inspection walk-through for pool barriers around Plant City.",
        intro=["Who shows up to inspect depends on the address: the City of Plant City inside the limits, Hillsborough County outside them. Either way the barrier is judged against the same state statute, so run through these checks several days out."],
        local=("Where local barriers come up short", [
            "Old wood privacy fences drafted into pool duty are the usual culprit. Boards shrink and leave gaps, the bottom edge rides high over sunken soil, and the gate has to be pushed shut by hand. On farm lots, a barrier that joins a wire pasture line tends to fail at the join. And our summer storms can scour dirt from beneath the bottom rail on any property.",
        ]),
        cta_title="Want a Second Set of Eyes First?",
        cta_sub="We'll walk your barrier with you and fix whatever would hold up the inspection."),
    "fence-gates": dict(
        tagline="Gates for Plant City yards and farms that open and shut the same way every time.",
        intro=["No piece of a fence works harder than the gate. Kids hang off it, wind catches it, mowers clip it, and on a farm it might swing many times before lunch. We size every part of it for that kind of use."],
        local=("Farm gates", [
            "Out on pasture, the post a gate hangs from carries the whole load, so ours are heavier than the line and braced against the pull. Latches are picked so a curious steer or horse can't work them loose, and openings go where the tractor and the trailer actually travel. Backyard gates get heavy-duty hinges and a frame that keeps them square.",
        ]),
        cta_title="Gate Dragging or Too Narrow?",
        cta_sub="Tell us what goes through it and we'll build one that fits and stays level."),
    "driveway-gates": dict(
        tagline="Entrance gates for farm drives, acreage and homes around Plant City.",
        intro=["On the farm roads ringing Plant City, the drive gate holds the livestock and marks the property. Closer in, it gives a home some privacy and a proper front."],
        local=("Built for farm traffic", [
            "A farm entrance sees feed trucks, horse trailers and the tractor, so we size posts and hinges for the weight and the daily cycling, and we keep the gate deep enough off the road that a rig can pull in completely before it opens. When power is a long trench away, a solar operator can handle the job, and we build the gate ready for one.",
        ]),
        cta_title="Planning a New Entrance?",
        cta_sub="We'll measure the drive and the rig you pull, then quote the gate and any opener separately."),
    "dog-fence": dict(
        tagline="Dog fencing for Plant City backyards and farm properties.",
        intro=["Nothing tests a backyard fence like a determined dog. It leans, digs, jumps and waits for the gate to be left open. Out in the country it also has cattle, rabbits and open fields calling it."],
        local=("Dogs on farm land", [
            "Out on a farm, keeping a dog inside every pasture line is a losing battle; wire meant for cattle has gaps a dog walks through. A dedicated pen or yard off the back porch works far better. Depending on the dog, we build that in coated chain link, wood, vinyl, or puppy-picket aluminum, with a wire apron under the dirt if it digs.",
        ]),
        cta_title="Tired of Chasing the Dog?",
        cta_sub="Tell us the breed and how it gets out, and we'll build a fence it can't beat."),
    "puppy-picket-fence": dict(
        tagline="Aluminum with tighter bottom pickets for Plant City's small dogs.",
        intro=["A puppy picket fence is ordinary-looking aluminum with extra short pickets packed into the lower section. Little dogs can't slip through, and the fence stays open and easy to see past."],
        local=("Where it fits best", [
            "We install a lot of it in Walden Lake and the newer neighborhoods along the main roads, where associations tend to favor open fencing, and around pools where owners want to keep an eye on the water. We confirm the association's rules before ordering, and the gates get the same tight bottom so they're not the way out.",
        ]),
        cta_title="Small Dog, Big Escape Plans?",
        cta_sub="We'll measure the yard and quote puppy picket panels and matching gates."),
    "fence-replacement": dict(
        tagline="Tear-out and replacement for tired fences on Plant City homes and farms.",
        intro=["Posts rotted off at the dirt, boards the dog has punched out, field wire gone slack and rusty. When a fence gets to that point, replacing it is a chance to fix whatever made it fail."],
        local=("Fixing what failed", [
            "Before we quote, we look at how the old fence died. Rotted posts get replaced with better-set ones, panels a big dog broke get swapped for stronger ones, and a gate that sagged gets a heavier post. On farm property we can shift openings to match how you use the land now. Removal and hauling are a separate line on the quote.",
        ]),
        cta_title="Ready to Pull the Old One Out?",
        cta_sub="We'll look at what failed, measure, and send a written price for tear-out and the new fence."),
    "hurricane-fence-repair": dict(
        tagline="After-storm fence repair across Plant City, from backyards to pasture.",
        intro=["Once a storm passes, start with the fences that protect people and animals: any pool enclosure first, then livestock and dog fencing, and the rest after that."],
        local=("What usually does the damage", [
            "Around Plant City the big losses tend to come from oaks and pines coming down across the line rather than wind on its own. We cut the debris clear, set new posts where they snapped and restore the wire or panels so stock and pets are contained again. Take pictures before anything gets moved so your insurer can see it.",
        ]),
        cta_title="Storm Take Out Your Fence?",
        cta_sub="Call with what's down and whether animals or a pool depend on it."),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Fla. Stat. 515.29", "Pool-only enclosure on farm lots", "Self-latching gates that swing shut", "Your pick of aluminum, vinyl or wood", "Holds the dog too"],
        sections=[
            ("The state's barrier rules", [f"A residential pool barrier in Florida must stand at least 4 feet tall measured from the outside, completely surround the pool, have no opening a young child could squeeze through or use to climb, and be placed back from the water's edge ({LAW}). Gates have to open outward from the pool and close and latch without help, with the release placed where a small child can't reach it."]),
            ("Coordinating with the pool crew", ["Give us your pool contractor's expected finish date. We'll book the enclosure so it's in before the final inspection, and get you the drawing for any HOA application early."]),
            ("Which material", ["Aluminum leaves sight lines to the water, vinyl screens the pool from neighbors, and wood fits a traditional house. Every option has to present a smooth, unclimbable face on the outside."]),
        ],
        faqs=[("Does cattle wire count as a pool barrier?", "No. Field wire and farm gates don't meet the rules, so we fence the pool by itself."),
              ("How early should I book?", "Once the pool builder sets a completion date, so the final inspection isn't waiting on us."),
              ("Are there choices other than fencing?", f"For new pools, the statute also recognizes options like approved covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gate self-closes from any angle", "48 inches on the outside", "Nothing to crawl under", "No ladders nearby", "House doors handled"],
        sections=[
            ("Where this list comes from", [f"The checks here are drawn from Florida's pool barrier statute ({LAW}). Inspectors also work from the building code, so use this list to get ready rather than as a guaranteed pass."]),
            ("The gate", ["Crack the gate a few inches and release it. Then swing it wide and release it. It must close and latch by itself both ways, swing outward from the pool, and have the latch mounted above a small child's reach."]),
            ("Height and clearance", ["Check the 4-foot height from the outside at the barrier's lowest point, and walk the bottom looking for soil that has washed out under the rail."]),
            ("Anything climbable", [f"Equipment pads, AC condensers, woodpiles and lawn chairs pushed against the fence may be treated as a way over. House doors that lead to the pool need an approved safety measure ({FEAT})."]),
        ],
        faqs=[("Can an older privacy fence pass?", "Only with no gaps, no footholds and gates that are pool-rated."),
              ("What gets written up most?", "A gate that sometimes fails to latch on its own."),
              ("Can you look it over before the inspector comes?", "Yes. Schedule a visit and we'll check it together.")]),
    "fence-gates": dict(
        glance=["Opening sized to the machine", "Braced hanging posts", "Stock-proof latches", "Single, double or farm", "Hinges for heavy cycling"],
        sections=[
            ("How wide to go", ["Foot traffic and wheelbarrows need a walk gate; a riding mower needs something wider; trucks, trailers and tractors need a double or farm gate. We measure the actual equipment, not a guess."]),
            ("Keeping it from sagging", ["Wood and vinyl gates are built on a metal frame, and the hanging posts are bigger and buried deeper than the rest of the line."]),
            ("Latching", ["Pools and animals both call for self-closing hinges and a positive latch. Pool gates must also swing outward, away from the water."]),
        ],
        faqs=[("Can a gate be cut into my existing fence?", "Most of the time."),
              ("Why does my gate scrape the ground?", "Typically a post that's too light or too shallow, or a gate built without a frame."),
              ("Which latch keeps horses and cattle in?", "A style they can't lift or slide with their lips or noses; we'll match it to your animals.")]),
    "driveway-gates": dict(
        glance=["Swing or rolling slide", "Pull-off space before the gate", "Posts ready for automation", "Solar when power is far", "Styled to the fence line"],
        sections=[
            ("Which kind of gate", ["Swinging gates want a level, open area to sweep through. Where the drive climbs, there's no space behind the opening, or the span is extra wide, a sliding gate that rolls along the fence line usually works better."]),
            ("Space to get off the road", ["We set the gate deep enough into the drive that a pickup, or a pickup with a stock trailer, sits clear of traffic while the gate cycles."]),
            ("Adding an operator", ["Automation is priced as its own item: the operator, the safety sensors and the power supply. Any automatic gate we install must comply with the UL 325 standard."]),
        ],
        faqs=[("Could I automate it down the road?", "Yes, provided the posts and gate were built to carry an operator."),
              ("Will a solar opener keep up?", "In many cases, particularly where trenching power out to the gate would be costly."),
              ("Do HOAs review driveway gates?", "Most planned communities do.")]),
    "dog-fence": dict(
        glance=["Sized to the breed", "No gaps at ground level", "Wire apron for diggers", "Latches a nose can't lift", "A pen of its own on farms"],
        sections=[
            ("Getting the height right", ["A beagle and a shepherd need very different fences. Bring up the breed, its weight and anything it has cleared before, and we'll pick a height it won't beat."]),
            ("Down at the dirt", ["In aluminum, puppy picket closes the bottom spacing. For a dog that tunnels, we lay an apron of wire just under the soil on the yard side, so digging hits metal instead of daylight."]),
            ("The gate is the weak spot", ["Most escapes are an open gate, not a broken fence. Spring-loaded hinges pull it closed and a latch set out of paw and nose range keeps it that way."]),
        ],
        faqs=[("What height for a big, athletic dog?", "Taller than you'd use for a small one, set by the dog in front of us."),
              ("Is fencing the whole farm for the dog worth it?", "Seldom. A pen near the house holds better and costs far less."),
              ("Can dig protection go on a fence I already have?", "Generally, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Extra pickets in the bottom section", "Reads as standard aluminum", "Common in HOAs and around pools", "Gates built the same way", "Rust-proof"],
        sections=[
            ("What makes it different", ["Each panel carries short pickets set between the full-length ones across the lower part. Above that, the spacing is normal; below it, where a small dog pokes its head, the gaps are cut roughly in half."]),
            ("Dogs it's meant for", ["Puppies and small breeds. A climber or a jumper will go over it, and those dogs need a taller fence or another material."]),
            ("Don't forget the gate and the ground", ["A gate without the same bottom pickets and a spring hinge becomes the exit. We keep the bottom rail tight to the grade and can bury wire for diggers."]),
        ],
        faqs=[("Do HOAs approve it?", "Generally, wherever open aluminum is allowed, since from the road it looks the same. We check first."),
              ("Can you retrofit my current aluminum fence?", "Sometimes. Text or email a photo and we'll tell you."),
              ("Is it pricier than regular aluminum?", "A little, for the added pickets. The written quote shows the difference.")]),
    "fence-replacement": dict(
        glance=["Old fence pulled and hauled", "Fresh posts, set right", "Openings moved if useful", "Chance to change materials", "Tear-out priced separately"],
        sections=[
            ("Patch it or start over?", ["One bad post or a handful of boards is a repair. When a whole stretch is leaning or the wire is failing up and down the line, a new fence is the better spend."]),
            ("How the job runs", ["Measure and quote, then any HOA approval and permit, then tear-out and the new install, typically on consecutive days."]),
            ("A good time to upgrade", ["Since everything's coming out anyway, it's an easy time to switch materials or relocate a gate, as long as any association allows it."]),
        ],
        faqs=[("What makes a fence lean?", "Posts set too shallow, rot at grade, or soil that went soft."),
              ("Will you reuse my posts?", "Almost never. Fresh posts are the foundation of a fence that lasts."),
              ("How many days on site?", "A normal backyard runs one to two days; long farm lines take more.")]),
    "hurricane-fence-repair": dict(
        glance=["Assume tangled wire is energized", "Photograph before clearing", "Pool and animal fences first", "Section-by-section decisions", "Beefier posts on rebuilt runs"],
        sections=[
            ("Before anyone touches it", ["If a fallen power line is anywhere in the fence, consider the whole run live and keep people and pets clear. Take wide and close photos of every damaged stretch before pulling limbs off. Then pen the animals and keep children away from any pool that's lost its barrier."]),
            ("Repair versus rebuild", ["Where posts are still firm and plumb, we can usually replace the broken boards, panels or wire and rehang the gate. Posts that snapped, tipped or lifted out of the ground mean that run gets rebuilt."]),
            ("Coming back tougher", ["When we rebuild, we can sink posts deeper, use heavier stock at corners and gates, and recommend a more open design on stretches that take the brunt of the wind."]),
        ],
        faqs=[("Does homeowner's insurance pay for it?", "It depends on your policy; ask your agent. We'll provide a written estimate for the claim."),
              ("Is a permit needed for storm repairs?", "Sometimes, based on the address and the scope. We tell you what your address calls for and give you the diagram for any permit you submit."),
              ("How fast can someone come out?", "Call right away and tell us if livestock or a pool are relying on that fence.")]),
}

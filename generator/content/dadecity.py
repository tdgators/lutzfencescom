# -*- coding: utf-8 -*-
"""dadecityfencing.com — its own look and its own words.

Voice: the hometown county-seat site. Dade City is the Pasco County seat, a small incorporated city
with an old downtown around the courthouse square, older in-town streets, and rolling citrus, cattle
and horse country just past the limits, plus Saint Leo University and some newer subdivisions.
The angle is "know the place before you fence it": every job starts by understanding the house
(its age, its style, its street) and the land (what lives on it, what passes through the gates).
One company that can do a picket front for a 1920s bungalow and a cattle line on a country road.
Steady, respectful, a little civic. Not Brooksville's rock-and-acreage tone (and none of its
slope/racking wording), not Valrico's back-porch-to-back-acre, not Spring Hill's neighborly
honest-price tone, not Zephyrhills.

Permits: Dade City, San Antonio and Saint Leo are incorporated municipalities; Dade City North,
Trilby and Lacoochee are unincorporated Pasco County. Many "Dade City" mailing addresses sit outside
the city limits. Keep it hedged: "we check who governs your address and draw the fence diagram you'll submit with any permit application."
Official fact used once (chain-link page and FAQ): Dade City's building department permit page says
the city does not allow chain link fences along public rights of way (LDR Article 6.3),
dadecityfl.gov/our_government/departments/building_department/building_permit_requirements.php.
Historic-district design review for fences is NOT verified (the city has a Historic Preservation
Advisory Board and a historic register, but no confirmed fence review), so it is not mentioned.
Never name manufacturers or quote numbers, heights or setbacks beyond the state pool law.
Licensing and insurance wording must match sites.py.

Town locations checked Dec 2026: Dade City (county seat, city since 1889), San Antonio (city,
founded 1882 as a Catholic colony) and St. Leo (town, incorporated 1891; Saint Leo University and
Saint Leo Abbey on Lake Jovita) per Wikipedia; Dade City North, Trilby and Lacoochee are Pasco County
CDPs (Wikipedia / Census 2020). Trilby sits by US 98 near the south end of the Withlacoochee State
Trail (Wikipedia)."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Order matters: town_permit alternates [incorporated, unincorporated] by index, so keep the
# municipalities on even indexes and the unincorporated places on odd ones.
TOWNS = [
    ("Dade City", "dade-city"), ("Dade City North", "dade-city-north"), ("San Antonio", "san-antonio"),
    ("Trilby", "trilby"), ("Saint Leo", "saint-leo"), ("Lacoochee", "lacoochee"),
]

AREA_LIST = "Dade City, Dade City North, San Antonio, Saint Leo, Trilby, and Lacoochee"

LOCAL_SECTION = dict(
    eyebrow="Know the Place First",
    title="We Study the House and the Land Before We Quote",
    intro="Around the county seat, two properties a mile apart can need completely different fences. So the first visit is mostly looking and listening.",
    cards=[
        ("The Age of the House", "An older home near downtown deserves a fence that suits its porch, trim and street. We match proportions and style to the house instead of dropping in whatever is on the truck."),
        ("What Lives Out There", "Cattle, horses, goats, a pair of farm dogs or one small terrier: the animals decide the wire, the spacing and the latch before anything else does."),
        ("How the Ground Behaves", "Rolling pasture, sandy rises, low wet corners and old fence rows all change where posts go. We note them on the walk so the plan holds up once digging starts."),
        ("Who Has a Say", "City, county, a subdivision's association or nobody at all. We sort out who governs your address, then give you the fence diagram for any permit you need to submit."),
    ],
)

COPY = dict(
    hero_lead="Fencing for Pasco's county seat: picket and privacy for in-town homes, pasture and ranch gates for the country around it, each planned after we've seen the place.",
    why_local=("Local Ownership, Careful Planning", "76 FENCE Tampa is owned by Tom &amp; Kate Donnelly. They stand behind every Dade City layout, from a front-walk picket to a pasture boundary."),
    about_lead="Dade City Fencing is the East Pasco name of 76 FENCE Tampa, a business owned by Tom &amp; Kate Donnelly.",
    about_story=[
        "Dade City Fencing is how 76 FENCE Tampa serves the county seat and the communities around it. Tom &amp; Kate Donnelly own the company.",
        "Our work here runs from historic in-town lots to working pasture, horse property and newer subdivisions.",
    ],
    service_areas_meta=f"Dade City Fencing by 76 FENCE Tampa builds residential, pasture, pool and gate fencing in {AREA_LIST}.",
    faq_lead="What Dade City-area owners ask us about in-town fences, pasture lines, ranch gates, pools and permits.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Every {town} property tells us something before we pick a material: how old the house is, what grazes out back, which way the gate needs to swing. {brand} starts there.",
        "{brand} fences {town} homes on quiet streets and country parcels alike. The first step is always the same: a visit to see the house, the land and how you use both.",
        "A fence in {town} should look like it belongs. {brand} weighs the style of the home, the character of the road and the job the fence has to do, then recommends one plan.",
        "From a picket front yard to a cattle line along the road, {brand} builds the {town} fence your place calls for, and explains why before you sign anything.",
    ],
    town_why=[
        "Owners Tom &amp; Kate Donnelly run {brand}, so the people who plan a {town} fence are the same people who answer for it later.",
        "Each {town} project is backed by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; manufacturers warrant the materials on their own terms.",
        "{brand} serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and we confirm which rules govern your {town} address before the quote is final.",
    ],
    town_permit=[
        "{town} is an incorporated municipality, so its own rules apply inside the limits, and a mailing address doesn't always tell you whether a lot is inside them. We check who governs your address and draw the fence diagram you'll submit with any permit application.",
        "{town} is unincorporated, so Pasco County is the authority for fence work there. Whether a permit applies depends on the type of fence, where it runs and whether it encloses a pool; we check who governs your address and draw the fence diagram you'll submit with any permit application.",
    ],
)

THEME = dict(
    body_class="theme-classic",
    fonts_href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:wght@400;700&family=Hanken+Grotesk:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Libre Caslon Text', Georgia, 'Times New Roman', serif",
        "--font-body": "'Hanken Grotesk', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--head-spacing": "0",
        "--accent": "#6b1d24",
        "--accent-dark": "#2a1315",
        "--eyebrow": "#8a2e2a",
        "--alt-bg": "#f6efe1",
        "--hero-eyebrow": "#ead3ad",
        "--hero-bg": "linear-gradient(125deg, #2a1315 0%, #4e1a1f 55%, #6b1d24 100%)",
        "--btn-radius": "4px",
        "--section-pad": "72px",
    },
    hero="split",
    hero_image="hero/northtampa-hero.webp",  # reused from northtampa (AI scenery)
    hero_video="northtampa-hero.mp4",
    home_sections=[
        ("local", False), ("process", True), ("why", False), ("services", True), ("neighborhoods", False),
        ("warranty", True), ("reviews", False), ("budget", True), ("faq", False), ("areas", True),
    ],
    detail_layout="longform",
    town_sections=["intro", "nearby", "materials", "faq"],
)

LICENSED = "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties; licensed and insured, with general liability and workers' compensation in place."

CONTENT = {
    "labels": {"estimate": "Arrange a Visit", "glance": "Worth Knowing", "or_call": "or call us at", "read_more": "Read the rest &rarr;",
               "related_materials": "Other Materials Worth a Look", "related_styles": "Other Fence Styles",
               "related_commercial": "More Commercial &amp; Ranch Work", "related_other": "More Services",
               "related_new": "Also Worth Reading", "page_faq": "Questions We Hear",
               "modal_title": "Arrange Your Free Visit"},
    "trust": [
        ("Licensed &amp; Insured", "Serving communities in Hillsborough, Pasco, Hernando, Pinellas &amp; Polk counties"),
        ("Town &amp; Country", "Picket, privacy, pasture and gates"),
        ("76-Week Warranty", '<a href="warranty.html">On our workmanship</a>'),
        ("Locally Owned", "Tom &amp; Kate Donnelly"),
    ],
    "reviews": {"picks": ['kelsey', 'janet', 'delores', 'elizabeth_h', 'bethany', 'mark_i'],
                "title": "Dade City Fencing Reviews",
                "lead": "What customers of 76 FENCE Tampa, the company behind Dade City Fencing, wrote on Google.",
                "intro": "76 FENCE Tampa has two Google Business Profiles, one for the Lutz office and one for the Tampa office, and both carry a 5.0-star rating. A handful appear below, and the full list is on Google.",
                "leave_title": "Did We Build Your Fence?",
                "leave_text": "A short Google review helps other East Pasco owners decide who to call. We read every one, and we appreciate it.",
                "cta_title": "Thinking About a Fence?",
                "cta_sub": "Arrange a free visit and we'll follow up with a written quote.",
                "meta_title": "Reviews | Dade City Fencing by 76 FENCE Tampa",
                "meta": "Read Google reviews of 76 FENCE Tampa, the company behind Dade City Fencing, or leave one about your own fence."},
    "financing": {"title": "Paying for a Fence Over Time in Dade City",
                  "lead": "Wisetack monthly payments for in-town fences and country fence lines.",
                  "intro": "A long pasture boundary or a full yard with gates is a real investment. If monthly payments would help, mention Wisetack financing at your visit and compare the terms you're offered with your written quote before deciding. Financing is subject to credit approval.",
                  "cta_title": "Ask About Financing at Your Visit",
                  "cta_sub": "Let us know you're interested and the financing details will arrive with your quote.",
                  "meta_title": "Fence Financing in Dade City with Wisetack | Dade City Fencing",
                  "meta": "Spread the cost of a Dade City fence with Wisetack financing, subject to credit approval. Bring it up at your free visit."},
    "care": {"title": "Keeping a Fence in Shape Around Dade City",
             "lead": "Seasonal habits for picket and privacy fences in town and wire and board fences in the country.",
             "intro": "A painted picket fence downtown and a wire line along a cattle pasture wear out in different ways. These checks keep each one doing its job.",
             "local": {"title": "Country Lines &amp; Town Pickets", "paragraphs": [
                 "Out in the pasture, cattle lean, horses rub and vines climb. A few times a year, ride or walk the line, pull out growth, look for posts that have shifted and snug up any loose wire before an animal finds the weak spot.",
                 "In town, the enemy is moisture at the bottom of wood pickets and boards. Keep mulch and sprinkler spray off the fence, touch up paint where it has chipped, and make sure any pool gate still swings shut and latches by itself."]},
             "cta_title": "Line Down or Gate Hanging Low?",
             "cta_sub": "We repair town and country fences across East Pasco, whoever originally installed them.",
             "meta_title": "Fence Care for Dade City Homes and Pasture | Dade City Fencing",
             "meta": "Upkeep for wood, vinyl, aluminum, wire and board fences around Dade City: walking pasture lines, protecting pickets and keeping pool gates latching."},
    "footer_about": f"Dade City Fencing (dadecityfencing.com) is the Dade City website of 76 FENCE Tampa, a member of the national 76 FENCE network. We build fences for in-town homes, farms and ranch properties in {AREA_LIST}.",
    "cta": {"title": "Let's Look at Your Place", "sub": "Arrange a free visit anywhere around Dade City. We'll study the house and the land, then send a written quote."},
    "warranty_box": {
        "eyebrow": "Standing Behind It",
        "title": "Our Workmanship, Covered for 76 Weeks",
        "text": "The {issuer} {name} begins when the job is finished and lasts {weeks} weeks ({approx}). Should a problem traced to how we built {context} show up in that window, like a post that moves or a gate that drops, we come back and make it right without charge. The materials carry their manufacturer's own warranty.",
    },
    "hoa_guide": {
        "title": "Associations, Deed Restrictions &amp; Your Dade City Fence",
        "lead": "How to find out whether anyone besides the permit office reviews a fence around Dade City.",
        "intro": "Most land around Dade City has no homeowners' association, but not all of it. Newer subdivisions often have written fence standards, and some older tracts carry deed restrictions from when they were split. Here's how to figure out which applies and what a reviewer generally wants to see.",
        "local": {
            "title": "What We See Around the County Seat",
            "paragraphs": [
                "Newer subdivisions on the edges of Dade City and toward Saint Leo are where association review is most likely. Ask for the current architectural guidelines before choosing a color or height, because a declaration written years ago may have been amended since.",
                "Country parcels and older in-town lots usually have no association, though a recorded restriction can still limit what goes along the road. Your deed or title paperwork will say. Either way, we put together the drawing and product sheets a reviewer expects.",
            ],
        },
        "cta_title": "Need a Drawing for Review?",
        "cta_sub": "We'll assemble the layout and product details, and schedule installation after approval.",
        "meta_title": "HOA &amp; Deed Restriction Fence Approval in Dade City | Dade City Fencing",
        "meta": "How Dade City-area owners can check association rules and deed restrictions, and what to include in a fence approval request.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Dade City Fencing | Fence Company in Dade City, FL — 76 FENCE Tampa",
        "meta_description": "In-town picket and privacy fences, pasture fencing, ranch gates and pool barriers for Dade City, San Antonio, Saint Leo and Trilby. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Dade City Fencing · 76 FENCE Tampa",
            "h1": "Fences That Fit the County Seat",
            "lead": "A porch-front picket on an old downtown street or a cattle line out on a country road: we learn the place first, then build the fence it needs.",
            "cta": "Arrange a Visit",
            "badges": ["In-Town &amp; Country Fencing", "Ranch &amp; Pasture Gates",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Locally Owned"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Owners Here Choose Us",
            "title": "One Company for Main Street and the Back Forty",
            "intro": "Dade City Fencing is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("Designs That Suit the House", "Picket spacing, post caps and gate style are chosen to complement older homes, not just to fill a line on a quote."),
                ("Livestock-Minded Layouts", "Wire, board and rail are matched to the animals you keep, with corner bracing and gates placed where you actually move stock."),
                ("76-Week Workmanship Warranty", "The <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers how we built it; manufacturers cover the materials."),
                ("City or County, Sorted Out", "Some addresses are inside Dade City's limits and some aren't. We check who governs your address and draw the fence diagram you'll submit with any permit application."),
                ("Wisetack Financing", "Larger projects can be paid monthly through <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "East Pasco",
            "title": "Towns We Work In Around Dade City",
            "intro": "The county seat, two small historic towns and the rural communities to the north. Select one for local notes.",
            "more": "Local details &rarr;",
        },
        "process": {
            "eyebrow": "Our Approach",
            "title": "See It, Plan It, Build It, Stand Behind It",
            "intro": "Good fences start with paying attention. This is how a Dade City project moves from first call to final latch.",
            "steps": [
                ("Visit the Site", "We look at the house, the land, the animals and the road, and ask how you get in and out with vehicles and equipment."),
                ("Recommend a Plan", "You receive a drawing and written quote listing every run, every gate and the reasoning behind each material."),
                ("Handle the Rules", "We confirm whether the city or the county governs your address, and give you the fence diagram for any permit or association request."),
                ("Install and Review", "Our crew builds it, then we go over the finished fence and gates with you before we call it done."),
            ],
        },
        "services": {
            "eyebrow": "What We Build",
            "title": "Materials for Town Lots and Open Country",
            "intro": "Each material has a place it does its best work. Here's how they line up around Dade City.",
            "more": "Details &rarr;",
        },
        "styles": {
            "eyebrow": "Styles",
            "title": "Looks That Suit Dade City Homes",
            "intro": "Choose the style that fits the house and the setting, and we'll recommend the material to build it.",
            "more": "View style &rarr;",
        },
        "reviews": {
            "eyebrow": "Reviews",
            "title": "From 76 FENCE Tampa Customers",
            "intro": "Selected reviews from our Lutz and Tampa Google profiles, each holding a 5.0-star rating.",
        },
        "budget": {
            "eyebrow": "Planning a Budget",
            "title": "What Shapes the Cost Out Here",
            "intro": "Around Dade City, price is driven as much by the property as by the material you pick.",
            "button": "See the Pricing Guide",
            "cards": [
                ("Length of the Line", "Pasture and boundary runs can be long, and wire is priced very differently from privacy panels. Total footage and the mix both matter."),
                ("Corners, Braces &amp; Gates", "Each corner and gate on a livestock fence needs bracing and heavier posts, so a line with many turns costs more than a straight one."),
                ("Clearing the Route", "We can remove an old fence and some brush, and the quote lists it separately. Heavy brush, trees or roots may need a professional clearing company before we start, and we'll tell you at the estimate."),
            ],
        },
        "pricing": {
            "eyebrow": "Costs",
            "title": "Starting Numbers for Dade City",
            "intro": "These ranges describe an ordinary residential yard. Pasture and ranch work is priced by footage, corners and gates, so plan around your written quote.",
            "button": "Read the Pricing Guide",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "Fences We Install Around Dade City",
            "intro": "The materials we put in most often, in town and out. Pick one to read more.",
            "button": "See Every Fence Type",
            "tiles": [
                ("Wood Picket", "picket", "picket-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"),
                ("Board &amp; Rail", "split-rail", "split-rail-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"),
                ("Chain Link", "chain-link", "chain-link-fence.html"), ("Wood Privacy", "wood", "wood-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Visit",
            "title": "Tell Us About the Place",
            "intro": "Describe the house, the land and what the fence has to do. We'll come see it and send a written quote.",
            "points": ["House and land both considered", "Gates planned around real use", "City or county rules checked", "Written quote, no obligation"],
        },
        "commercial": {
            "eyebrow": "Commercial &amp; Ranch",
            "title": "Fencing for Businesses, Institutions and Working Land",
            "intro": "We also fence storefronts, church and school grounds, equipment yards and cattle operations around East Pasco.",
        },
        "diy": {
            "eyebrow": "DIY Help",
            "title": "Doing Some of the Work Yourself?",
            "intro": "Plenty of country owners build their own wire runs. We can supply the pieces and the know-how.",
            "tiles": [
                ("Contractor-Priced Materials", "Get posts, wire, panels and hardware through us and install them yourself."),
                ("Post Holes Augered", "We drill the holes along your staked line and leave the building to you."),
                ("Paid Layout Visit", "We stake the line, size the gates and hand you a materials list."),
            ],
        },
        "areas": {
            "eyebrow": "Where We Work",
            "title": "Dade City, San Antonio, Saint Leo &amp; North",
            "intro": "We serve eastern and northeastern Pasco County, from the courthouse square out to the rural roads.",
        },
        "faq": {"eyebrow": "FAQ", "title": "Questions From Dade City Owners"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Dade City Fencing",
        "lead": "A locally owned fence company for Pasco's county seat, run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Who We Are",
        "story_title": "Fencing That Respects the Place",
        "story": [
            f"Dade City Fencing is the local name of 76 FENCE Tampa, which Tom &amp; Kate Donnelly own and which belongs to the national 76 FENCE network. We install and repair fences in {AREA_LIST}.",
            "Dade City is an unusual mix: a county seat with an old downtown and long-established streets, surrounded by hills, groves, cattle and horse land, with a university just down the road and new subdivisions filling in. We think a fence here should fit whichever of those settings it stands in, which is why every job starts with a visit and a good look around.",
            "The national network gives us training, tested methods and reliable supply. Owning the business locally means the person who studied your property is the same person who answers when you call next year.",
        ],
        "owners_eyebrow": "Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom came to fencing after more than twenty years as a technologist for banks and financial companies, where he was a principal engineer and directed teams working across several continents. That career taught him to understand how a whole system works before changing any part of it, and he takes the same view of a property before proposing a fence.",
        "kate": "Kate worked for more than twenty years as an intelligence analyst in federal service and earned a master's degree along the way. At 76 FENCE Tampa she manages the schedule, tracks permits and reviews, and makes sure each customer knows where their project stands.",
        "cta_title": "Show Us Your Property",
        "cta_sub": "Arrange a free visit and talk through the options with our team.",
        "meta": "Dade City Fencing is 76 FENCE Tampa, owned by Tom and Kate Donnelly, building in-town and country fences in Dade City, San Antonio, Saint Leo, Trilby and nearby.",
    },
    "areas": {
        "title": "Dade City Service Area",
        "lead": f"In-town, pasture, pool and gate fencing in {AREA_LIST}.",
        "h2": "Communities We Cover",
        "intro": "Choose a town for local notes on who sets the rules. Close by but not listed? Call and ask.",
    },
    "contact": {
        "title": "Book a Free Visit",
        "lead": "Tell us about your house, your land and the fence you're picturing, and we'll set a time to come by.",
        "side_html": "<div class=\"divider\"></div><h3>Helpful to Tell Us</h3><p>Whether the property is inside Dade City limits if you know, roughly how long the fence will be, and what animals it needs to hold. Mention how wide your trailer, tractor or truck is so we can size the gates. A survey or plat is useful on larger tracts.</p><h3>Older Home?</h3><p>Let us know. We'll bring style options that suit the house and talk through how the fence meets the front walk and porch.</p>",
    },
    "faq": {
        "title": "Dade City Fencing FAQ",
        "lead": "In-town fences, pasture lines, ranch gates, pools, dogs and permits.",
        "cta_title": "Have Another Question?",
        "cta_sub": "Give us a call. We're glad to talk it over even if you're months from building.",
    },
    "faqs": [
        ("Do you build both in-town fences and pasture fencing?",
         "Yes. Some weeks we're setting a picket front near downtown and a cattle line on a country road. The visit is the same either way: we look at the house, the land and how you use them, then recommend what fits."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, including general liability and workers' compensation. A certificate of insurance is available on request."),
        ("Who issues the permit for a fence in Dade City?",
         "It depends on the exact address. Inside the city limits, permits go through the City of Dade City; outside them, Pasco County handles it, even if your mailing address says Dade City. San Antonio and Saint Leo are their own municipalities. We check who governs your address and draw the fence diagram you'll submit with any permit application."),
        ("What fence works for cattle?",
         "Barbed or high-tensile wire and woven field fence are the usual answers, with braced corners and gates sized for the trailer. Tell us the size of the herd and how you work them and we'll suggest a layout."),
        ("What about horses?",
         "Horses do best with fencing they can see and won't get tangled in, such as board, rail or no-climb mesh. We'll talk through the options with you on site."),
        ("Can a picket fence suit an older house?",
         "Very much so. We choose picket shape, spacing, height and gate style to complement the porch and trim, and we can leave wood ready to paint to match the house."),
        ("Can I use chain link in front of my in-town house?",
         "Inside Dade City limits, the city's building department says chain link isn't allowed along public rights of way, so we generally suggest picket, aluminum or another option for the street side. Chain link remains useful along side and back lines."),
        ("What's the best fence for a pool?",
         "Aluminum keeps the yard open to view, and vinyl adds privacy. Whichever you choose, the gates need to close and latch on their own under Florida's pool barrier law."),
        ("How wide should a ranch gate be?",
         "Measure the widest thing that will pass through, whether that's a stock trailer, a hay spike or a tractor, and allow extra room to turn. We confirm widths during the visit and size the posts to carry the gate."),
        ("Which material needs the least care?",
         "Vinyl and aluminum need the least attention. Painted wood looks right on older homes but needs repainting, and wire lines need to be walked and kept clear."),
        ("What does the warranty cover?",
         "The <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers defects in our installation. Manufacturers cover the materials themselves."),
        ("Can I finance my fence?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> at your visit. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types We Build Around Dade City",
        "lead": "Choices for historic streets, new subdivisions and open pasture.",
        "meta": "Picket, vinyl, aluminum, wood, rail, chain link and more: fence types 76 FENCE Tampa installs in Dade City, San Antonio, Saint Leo and Trilby.",
        "label": "{cat} &middot; Dade City",
        "intro_html": "<p class=\"hub-intro\">In town, picket, aluminum and privacy fences do most of the work. Out in the country, rail, board and wire carry the long lines, and chain link fills in around barns and work areas. Select any type to learn more.</p>",
        "tiles": [("Picket", "picket", "picket-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "Fence Costs Around Dade City",
        "lead": "Ballpark ranges for a home yard, and what changes the figure on pasture and ranch land.",
        "intro_html": "<p style=\"max-width:760px\">The table reflects a typical residential yard. Livestock fence, long boundary runs and ranch gates are priced on their own footage, bracing and hardware, and your written quote lists those parts separately.</p>",
        "factors": [
            ("Residential vs. Livestock Footage", "Privacy panels and wire fence differ widely per foot, so how your project divides between them shapes the total."),
            ("Bracing &amp; Gate Posts", "Every corner, end and gate on a livestock fence needs a brace assembly or a heavier post."),
            ("Site Preparation", "Old fence, wire or brush for us to remove adds labor, shown as its own line item. Heavy overgrowth may need a professional clearing company before we start."),
        ],
        "cta_title": "Get a Figure for Your Place",
        "cta_sub": "We'll visit, look over the property and send a written quote broken out by section.",
        "meta": "Typical fence costs in Dade City, FL by material and yard size, plus what affects price on pasture, ranch and in-town properties.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Which material suits an in-town lot, which suits pasture, and the reasons behind each.",
        "intro": ["Our recommendation depends on where the fence stands. Near older homes, wood picket and aluminum tend to look most at home; in newer subdivisions, vinyl is common; in the country, rail, board and wire do the heavy lifting. Here's what each brings."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Low-upkeep privacy for subdivisions and backyards.",
            "meta": "Vinyl privacy fence installation in Dade City, Saint Leo and San Antonio.",
            "intro": ["Vinyl gives a backyard full privacy and never needs paint. It's a natural fit in the newer neighborhoods around Dade City and anywhere an owner wants a clean look with as little maintenance as possible."],
            "sections": [
                ("On an older house", ["Bright white vinyl can look out of place beside a historic home. Where that's a concern, we'll show you softer colors or suggest wood or aluminum for the street-facing side."]),
                ("Subdivision standards", ["If your neighborhood has an association, approved colors and heights may already be set. We find out before quoting."]),
            ],
            "glance": ["No painting", "Full privacy", "Several colors", "Matching gates"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-proof fencing for pools, front yards and small dogs.",
            "meta": "Aluminum fence installation in Dade City, San Antonio and Saint Leo.",
            "intro": ["Aluminum has the look of a traditional iron fence without the rust, which makes it a good match for older homes and front yards in town. It's also the most common choice around pools."],
            "sections": [
                ("Pools", ["Our aluminum pool barriers use gates that shut and latch on their own, built to Florida's pool barrier law."]),
                ("Small dogs", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add short pickets low on the fence so little dogs can't squeeze through."]),
            ],
            "glance": ["Rust-free", "Traditional look", "Pool barriers", "Puppy picket available"],
        },
        "wood-fence": {
            "tagline": "Painted pickets, privacy boards and board fence for paddocks.",
            "meta": "Wood picket, privacy and board fence installation in Dade City and Trilby.",
            "intro": ["Wood is the most traditional fence for Dade City's older homes, whether as a painted picket out front or a privacy fence behind. In the country, wood board fence lines paddocks and front pastures."],
            "sections": [("Keeping it sound", ["Paint or seal wood early and plan to refresh it every few years, paying special attention to the bottom where moisture sits."])],
            "glance": ["Picket, privacy or board", "Can be painted to match", "Needs periodic finish"],
        },
        "composite-fence": {
            "tagline": "Wood character without the yearly upkeep.",
            "meta": "Composite fence installation in Dade City and Saint Leo.",
            "intro": ["Composite boards carry the grain and color of wood but never need staining and won't rot at the ground line. Owners pick it when a privacy fence will be seen every day and nobody wants a maintenance chore attached."],
            "sections": [
                ("Where it makes sense here", ["We suggest composite most often in newer subdivisions and on in-town lots where the back fence faces a patio or porch. Out on pasture, it's rarely the right call; rail or wire does that job for far less."]),
            ],
            "glance": ["Looks like wood", "Nothing to stain", "Best near the house"],
        },
        "chain-link-fence": {
            "tagline": "Practical fencing for barns, work yards and back lines.",
            "meta": "Chain link fence installation in Dade City, Lacoochee and Trilby.",
            "intro": ["Chain link is economical and tough, which suits dog runs, barn lots, equipment areas and side and back property lines. Black coated mesh fades into the background in rural settings."],
            "sections": [("Inside city limits", ["The City of Dade City's building department says chain link isn't allowed along public rights of way, so in town we use it on side and rear lines and suggest a different material at the street."])],
            "glance": ["Economical", "Black coating option", "Not for city street frontage"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for formal frontages and ranch entrances.",
            "meta": "Ornamental steel fence and entry gate installation in Dade City.",
            "intro": ["Powder-coated ornamental steel gives a formal front or a ranch entrance real presence, especially with a matching gate across the drive."],
            "sections": [
                ("Two very different uses", ["In town, steel panels can echo the iron fencing that older homes once had, set low enough to keep the porch in view. Out in the country, the same material frames the entrance to a farm or ranch, usually as a pair of columns and a gate rather than a full perimeter."]),
            ],
            "glance": ["Powder-coated", "Entry gates to match", "Formal or ranch character"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "From a porch-front picket on an old street to rail beside a hay field, these are the looks we build most around the county seat."},
    "styles": {
        "privacy-fence": {"desc": "Solid, gap-free panels for a yard nobody sees into.", "tagline": "A yard of your own.", "meta": "Privacy fence installation in Dade City and San Antonio.", "intro": ["Privacy fencing turns the back of an in-town lot or a subdivision yard into a space nobody else looks into. On country parcels it usually stops at the edge of the yard."],
                          "sections": [("Behind an older home", ["On historic streets, we often keep the privacy fence to the back and sides and use something lower and more open at the front, so the house still faces the street the way it was built to."])], "glance": ["Vinyl, wood or composite", "Back and side yards"]},
        "semi-privacy-fence": {"desc": "Slightly spaced boards: screening that still breathes.", "tagline": "Partial screening, steady breeze.", "meta": "Semi-privacy fence installation in Dade City.", "intro": ["Spacing the boards a little apart blurs the view instead of blocking it, so a vegetable garden, a side yard or a play area feels enclosed without feeling walled in."],
                               "sections": [("Gardens and side lots", ["Gardeners near downtown like it because sun and air still reach the beds. It also suits a narrow side lot where a solid wall would feel heavy beside the house next door."])], "glance": ["Lets light and air through", "Wood or vinyl"]},
        "horizontal-fence": {"desc": "Boards laid sideways for a contemporary line.", "tagline": "A clean, current look.", "meta": "Horizontal fence installation in Dade City.", "intro": ["Running the boards sideways gives a long, low-slung line that pairs well with newer houses and simple landscaping."],
                             "sections": [("Is it right for your house?", ["On a new build near Saint Leo, horizontal boards can look sharp. Next to a 1920s bungalow, they usually fight the architecture, and we'll tell you so. Some associations restrict the style, so we ask before quoting."])], "glance": ["Modern style", "Association check"]},
        "picket-fence": {"desc": "Spaced pickets that frame a porch, front walk or garden.", "tagline": "Made for older homes.", "meta": "Picket fence installation in Dade City, San Antonio and Saint Leo.", "intro": ["The picket fence belongs on Dade City's older streets. We size the pickets and gate to suit the house and can leave wood ready to paint in your trim color."], "sections": [], "glance": ["Wood, vinyl or aluminum", "Matched to the house"]},
        "split-rail-fence": {"desc": "Rails between posts that outline land without enclosing the view.", "tagline": "Draw the boundary, leave the horizon.", "meta": "Split rail fence installation in Dade City, Trilby and Lacoochee.", "intro": ["A two- or three-rail fence along a country road tells people where your land begins without hiding the pasture, the oaks or the house set back from the road."],
                             "sections": [("Holding a dog or stock", ["Rails alone won't hold a small dog or a calf. Welded mesh fastened to the inside face turns the same fence into a working enclosure while keeping its rural look from the road."])], "glance": ["Country character", "Mesh backing option"]},
    },

    "commercial_hub": {
        "title": "Commercial, Institutional &amp; Ranch Fencing",
        "lead": "Fencing for businesses, schools, churches and working land around East Pasco.",
        "intro": "Commercial work around Dade City ranges from downtown businesses and church grounds to equipment yards and cattle operations. We fence perimeters, play areas, service areas and pasture, with proposals that list every section and gate so an owner, administrator or board can review the scope. Work is scheduled around business hours, classes or livestock as needed. Around the county seat, that can mean anything from a low ornamental line in front of a historic storefront to a long cattle boundary with a pipe gate at the county road, and we treat each with the same planning visit we give a homeowner.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Perimeter lines and heavy gates for yards, lots and ranch operations.", "tagline": "Perimeters that work hard.", "meta": "Commercial and ranch perimeter fencing in Dade City.", "intro": ["Chain link, steel and wire perimeters with heavy-duty gates for businesses, equipment yards and cattle operations."],
                               "sections": [("Yards and working land", ["Contractor yards, feed stores and ranch headquarters around East Pasco all need a boundary that trucks can get through and strangers can't. We plan gate widths around the largest vehicle that uses the site and brace every opening."])], "glance": ["Heavy gates", "Braced openings"]},
        "security-fencing": {"desc": "Fencing and controlled gates that keep the wrong people out.", "tagline": "Control who comes in.", "meta": "Security fencing in Dade City.", "intro": ["Ornamental steel and chain link security fencing with strong hardware for sites that need restricted access."],
                             "sections": [("Matching the setting", ["A downtown storefront and a rural equipment lot need different-looking fences even when both must keep people out. We pick a style that suits the street and hardware that suits the risk."])], "glance": ["Restricted entry", "Style suited to the street"]},
        "hoa-fencing": {"desc": "Entrance, amenity and boundary fencing for associations.", "tagline": "Fencing for neighborhoods.", "meta": "HOA fencing in Dade City-area subdivisions.", "intro": ["We quote and build entrance, amenity and boundary fencing for associations, with proposals ready for the board."],
                        "sections": [("Newer subdivisions", ["As new neighborhoods fill in around Dade City, boards often need a perimeter along a road, a fence around a retention pond or a barrier at the amenity pool. Our proposals break each piece out so the board can approve them together or in phases."])], "glance": ["Proposals for board review", "Phasing available"]},
        "dumpster-enclosures": {"desc": "Gated screens around trash containers and service areas.", "tagline": "Hide the service area.", "meta": "Dumpster enclosures in Dade City.", "intro": ["We build screened enclosures that keep containers out of sight from the street and the customer entrance."],
                                "sections": [("Built for the truck", ["Gates are sized so the collection truck can reach the container without anyone dragging it out, and hinges and drop rods are chosen to survive daily handling. Finishes can match the building or the fence beside it."])], "glance": ["Truck-width gates", "Finish to suit the building"]},
    },
    "other": {
        "fence-repair": {"tagline": "Put a failing fence back in working order.", "meta": "Fence repair in Dade City.", "intro": ["Sagging gates, leaning posts, split pickets and slack wire are all repairable on most fences, whoever originally put them up."],
                         "sections": [("Town and country repairs", ["In town, we often replace a few rotted pickets or reset a gate on an older fence so it closes cleanly again. In the country, the call is usually about a corner brace that has given way or wire a cow has stretched, and we re-brace and re-tighten the line."])], "glance": ["Posts, gates, pickets, wire", "Any installer's fence"]},
        "fence-staining": {"tagline": "Keep wood looking good and lasting longer.", "meta": "Fence staining in Dade City.", "intro": ["A coat of stain or sealer slows the graying, splitting and rot that weather brings to wood fencing and board lines."],
                           "sections": [("Stain or paint?", ["A painted picket suits many older homes, while privacy fences and pasture boards usually look best stained. We'll talk through which finish fits your fence and how often it will need another coat."])], "glance": ["Stain or sealer", "Advice on paint versus stain"]},
        "artificial-grass": {"tagline": "Green ground where real grass gives up.", "meta": "Artificial grass installation in Dade City.", "intro": ["Synthetic turf covers dog runs, deep shade and worn paths where grass refuses to grow, and it never needs mowing or watering."],
                             "sections": [("Inside a dog yard", ["Paired with a new dog fence, turf keeps paws out of the mud and the run looking tidy. Proper drainage underneath matters, and we plan for it."])], "glance": ["No mowing", "Drains underneath"]},
        "diy-fence": {"tagline": "Help for owners building their own fence.", "meta": "DIY fence help in Dade City.", "intro": ["Contractor-priced materials, augered post holes and layout visits for owners who'd rather build some or all of it themselves."],
                      "sections": [("Common on country land", ["Many rural owners like to string their own wire. We can supply posts, wire and gate hardware, drill the holes along your line, or set just the corners and gate posts, which are the hardest parts to get right."])], "glance": ["Contractor pricing", "Corners and gate posts set for you"]},
        "retaining-walls": {"tagline": "Hold back soil and direct runoff.", "meta": "Retaining walls in Dade City.", "intro": ["Where a yard changes level, a retaining wall holds the soil in place and controls where rainwater goes, so the fence above it has stable footing."],
                            "sections": [("Hilly lots", ["The rolling ground around Dade City means some yards drop off at the edge. A low wall can create a level strip for a fence and stop the soil around the posts from washing out."])], "glance": ["Runoff control", "A stable base for the fence"]},
    },
    "towns": {
        "title": "Fence Company in {town}, FL",
        "lead": "In-town, pasture, pool and gate fencing for {town}, from 76 FENCE Tampa.",
        "materials_eyebrow": "Choices",
        "materials_title": "Materials We Recommend in {town}",
        "nearby_title": "Other Towns Nearby",
        "faq_title": "{town} Fence Questions",
        "cta_title": "Arrange a {town} Visit",
        "cta_sub": "We'll look over the house and land and send a written quote.",
        "meta_title": "{town} Fence Company | Dade City Fencing by 76 FENCE Tampa",
        "meta_description": "Fencing in {town}, FL: picket, privacy, pool, pasture and ranch gate work from 76 FENCE Tampa. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", chosen for {town} homes and land.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy for subdivisions and backyards",
            "wood-fence": "Wood picket, privacy and board fence",
            "aluminum-fence": "Aluminum for pools and front yards",
            "chain-link-fence": "Chain link for barns and back lines",
            "composite-fence": "Composite with a wood look",
            "steel-wrought-iron-fence": "Ornamental steel and entry gates",
        },
        "faq_picks": [2, 0, 3, 8],
        "notes": {
            "dade-city": "Dade City is the Pasco County seat and an incorporated city, with an old downtown around the courthouse square and long-established streets around it. Plenty of addresses marked Dade City are actually outside the city limits in unincorporated Pasco County, which changes who issues a permit.",
            "dade-city-north": "Dade City North is a census-designated area just outside the city of Dade City. It's unincorporated Pasco County, with a mix of homes on modest lots and larger rural tracts.",
            "san-antonio": "San Antonio is a small incorporated city founded in 1882 as a Catholic colony, west of Dade City. Its older homes and country lots call for everything from a painted picket to a long field line.",
            "trilby": "Trilby is an unincorporated community in northeast Pasco County near US 98 and the southern end of the Withlacoochee State Trail. Homes there tend to sit on rural land where livestock fence and wide gates are common requests.",
            "saint-leo": "Saint Leo is an incorporated town that is home to Saint Leo University and Saint Leo Abbey on Lake Jovita. Fence work there ranges from family homes to institutional grounds.",
            "lacoochee": "Lacoochee is an unincorporated community in northern Pasco County, north of Dade City. Rural parcels make pasture fencing, dog runs and farm gates the usual work.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Dade City homes in town and out in the country.",
        intro=["Florida's pool barrier law reads the same on a downtown lot as on twenty acres. What changes is how we fit the barrier to the house, the yard and whatever else the property holds."],
        local=("Fitting the barrier to the property", [
            "On an in-town lot, the pool fence often doubles as the backyard fence, so we choose a style that suits the house and keeps every gate pool-rated. On a country property, we usually enclose just the pool area, because a pasture fence with farm gates isn't built to keep a toddler out. Either way, inside Dade City limits or out in the county, we check who governs your address and draw the fence diagram you'll submit with any permit application.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="Getting a Dade City-area pool barrier ready for inspection.",
        intro=["Depending on your address, the pool inspection may be done by the City of Dade City or by Pasco County. The state barrier law is the same either way. Work through these points a few days ahead."],
        local=("What trips people up here", [
            "On older in-town lots, an existing wood fence pressed into service as the pool barrier often has gaps, loose boards or a gate that doesn't latch by itself. On country properties, a barrier that ties into a wire pasture line is a common miss. Ground that has washed out under the bottom rail shows up on both.",
        ])),
    "fence-gates": dict(
        tagline="Garden gates, ranch gates and everything in between around Dade City.",
        intro=["A gate is the part of a fence people actually handle. In town it should look right beside the house; in the country it has to swing wide for a trailer and stay shut against curious cattle."],
        local=("Ranch gates that stay put", [
            "On pasture and ranch land, we hang gates from heavy, braced posts so they don't drop over time, choose latches stock can't work open, and place each gate where you actually move animals and equipment. In town, we pick gate styles that match the fence and the porch.",
        ])),
    "driveway-gates": dict(
        tagline="Entrance gates for Dade City country drives and in-town homes.",
        intro=["Out on the rural roads around Dade City, a driveway gate keeps livestock in and gives the property a proper entrance. In town, a smaller gate can finish off a formal front."],
        local=("Ranch entrances", [
            "For a rural entrance, we set the gate back from the road so a truck and stock trailer can pull clear before it opens, and we size posts for the gate's weight and width. If running power is impractical, we'll discuss solar for an opener and build the gate ready for one.",
        ])),
    "dog-fence": dict(
        tagline="Dog fencing for in-town yards and country parcels around Dade City.",
        intro=["In town, a dog mainly needs a secure yard and a gate that latches. On a country property, there are cattle, deer and open fields to chase, so the plan has to be a bit more deliberate."],
        local=("Country dogs", [
            "On acreage, a fenced yard off the house is usually more reliable than trying to make a whole pasture line dog-proof. We build it in wood, vinyl, coated chain link or aluminum with puppy picket, and add a buried wire strip for dogs that dig.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Dade City homes with small dogs.",
        intro=["Puppy picket aluminum adds extra pickets along the bottom of the fence, so a small dog stays in while the fence keeps its open, traditional look."],
        local=("A good match for older homes", [
            "Aluminum's traditional profile suits the older houses around downtown, and puppy picket keeps that look while closing the low gaps. It's also popular in subdivisions where an association prefers open fencing. We confirm any association rules first and match the gates.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing worn fences on Dade City homes and country land.",
        intro=["An old picket fence that's lost its paint, a privacy fence leaning into the neighbor's yard, a pasture line with rusted wire: each is a chance to rebuild it to suit the property better."],
        local=("Replacing with the house in mind", [
            "When we replace a fence on an older in-town house, we can choose a style that fits the home better than the one that was there. On country property, we can move gates to where you now drive or work cattle and swap barbed wire for something gentler around horses. Removal and haul-off are listed on the quote.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm repairs for Dade City fences in town and on pasture.",
        intro=["After a storm, deal with whatever keeps children and animals safe first: the pool barrier, then livestock and dog fencing, then everything else."],
        local=("Trees on the line", [
            "On wooded or rural land, most storm damage comes from limbs and trees falling across fence rather than wind alone. We clear the line, replace broken posts and restore the wire so cattle and horses stay where they belong. Take photos before anything is moved, for your insurer.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Florida's barrier law", "Separate enclosure on rural lots", "Gates that close and latch themselves", "Aluminum, vinyl or wood", "Style matched to the house"],
        sections=[
            ("The legal requirements", [f"Under Florida law, a residential pool barrier has to be at least 4 feet tall measured on the outside, surround the pool completely, leave no openings a young child could pass through, offer nothing to climb, and sit back from the water's edge ({LAW}). Gates must swing outward, away from the pool, and close and latch automatically, with the release placed beyond a child's reach."]),
            ("Timing with the pool builder", ["Tell us when your pool contractor expects to wrap up. We schedule the fence so it's done before the final inspection, and get you the diagram early for any association review."]),
            ("Material choices", ["Aluminum leaves the yard in view, vinyl screens it, and wood suits an older house. With any of them, the outside face can't give a child a foothold."]),
        ],
        faqs=[("Can my pasture fence count as the pool barrier?", "Usually not. Farm gates and wire rarely meet the requirements, so we fence the pool area separately."),
              ("When should the fence go in?", "As soon as the pool has a completion date, so inspection isn't held up."),
              ("Are there other options besides a fence?", f"For new pools, Florida law also allows alternatives such as covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gates swing shut and latch", "4 feet measured outside", "No space under the bottom", "Nothing nearby to climb", "House doors covered"],
        sections=[
            ("About this checklist", [f"The points below follow Florida's pool barrier statute ({LAW}). Inspectors also apply the building code, so use this to prepare, not as a guarantee of passing."]),
            ("Gate test", ["Open the gate partway and let go, then open it all the way and let go. It should close and latch on its own both times, swing away from the pool and have its release out of a child's reach."]),
            ("Height and gaps", ["Measure 4 feet from the outside at the lowest spot along the barrier, and look for soil that has washed away beneath the bottom rail."]),
            ("Things to climb", [f"Pool pumps, AC units, firewood and patio furniture next to the fence can be treated as climbing aids. Doors from the house that open to the pool need an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Can an old wood fence be part of the barrier?", "Only if it has no gaps, nothing to climb and pool-rated gates."),
              ("What fails most?", "Gates that don't shut and latch on their own every time."),
              ("Will you look at mine before inspection?", "Yes. Book a visit and we'll walk it with you.")]),
    "fence-gates": dict(
        glance=["Widths planned around equipment", "Braced posts on ranch gates", "Latches livestock can't open", "Single or double", "Pool-rated hardware"],
        sections=[
            ("Choosing a width", ["Plan walk gates for people and wheelbarrows, a wider gate for the mower, and a double or ranch gate for trucks, trailers and tractors. We measure what you'll actually drive through."]),
            ("Keeping it level", ["Wood and vinyl gates get a metal frame inside, and gate posts are heavier and set deeper than line posts so the gate doesn't sag."]),
            ("Latching", ["Self-closing hinges and a positive latch matter for pools and animals. Pool gates also have to open away from the water."]),
        ],
        faqs=[("Can you add a gate to a fence I already have?", "In most cases, yes."),
              ("Why is my gate dragging?", "Usually an undersized or shallow post, or a gate with no internal frame."),
              ("What latch holds cattle or horses?", "One they can't nose or lip open; we'll suggest a style for your animals.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Pull-off room at the road", "Built for an opener", "Solar possible", "Matches the fence"],
        sections=[
            ("Swing versus slide", ["A swing gate needs a clear arc on fairly even ground. A slide gate works where the drive rises, where there's little room behind the gate or where the opening is very wide, as long as there's space beside it."]),
            ("Room at the road", ["Setting the gate back lets a vehicle, or a truck pulling a trailer, get completely off the road while the gate opens."]),
            ("Automation", ["Openers are quoted on their own, including the operator, safety sensors and power. Automated gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can an opener be added later?", "Yes, if the gate and posts were built with one in mind."),
              ("Is solar practical?", "Often, where bringing power to the gate isn't."),
              ("Will my association need to approve it?", "In planned subdivisions, usually.")]),
    "dog-fence": dict(
        glance=["Height suited to the dog", "Small gaps for small breeds", "Dig guard for diggers", "Latches a dog can't nudge", "Dedicated dog yard on acreage"],
        sections=[
            ("Height", ["Most small and medium dogs are content behind a moderate fence. Large, athletic jumpers need a taller one; tell us about your dog and we'll size it."]),
            ("At ground level", ["Puppy picket narrows the low gaps in aluminum. For diggers, we bury a strip of wire along the inside of the fence."]),
            ("Gates", ["Most escapes happen through a gate someone left open. Spring hinges and a latch a dog can't paw loose solve that."]),
        ],
        faqs=[("How tall should a fence be for a big dog?", "Usually taller than for a small one; we size it to your dog."),
              ("Should I fence all my land for the dog?", "A dog yard off the house is usually more secure and costs less."),
              ("Can you add a dig guard to my current fence?", "Most of the time, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Tighter spacing at the bottom", "Same look as standard aluminum", "Suits older homes", "Matching self-closing gates", "Won't rust"],
        sections=[
            ("How it works", ["Puppy picket panels add a row of short pickets between the full-height ones along the lower part of the fence. The upper fence keeps its normal spacing, and the low section, the part a small dog noses at, gets much tighter."]),
            ("Which dogs it suits", ["It's meant for puppies and small breeds. It won't stop a dog that climbs or jumps; those need more height or a different fence."]),
            ("Gates and ground", ["Gates should get the same low pickets plus spring hinges, or the gate becomes the escape route. We hold the bottom rail tight to grade, and a buried wire strip handles any digger."]),
        ],
        faqs=[("Will an association allow it?", "In most subdivisions that permit open aluminum, yes; from the street it looks like ordinary picket aluminum. We confirm before ordering."),
              ("Can it go on aluminum fence I already own?", "Sometimes. Send a photo and we'll take a look."),
              ("Is it more expensive?", "Somewhat, because of the added pickets on every panel. Your written quote lists it.")]),
    "fence-replacement": dict(
        glance=["Old fence removed", "New posts set right", "Gates moved where needed", "Material upgrades", "Haul-off itemized"],
        sections=[
            ("Repair or replace?", ["A post or a few pickets can be repaired. When a whole run is leaning, or wire is failing in many places, replacement makes more sense."]),
            ("Sequence", ["Site visit and quote, any association review and permit, then tear-out and installation, usually back to back."]),
            ("Switching materials", ["Replacement is a good moment to change materials or relocate a gate, where any association rules allow."]),
        ],
        faqs=[("Why is my fence leaning?", "Most often shallow posts, rot at ground level or soft soil."),
              ("Can the old posts be reused?", "Rarely. New posts are what make a new fence last."),
              ("How long will it take?", "A typical yard is one to two days on site; pasture lines take longer.")]),
    "hurricane-fence-repair": dict(
        glance=["Treat tangled wire as live", "Pictures before cleanup", "Pool and stock fences first", "Fix or rebuild, section by section", "Heavier posts where it counts"],
        sections=[
            ("The first day", ["Treat any wire tangled with a fallen power line as live and keep everyone away. Before dragging debris off the fence, take pictures of each damaged stretch, wide and close up. Then shut animals in a barn or pen and keep children away from an open pool."]),
            ("Deciding what to fix", ["If the posts are still solid and straight, we can usually replace the broken pickets, panels or wire and re-hang gates. Posts that snapped, leaned over or pulled out of the ground mean that whole section gets rebuilt."]),
            ("Rebuilding to last", ["On rebuilds we can set posts deeper, use heavier stock at corners and gates, and suggest a more open design for runs that catch a lot of wind."]),
        ],
        faqs=[("Will my homeowner's policy cover it?", "Coverage varies by policy, so check with your agent. We can give you a written estimate for the claim."),
              ("Does a storm rebuild need a permit?", "Sometimes, depending on the address and what changes. We check who governs your address and draw the fence diagram you'll submit with any permit application."),
              ("How fast can you get here?", "Call as soon as you can, and say so if cattle, horses or a pool are relying on the fence.")]),
}

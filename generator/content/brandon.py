# -*- coding: utf-8 -*-
"""brandonfencing.com — its own look and its own words.

Voice: direct and practical, a "straight answers" local contractor. Says what a fence will and
won't do (a solid fence blocks sightlines and headlights; it is not a sound wall), what the job
involves, and what's on the quote. Focus: privacy and screening for homes near busy roads,
replacing worn fences on everything from older ranch homes to 2000s subdivisions, pools, dogs,
and wide side-yard gates for trailers and boats. Not Carrollwood's replacement-in-an-established-
suburb tone, not Spring Hill's neighborly tone, not Wesley Chapel's planner tone, not Westchase's
design-review tone.
Permits: Brandon, Seffner, Mango and the Brandon neighborhoods listed are unincorporated
Hillsborough County, so any permit goes through Hillsborough County. Keep permit wording hedged.
Never name manufacturers or quote numbers. Licensing/insurance wording must match sites.py.

Town locations checked Dec 2026: Brandon, Seffner and Mango are Hillsborough County CDPs
(Wikipedia / Census: Seffner and Mango border Brandon to the north; I-4 is Seffner's northern
edge). Providence Lakes and Heather Lakes are Brandon neighborhoods (Redfin / NeighborhoodScout /
listing sites; Providence Lakes is made up of many separately named sub-communities)."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

TOWNS = [
    ("Brandon", "brandon"), ("Seffner", "seffner"), ("Mango", "mango"),
    ("Providence Lakes", "providence-lakes"), ("Heather Lakes", "heather-lakes"),
]

LOCAL_SECTION = dict(
    eyebrow="The Brandon Short List",
    title="Four Common Brandon Fence Jobs",
    intro="Brandon has 1960s ranch houses, 1990s cul-de-sacs and everything between. The requests are pretty consistent anyway.",
    cards=[
        ("Screening a Busy Road", "Backyards that face SR 60, Lumsden or Kings Ave get a solid, full-height privacy fence. It blocks the view and the headlights. It won't make traffic silent, and we'll tell you that up front."),
        ("Swapping Out a Tired Fence", "Gray boards, rusted chain link, posts that rock when you push them. We pull it, haul it and set a new line on fresh posts."),
        ("Room for the Boat or Trailer", "A wide double gate on the side yard so the trailer, boat or mower gets through without scraping the house or the fence."),
        ("Pools and Dogs", "Pool barriers with gates that shut and latch by themselves, and dog fences with no gaps at the bottom for a small dog to squeeze under."),
    ],
)

COPY = dict(
    hero_lead="Privacy fences, replacements, pool barriers and wide side gates for Brandon homes, with a plain answer to every question and a written quote before work starts.",
    why_local=("Owners You Can Reach", "76 FENCE Tampa belongs to Tom &amp; Kate Donnelly. Ask either of them a Brandon question and you'll get a direct reply."),
    about_lead="Brandon Fencing is how 76 FENCE Tampa serves Brandon, Seffner and Mango.",
    about_story=[
        "Brandon Fencing is run by 76 FENCE Tampa, a locally owned 76 FENCE location belonging to Tom &amp; Kate Donnelly.",
        "We put up new fences and replace old ones across Brandon and the communities just north of it.",
    ],
    service_areas_meta="76 FENCE Tampa builds and replaces fences in Brandon, Seffner, Mango, Providence Lakes, and Heather Lakes.",
    faq_lead="Plain replies to what Brandon homeowners ask before they sign for a fence.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Ask {brand} what a fence will cost in {town} and you'll get a written number, not a range and a shrug. We measure, list every gate and every foot, and tell you what the price includes.",
        "Plenty of {town} yards back up to a road that never really gets quiet. {brand} builds tall, solid privacy fencing that takes the cars out of view, and we're honest about what it does for the noise.",
        "In {town}, the fence we're replacing is often older than the homeowner's mortgage. {brand} pulls it, hauls it off and sets the new one on fresh posts, usually in a day or two on site.",
        "Need a gate wide enough for the boat? A barrier around the pool? A fence the dog can't get under? {brand} handles all three in {town}, and tells you straight which option fits your yard.",
    ],
    town_why=[
        "{brand} is owned by Tom &amp; Kate Donnelly. If something about your {town} fence isn't right, you call the owners, not a call center.",
        "Your {town} fence carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> on the install, and the material keeps its own manufacturer's warranty.",
        "76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured. For a {town} job, we check what applies to your address, and give you a fence diagram for any permit you need to submit.",
    ],
    town_permit=[
        "{town} is part of unincorporated Hillsborough County, so there's no city hall in the picture. Whether your fence needs a county permit depends on the fence and the property; we check what applies to your address, and give you a fence diagram for any permit you need to submit.",
        "Some {town} streets have an active HOA with fence rules, and some have no association at all. We find out which one you're on before we draw the line, so the fence you pick is one you're allowed to build.",
    ],
)

THEME = dict(
    body_class="theme-rugged",
    fonts_href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Public+Sans:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Archivo', 'Arial Narrow', Arial, sans-serif",
        "--font-body": "'Public Sans', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "800",
        "--head-spacing": "-.005em",
        "--accent": "#b8860b",
        "--accent-dark": "#232527",
        "--eyebrow": "#8a6510",
        "--alt-bg": "#f7f4ec",
        "--hero-eyebrow": "#f2c14e",
        "--hero-bg": "linear-gradient(130deg, #1d1f22 0%, #3a3d42 100%)",
        "--btn-radius": "3px",
        "--section-pad": "72px",
    },
    hero="split",
    hero_image="hero/lutz-hero.webp",  # reused from lutz (AI scenery)
    hero_video="lutz-hero.mp4",
    home_sections=[
        ("local", False), ("why", True), ("services", False), ("process", True), ("reviews", False),
        ("neighborhoods", True), ("budget", False), ("warranty", True), ("faq", False), ("areas", True),
    ],
    detail_layout="guide",
    town_sections=["intro", "faq", "materials", "nearby"],
)

LICENSED = "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties; licensed and insured, with general liability and workers' comp on every crew."

CONTENT = {
    "labels": {"estimate": "Get a Written Quote", "glance": "Bottom Line", "or_call": "or just call", "read_more": "Get the details &rarr;",
               "related_materials": "Compare Other Materials", "related_styles": "Compare Other Styles",
               "related_commercial": "More Commercial Work", "related_other": "Other Work We Do",
               "related_new": "Worth Reading Next", "page_faq": "Quick Questions, Quick Answers",
               "modal_title": "Request Your Written Quote"},
    "trust": [
        ("Licensed &amp; Insured", "Serving communities in Hillsborough, Pasco, Hernando, Pinellas &amp; Polk counties"),
        ("76-Week Warranty", '<a href="warranty.html">Covers our workmanship</a>'),
        ("Written, Itemized Quotes", "Every gate and foot listed"),
        ("Owner-Run", "Tom &amp; Kate Donnelly"),
    ],
    "hoa_guide": {
        "title": "HOA or No HOA: Fence Rules in Brandon",
        "lead": "How to tell whether your Brandon address answers to an association, and what to send if it does.",
        "intro": "Brandon is a patchwork. One subdivision has an architectural committee and a binder of rules; the street behind it has no association at all. Before you pick a fence, find out which kind of street you live on. Here's how, and what a review usually wants to see.",
        "local": {
            "title": "Sorting It Out in Brandon",
            "paragraphs": [
                "If you pay association dues, you almost certainly need approval before a fence goes up. Your HOA's documents or management company will say what's allowed: material, color, height and where on the lot. Large planned areas such as Providence Lakes are split into separately named sub-communities, so make sure you're reading the rules for yours.",
                "If you don't pay dues, check your closing paperwork anyway. Older subdivisions can still have recorded restrictions. Either way, the county side doesn't change: we check what applies to your address, and give you a fence diagram for any permit you need to submit.",
            ],
        },
        "cta_title": "Want Us to Check Your Street?",
        "cta_sub": "Request a written quote and we'll find out which rules apply before you choose a design.",
        "meta_title": "HOA Fence Approval &amp; Rules in Brandon, FL | Brandon Fencing",
        "meta": "How Brandon homeowners can tell whether an HOA or recorded restrictions cover their fence, and what an approval package usually includes. From 76 FENCE Tampa.",
    },
    "reviews": {"picks": ['kelsey', 'mike_w', 'craig', 'michael_g', 'angel', 'mark_i'],
                "title": "Brandon Fencing Reviews",
                "lead": "Google reviews left by people who hired 76 FENCE Tampa.",
                "intro": "Don't take our word for it. These are pulled from Google, where 76 FENCE Tampa's Lutz and Tampa offices are both rated 5.0 stars. Read the full set there.",
                "leave_title": "Had Us Build Your Fence?",
                "leave_text": "Tell other Brandon homeowners how it went. A short Google review is the most useful thing you can give them.",
                "cta_title": "See for Yourself",
                "cta_sub": "Get a written, itemized quote for your Brandon yard.",
                "meta_title": "Reviews | Brandon Fencing by 76 FENCE Tampa",
                "meta": "Google reviews of 76 FENCE Tampa, the company behind Brandon Fencing. Read what customers said, or add your own."},
    "financing": {"title": "Fence Financing for Brandon Homeowners", "lead": "Monthly payments through Wisetack, if you'd rather not pay it all at once.",
                  "intro": "A full backyard fence is a big check to write. If you'd prefer to pay monthly, ask about Wisetack financing when we measure, and you can see your options before you commit. Financing is subject to credit approval.",
                  "cta_title": "Ask About Wisetack With Your Quote",
                  "cta_sub": "Tell us you're interested and we'll include the details alongside the price.",
                  "meta_title": "Fence Financing in Brandon with Wisetack | Brandon Fencing",
                  "meta": "Pay for a new Brandon fence over time with Wisetack financing, subject to credit approval. Ask when you request a written quote."},
    "care": {"title": "Fence Upkeep for Brandon Yards",
             "lead": "What to check, how often, and when a repair beats waiting.",
             "intro": "Most fences fail slowly: a post starts to lean, a gate starts to drag, the bottom of a board starts to soften. Catch those early and the fence lasts longer. Here's the short version, by material.",
             "local": {"title": "Road Grime, Sprinklers &amp; Gates", "paragraphs": [
                 "Fences along busy roads collect a film of dust and exhaust grime, which shows most on white vinyl. A garden hose and a soft brush a couple of times a year keeps it from setting in.",
                 "Sprinkler heads that hit a wood fence every morning shorten its life. Turn them away from the boards. And swing every gate once a month; a pool gate in particular should close and latch with no help."]},
             "cta_title": "Post Leaning? Gate Dragging?",
             "cta_sub": "We fix most fence types in Brandon, including ones somebody else installed.",
             "meta_title": "Fence Care &amp; Maintenance in Brandon | Brandon Fencing",
             "meta": "Practical upkeep for vinyl, aluminum, wood and chain link fences in Brandon: cleaning road grime, sprinkler damage, gate checks, and when to call for a repair."},
    "footer_about": "Brandon Fencing (brandonfencing.com) is 76 FENCE Tampa's site for Brandon, a member of the national 76 FENCE network. We install and replace fences in Brandon, Seffner, Mango, Providence Lakes, and Heather Lakes.",
    "cta": {"title": "Get a Straight Answer on Your Fence", "sub": "Request a free written quote for your Brandon home. We measure, itemize it and tell you exactly what's included."},
    "warranty_box": {
        "eyebrow": "No Fine-Print Games",
        "title": "Our Workmanship, Covered for 76 Weeks",
        "text": "Here's the deal in one sentence: for {weeks} weeks ({approx}) after we finish, the {issuer} {name} means that if anything we did on {context} turns out to be done wrong, we come back and make it right at no charge. The materials themselves are covered by their manufacturer.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Brandon Fencing | Fence Installation &amp; Replacement in Brandon, FL — 76 FENCE Tampa",
        "meta_description": "Privacy fences, fence replacement, pool barriers and wide side gates in Brandon, Seffner and Mango. Itemized written quotes. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Brandon Fencing · 76 FENCE Tampa",
            "h1": "Real Privacy for Brandon Yards, and Straight Answers Up Front",
            "lead": "Tall privacy fences for homes near busy roads, replacements for worn-out fences, pool barriers and gates wide enough for the boat. You'll know what it costs and what it does before we dig.",
            "cta": "Get a Written Quote",
            "badges": ["Itemized Written Quote", "Old Fence Hauled Off",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Owner-Run"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Brandon Hires Us",
            "title": "No Runaround, No Guesswork",
            "intro": "Brandon Fencing is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network. We'd rather give you a plain answer than a sales pitch.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("Every Line Spelled Out", "Material, footage, each gate, hardware and tear-out are listed separately. Nothing is buried in a lump sum."),
                ("76-Week Workmanship Warranty", "The install is covered by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; the manufacturer covers the material."),
                ("Honest About Noise", "A solid fence hides the road and blocks headlights. It isn't a sound wall, and we won't sell it as one."),
                ("County Permit Help", "Brandon is unincorporated Hillsborough County. We check what applies to your address, and give you a fence diagram for any permit you need to submit."),
                ("Wisetack Financing", "Prefer monthly payments? Ask about <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "Pick the Material, Know the Tradeoff",
            "intro": "Every fence material gives up something. Here's what each one is good at, and what it costs you in upkeep.",
            "more": "Tradeoffs &rarr;",
        },
        "process": {
            "eyebrow": "How a Job Runs",
            "title": "Measure, Quote, Clear the Rules, Build",
            "intro": "Nothing complicated. This is the whole sequence.",
            "steps": [
                ("Measure", "We walk the property line, note the old fence, the gates you need and anything in the way: trees, slabs, AC units, the pool."),
                ("Quote", "A written price with every item on its own line. You can compare it against anyone else's quote, line for line."),
                ("Rules", "We find out whether an HOA reviews your fence and check what Hillsborough County needs for your address."),
                ("Build", "Old fence out, new fence in, debris hauled off. Then we walk it with you before we leave."),
            ],
        },
        "styles": {
            "eyebrow": "Styles",
            "title": "Fence Styles, Explained Plainly",
            "intro": "Choose by what the fence needs to do: block the view, let air through, or just mark the line.",
            "more": "How it works &rarr;",
        },
        "neighborhoods": {
            "eyebrow": "Local Notes",
            "title": "Brandon and the Communities Next Door",
            "intro": "Select your area for what we look for there: HOA or not, lot types and permit notes.",
            "more": "Area notes &rarr;",
        },
        "reviews": {
            "eyebrow": "Customer Reviews",
            "title": "From People Who Already Hired Us",
            "intro": "A sample of Google reviews for 76 FENCE Tampa. Both offices, Lutz and Tampa, hold a 5.0-star rating.",
        },
        "budget": {
            "eyebrow": "What Drives the Price",
            "title": "Where the Money Goes on a Fence",
            "intro": "Three things decide most of what you'll pay. Know them and the quote reads like a receipt.",
            "button": "Open the Price Guide",
            "cards": [
                ("Total Footage", "Length beats everything else. Fencing one side facing the road costs a fraction of wrapping the whole yard."),
                ("Material Choice", "Chain link and wood are cheapest to install. Vinyl and aluminum cost more on day one and less every year after."),
                ("Gates &amp; Tear-Out", "Every gate is a line item, a wide double gate for a trailer more so, and removing the old fence adds labor and disposal."),
            ],
        },
        "pricing": {
            "eyebrow": "Price Ranges",
            "title": "Ballpark Before We Measure",
            "intro": "The guide gives typical ranges by material and yard size. Your written quote swaps those for your real footage, gates and tear-out.",
            "button": "Open the Price Guide",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "What Brandon Homeowners Ask Us to Build",
            "intro": "Fences Brandon homeowners often ask about. Select one for the specifics.",
            "button": "All Fence Types",
            "tiles": [
                ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Wood Privacy", "wood", "wood-fence.html"),
                ("Aluminum Pool Barrier", "aluminum", "aluminum-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"),
                ("Composite", "composite", "composite-fence.html"), ("Semi-Privacy", "vinyl", "semi-privacy-fence.html"),
                ("Horizontal", "horizontal", "horizontal-fence.html"), ("Fence Repair", "wood", "fence-repair.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Written Quote",
            "title": "Tell Us What the Fence Has to Do",
            "intro": "Block the road? Hold the dog? Pass a pool inspection? Fit a boat through the side? Tell us, and we'll price the fence that does it.",
            "points": ["Property line measured", "Gates sized to what passes through", "HOA and county checked", "Itemized price, no obligation"],
        },
        "commercial": {
            "eyebrow": "Commercial",
            "title": "Fencing for Brandon Businesses &amp; Associations",
            "intro": "Perimeter fencing, gates, dumpster enclosures and amenity fencing for businesses, churches and HOAs around Brandon.",
        },
        "diy": {
            "eyebrow": "Do It Yourself",
            "title": "Building It Yourself? We'll Still Help",
            "intro": "If you'd rather do the labor, we can supply the parts, the holes or the plan.",
            "tiles": [
                ("Materials at Contractor Pricing", "Buy the same panels, posts and hardware we use and build on your own schedule."),
                ("Holes Dug for You", "We auger the post holes along your line; you set the posts and hang the panels."),
                ("Paid Layout Visit", "We mark the line, write the materials list and flag any HOA or county issues before you start."),
            ],
        },
        "areas": {
            "eyebrow": "Where We Work",
            "title": "Brandon, Seffner, Mango &amp; Nearby",
            "intro": "We build across Brandon and the communities directly north of it in Hillsborough County.",
        },
        "faq": {"eyebrow": "FAQ", "title": "Questions Brandon Homeowners Ask First"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Brandon Fencing",
        "lead": "The Brandon arm of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Our Approach",
        "story_title": "Plain Talk, Solid Posts",
        "story": [
            "Brandon Fencing is run by 76 FENCE Tampa, a locally owned location in the national 76 FENCE network, belonging to Tom &amp; Kate Donnelly. We install and replace fences in Brandon, Seffner, Mango, Providence Lakes, and Heather Lakes.",
            "Brandon's housing spans several decades, so no two jobs start from the same place. One week it's a chain link fence that's rusted through behind a ranch house; the next it's a privacy fence for a newer home that backs onto a busy road. What doesn't change is how we talk to you: what the fence will do, what it won't, and what it costs, all in writing.",
            "The 76 FENCE network gives us training and supplier relationships. Owning the business ourselves means the people quoting your job are the people accountable for it.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom spent over two decades in information technology for banks and financial firms, working as a principal engineer and leading teams spread across the globe. He applies the same habit of getting the details right first to measuring a property and pricing a job.",
        "kate": "Kate spent over two decades as an intelligence analyst with the federal government and earned a master's degree. She runs scheduling, permits and HOA paperwork, and she doesn't let loose ends sit.",
        "cta_title": "Talk to the Owners' Team",
        "cta_sub": "Request a free written quote for your Brandon property.",
        "meta": "Brandon Fencing is 76 FENCE Tampa, owned by Tom and Kate Donnelly, installing and replacing fences in Brandon, Seffner, Mango, Providence Lakes and Heather Lakes.",
    },
    "areas": {
        "title": "Brandon-Area Service Map",
        "lead": "Fence installation and replacement in Brandon and the Hillsborough County communities around it.",
        "h2": "Pick Your Area",
        "intro": "Choose an area for local notes. Close by but not listed? Call and ask; the answer is often yes.",
    },
    "contact": {
        "title": "Request a Written Quote",
        "lead": "A few details about your property and we'll book a time to measure.",
        "side_html": "<div class=\"divider\"></div><h3>Make the Visit Count</h3><p>Tell us what the fence needs to do: screen a road, hold a dog, enclose a pool, let a trailer through. Mention whether you have an HOA, and have your survey handy if you can find it. The more we know, the tighter the quote.</p><h3>Rather Just Call?</h3><p>That works too. Call, describe the yard, and we'll set a time that fits around your work day.</p>",
    },
    "faq": {
        "title": "Brandon Fence Questions, Answered Plainly",
        "lead": "Road noise, replacements, HOAs, Hillsborough County permits, pools, dogs and gates.",
        "cta_title": "Still Have a Question?",
        "cta_sub": "Call us. You'll get a direct answer, even if the answer is \"it depends, and here's on what.\"",
    },
    "faqs": [
        ("Will a privacy fence cut down road noise?",
         "Somewhat, not dramatically. A tall, solid fence with no gaps blocks the view of traffic and stops headlights,. But a residential fence isn't an engineered sound wall. We'll recommend the most solid option for your yard and won't promise more than it can do."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, including general liability and workers' compensation. We'll send a certificate of insurance on request."),
        ("Do I need a permit for a fence in Brandon?",
         "Brandon is unincorporated Hillsborough County, so any permit comes from the county, not a city. Whether one is required depends on the fence and the property, and pool barriers have their own rules. We check what applies to your address, and give you a fence diagram for any permit you need to submit."),
        ("Can you put in a gate wide enough for a boat or trailer?",
         "Yes. A double drive gate on the side yard is a common request. We measure what has to pass through and add clearance. Whether you can park a boat or trailer there is up to your HOA, if you have one, so check that before we build."),
        ("My fence is old. Repair or replace?",
         "If the posts are solid and only a few boards or panels are bad, repair it. If posts are leaning along the run, or rot and rust are showing up in several places, replacement is usually the better spend. We'll tell you which one we'd do."),
        ("Do I need HOA approval?",
         "Only if your property is in an association, and around Brandon many aren't. If you pay dues, assume yes and check your documents. We can put together the drawing and product details a review usually asks for; our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> has more."),
        ("What's the best fence around a pool?",
         "Aluminum if you want to see the water from the house; vinyl if you want privacy. Either way, the gates have to close and latch on their own to meet Florida's pool barrier law."),
        ("What keeps a small dog in?",
         "A privacy fence with no gaps, or puppy picket aluminum, which adds short pickets along the bottom. We keep the bottom rail close to the ground and fit gate latches the dog can't push open."),
        ("Which material needs the least work?",
         "Vinyl and aluminum. No painting, no staining; rinse them now and then. Wood costs less up front but needs sealing to last."),
        ("How long does a replacement take?",
         "Usually one to two days on site to remove the old fence and build the new one. HOA review and any county permit set the overall timeline, so we get you the fence diagram as soon as you approve the quote."),
        ("What does your warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers defects in how we installed and assembled the fence. The manufacturer's warranty covers the materials."),
        ("Can I pay over time?",
         "Yes. Ask about Wisetack financing when you request your quote. It's subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types for Brandon Homes",
        "lead": "Common choices around Brandon, from tall privacy vinyl to open aluminum pool barriers.",
        "meta": "Vinyl privacy, wood, aluminum, chain link, composite and more: the fence types 76 FENCE Tampa installs in Brandon, Seffner and Mango.",
        "label": "{cat} &middot; Brandon",
        "intro_html": "<p class=\"hub-intro\">Short on time? Most Brandon jobs come down to three choices: solid vinyl or wood when you need privacy from the road or the neighbors, open aluminum around a pool, and chain link where budget matters most. Select any type for its tradeoffs.</p>",
        "tiles": [("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Wood Privacy", "wood", "wood-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Semi-Privacy", "vinyl", "semi-privacy-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Ornamental Steel", "steel", "steel-wrought-iron-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html")],
    },
    "pricing": {
        "title": "Brandon Fence Prices, Without the Runaround",
        "lead": "Typical ranges by material and yard size, so you have a number in mind before we measure.",
        "intro_html": "<p style=\"max-width:760px\">Brandon lots vary a lot, from compact subdivision backyards to wider lots on older streets, so treat the table as a starting point, not a quote. Your written quote replaces it with your actual footage, gates and tear-out.</p><p style=\"max-width:760px\">Two things that surprise people: a wide double gate for a trailer or boat is a real line item, not an add-on, and fencing only the side that faces the road is a perfectly reasonable first phase if the budget is tight.</p>",
        "factors": [
            ("Footage", "How many feet of fence you need. It drives most of the price."),
            ("Tearing Out the Old Fence", "Removing and disposing of an existing fence is listed as its own line."),
            ("Gates &amp; Hardware", "Each gate is priced separately. Wide drive gates and self-closing pool hardware cost more than a standard walk gate."),
        ],
        "cta_title": "Want Your Actual Number?",
        "cta_sub": "We'll measure and send an itemized written quote. No obligation.",
        "meta": "Typical fence installation and replacement prices in Brandon, FL by material and yard size, plus what changes the cost.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Compare materials by what they block, what they cost and what upkeep they need.",
        "intro": ["Around Brandon, vinyl and wood handle most privacy jobs, aluminum handles most pools, and chain link still has a place where cost leads. Each section below gives you the honest tradeoff."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Solid privacy with nothing to paint.",
            "meta": "Vinyl privacy fence installation and replacement in Brandon, FL.",
            "intro": ["Vinyl is the default for Brandon homeowners who want the road or the neighbors out of sight and don't want a maintenance chore. Solid panels leave no gaps to see through, and the color goes all the way through the material."],
            "sections": [
                ("Next to a busy road", ["For yards facing a main road, we use full-height solid panels with no spacing between boards. It hides traffic and headlights. It will soften some sound, not eliminate it."]),
                ("The tradeoff", ["Vinyl costs more than wood to install. It also skips the staining and re-sealing, so the gap narrows every year you own it. Road grime shows on white; a rinse takes care of it."]),
            ],
            "glance": ["Nothing to paint or stain", "Gap-free privacy", "White, tan and other colors", "Pool-rated gates available"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-free, and the usual answer for a pool.",
            "meta": "Aluminum fence and pool barrier installation in Brandon and Providence Lakes.",
            "intro": ["Aluminum keeps the yard enclosed without hiding it. It doesn't rust, it doesn't need paint, and it's a common choice around Brandon pools."],
            "sections": [
                ("Pool barriers", ["Gates swing away from the pool and close and latch on their own, built to Florida's pool barrier requirements."]),
                ("The tradeoff", ["It's see-through, so it does nothing for privacy. For small dogs, <a href=\"puppy-picket-fence.html\">puppy picket</a> panels close the low gaps."]),
            ],
            "glance": ["Won't rust", "Open view", "Pool-code gates", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "The lowest-cost way to get full privacy.",
            "meta": "Wood privacy fence installation and replacement in Brandon and Seffner.",
            "intro": ["Wood gets you a tall privacy fence for less up front than vinyl, and it suits older Brandon homes well. The catch is upkeep."],
            "sections": [("The tradeoff", ["Plan to seal or stain within the first year and every few years after. Skip it and Florida sun and sprinklers will gray and soften the boards much sooner."])],
            "glance": ["Pine or cedar", "Lower install cost", "Needs sealing"],
        },
        "composite-fence": {
            "tagline": "A wood look with vinyl-level upkeep.",
            "meta": "Composite fence installation in Brandon.",
            "intro": ["Composite boards look like wood but won't rot, warp or need stain. They're dense and solid, which makes them a good privacy option for yards near traffic."],
            "sections": [],
            "glance": ["No staining", "Solid, dense boards"],
        },
        "chain-link-fence": {
            "tagline": "Cheapest way to fence the yard.",
            "meta": "Chain link fence installation and replacement in Brandon and Mango.",
            "intro": ["Chain link holds dogs and marks the line at the lowest cost. It gives no privacy. If your old chain link has rusted, black-coated chain link is a cleaner-looking replacement."],
            "sections": [],
            "glance": ["Lowest cost", "Black coating available"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Heavy ornamental fencing and gates.",
            "meta": "Ornamental steel fence and gate installation in Brandon.",
            "intro": ["Powder-coated ornamental steel is heavier than aluminum and suits front entries, driveway gates and properties that want a more substantial look."],
            "sections": [],
            "glance": ["Powder-coated", "Matching drive gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "Brandon's most-requested fence styles, and what each one actually does."},
    "styles": {
        "privacy-fence": {"desc": "Tall, solid panels with no gaps, for blocking a busy road or a neighbor's second-floor windows.", "tagline": "Out of sight of the road.", "meta": "Privacy fence installation in Brandon, FL.", "intro": ["A 6' privacy fence is a common request in Brandon, especially along back lines that face a main road. It hides traffic and headlights and keeps the dog in."], "sections": [], "glance": ["Usually 6'", "No gaps", "Vinyl, wood or composite"]},
        "semi-privacy-fence": {"desc": "Boards with small spaces between them, so you screen most of the view and keep the breeze.", "tagline": "Most of the screening, some airflow.", "meta": "Semi-privacy fence installation in Brandon.", "intro": ["Semi-privacy fencing blocks most sightlines while letting air through. It's a fair choice between neighbors, less so facing a busy road, where solid panels do better."], "sections": [], "glance": ["Lets air through"]},
        "horizontal-fence": {"desc": "Boards run side to side for a cleaner, current look on any style of house.", "tagline": "Clean horizontal lines.", "meta": "Horizontal fence installation in Brandon.", "intro": ["Horizontal boards give a newer look. If you're in an HOA, confirm the style is allowed before you set your heart on it."], "sections": [], "glance": ["Modern look", "Check HOA first"]},
        "picket-fence": {"desc": "A low picket fence that defines the front yard and keeps a small dog near the porch.", "tagline": "Front-yard definition.", "meta": "Picket fence installation in Brandon.", "intro": ["A short picket fence marks a front yard or garden without hiding the house. It's decoration plus a little containment, not privacy."], "sections": [], "glance": ["Usually 3' to 4'"]},
        "split-rail-fence": {"desc": "Open rails on posts to mark a boundary, with optional wire mesh to hold pets.", "tagline": "Marks the line, nothing more.", "meta": "Split rail fence installation in Brandon.", "intro": ["Split rail marks a property line or edges a planting bed. On its own it won't hold a dog; add wire mesh if it needs to."], "sections": [], "glance": ["Open look", "Mesh option"]},
    },

    "commercial_hub": {
        "title": "Commercial &amp; Association Fencing",
        "lead": "Perimeter fencing, gates and enclosures for Brandon businesses, churches and HOAs.",
        "intro": "Brandon's main roads carry plenty of shops, offices and service businesses, and its subdivisions have pools, entrances and common areas to fence. We build perimeter fencing, access gates, dumpster enclosures and amenity fencing. Proposals are itemized so an owner, property manager or board can see the scope, footage and gates without decoding anything, and we schedule around your hours.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Chain link or steel perimeters with gates built for daily vehicle traffic.", "tagline": "Secure the lot.", "meta": "Commercial perimeter fencing in Brandon.", "intro": ["Perimeter fencing in chain link or steel, with commercial gates that hold up to daily use."], "sections": [], "glance": ["Commercial gates"]},
        "security-fencing": {"desc": "Taller fencing and controlled entry for yards, storage and equipment areas.", "tagline": "Control who gets in.", "meta": "Security fencing in Brandon and Seffner.", "intro": ["Taller chain link and ornamental security fencing with heavy-duty hardware for storage yards and facilities."], "sections": [], "glance": ["Heavy-duty hardware"]},
        "hoa-fencing": {"desc": "Fencing for association pools, entries, retention areas and common ground.", "tagline": "Fencing for associations.", "meta": "HOA and community fencing in Brandon.", "intro": ["We quote and build pool, entry and perimeter fencing for Brandon associations, with itemized proposals a board can vote on."], "sections": [], "glance": ["Itemized proposals"]},
        "dumpster-enclosures": {"desc": "Solid enclosures that screen bins and service areas, with gates wide enough for the truck.", "tagline": "Screen the service area.", "meta": "Dumpster enclosures in Brandon.", "intro": ["Enclosures with truck-width gates, finished to match the building."], "sections": [], "glance": ["Truck-width gates"]},
    },
    "other": {
        "fence-repair": {"tagline": "Fix what's failing before it spreads.", "meta": "Fence repair in Brandon, FL.", "intro": ["Leaning posts, broken boards, cracked panels and gates that drag or won't latch. We repair most fence types, ours or anyone else's, and tell you if replacement makes more sense."], "sections": [], "glance": ["Posts, panels, gates"]},
        "fence-staining": {"tagline": "Buy a wood fence more years.", "meta": "Fence staining and sealing in Brandon.", "intro": ["Stain or sealer slows the damage sun and sprinkler water do to wood, and brings some color back."], "sections": [], "glance": ["Stain or sealer"]},
        "artificial-grass": {"tagline": "No mud, no mowing.", "meta": "Artificial grass installation in Brandon.", "intro": ["Synthetic turf for dog runs and shady side yards where grass gives up."], "sections": [], "glance": ["Pet-friendly"]},
        "diy-fence": {"tagline": "Do the labor, skip the guesswork.", "meta": "DIY fence help in Brandon.", "intro": ["Contractor-priced materials, post-hole digging and layout visits for homeowners building their own fence."], "sections": [], "glance": ["Contractor pricing"]},
        "retaining-walls": {"tagline": "Level the ground the fence sits on.", "meta": "Retaining walls in Brandon.", "intro": ["Retaining walls hold back soil on a grade and manage runoff, so the fence above has stable footing."], "sections": [], "glance": ["Grade and runoff control"]},
    },

    "towns": {
        "title": "{town} Fence Installation &amp; Replacement",
        "lead": "Privacy fences, replacements, pool barriers and wide gates for {town} homes, quoted in writing by 76 FENCE Tampa.",
        "materials_eyebrow": "Options",
        "materials_title": "Fences We Build in {town}",
        "nearby_title": "Nearby Areas We Cover",
        "faq_title": "{town} Fence FAQ",
        "cta_title": "Get a Written Quote in {town}",
        "cta_sub": "We'll measure, itemize it and tell you exactly what's included.",
        "meta_title": "{town} Fence Installation | Brandon Fencing by 76 FENCE Tampa",
        "meta_description": "Fence installation and replacement in {town}, FL: privacy fences, pool barriers, dog fences and wide side gates. Fence diagrams for permits and HOAs. Call 813-669-4555.",
        "snippet_suffix": " in {town}.",
        "snippets": {
            "vinyl-fence": "Gap-free vinyl privacy",
            "wood-fence": "Lower-cost wood privacy",
            "aluminum-fence": "Open aluminum for pools",
            "chain-link-fence": "Budget chain link",
            "composite-fence": "Dense, wood-look composite",
            "steel-wrought-iron-fence": "Heavy ornamental steel",
        },
        "faq_picks": [0, 2, 3, 4],
        "notes": {
            "brandon": "Brandon is a large unincorporated community in Hillsborough County. Its housing runs from older ranch homes on streets with no association to newer subdivisions with active HOAs, so the rules for your fence depend on your street.",
            "seffner": "Seffner sits directly north of Brandon in unincorporated Hillsborough County, with I-4 along its northern edge. Newer subdivisions sit alongside older properties, so some homes need HOA approval and some don't.",
            "mango": "Mango is a small unincorporated community between Brandon and Seffner. Fence permits here go through Hillsborough County, and we check whether your property falls under any association.",
            "providence-lakes": "Providence Lakes is a large planned area in Brandon made up of many separately named sub-communities, each with its own association rules. We confirm which set covers your lot before we quote a style.",
            "heather-lakes": "Heather Lakes is a Brandon neighborhood of mostly single-family homes. Many fences here are due for replacement, and we check whether your subdivision has an association before you choose a design.",
        },
    },
}


# ---------------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Brandon homes that pass inspection and stay that way.",
        intro=["A pool barrier is a safety device first and a fence second. Around Brandon we build new barriers for new pools and replace older ones whose gates no longer close on their own, a common failure."],
        local=("Old barriers, new pools", [
            "On older Brandon properties, the pool fence has often been there for years and the self-closing hinge has quietly given up. On newer ones, the yard fence frequently doubles as the barrier, so every gate in it has to meet pool rules. We check both situations the same way: swing every gate, test every latch, and look for anything on the outside a child could climb.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="Check your Brandon pool barrier before Hillsborough County does.",
        intro=["Brandon is unincorporated Hillsborough County, so a pool inspection here is a county inspection. The barrier law is statewide. Run through this list a few days before the inspector arrives and fix what you find."],
        local=("Common failures to look for", [
            "Watch for gates that swing shut but don't latch, gaps that have opened under the fence where soil washed out, and a pool pump or AC unit sitting close enough to the outside of the fence to act as a step. All three are cheap to fix ahead of time and expensive to fail.",
        ])),
    "fence-gates": dict(
        tagline="Walk gates and wide side gates for Brandon yards.",
        intro=["The gate takes more abuse than the rest of the fence combined. We size it for what actually goes through it, hang it on posts set deeper than the line posts, and frame it so it stays square."],
        local=("Trailers, boats and riding mowers", [
            "A lot of Brandon homeowners need more than a 4' walk gate: a trailer, a boat, a riding mower or a work truck has to get into the side or back yard. We measure the widest thing you'll pull through, add room to spare, and build a double drive gate with a drop rod so both leaves stay put. If you're in an HOA, confirm that parking it there is allowed before we build.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for Brandon and Seffner properties.",
        intro=["A driveway gate closes off the front of the property, keeps dogs off the street and gives the house a finished edge. We build swing and slide gates and set them up to take an opener."],
        local=("Busy street out front", [
            "If your driveway opens onto a busy road, you don't want to sit in traffic waiting for a gate. Where the lot allows, we set the gate far enough back that the car is fully off the road while it opens. On a short drive, a slide gate can make better use of the space.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for Brandon homes, sized to the dog.",
        intro=["A dog fence works or it doesn't. We size it to your actual dog, close the gap at the bottom, and fit gate hardware your dog can't nose open."],
        local=("Dogs that bark at the road", [
            "A dog that can see cars and passersby through the fence will bark at them. If your yard faces a busy street, a solid privacy fence usually calms things down more than open aluminum. For small dogs in yards that can stay open, puppy picket aluminum closes the low gaps.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Brandon pool yards and small dogs.",
        intro=["Small dog, open aluminum fence, gaps the dog fits through. Puppy picket panels fix exactly that problem: extra pickets down low, same look from across the yard."],
        local=("When open fencing makes sense here", [
            "Around Brandon, puppy picket usually comes up around pools, where homeowners want to keep the view of the water and also have a small dog. If your yard faces a busy road instead, a solid fence may serve you better. If you're in an HOA, we confirm the style is allowed before we order.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing worn fences on Brandon homes of every age.",
        intro=["Some Brandon fences have stood for decades; some newer ones went up on posts that were never deep enough. Either way, when the posts move, it's time. We take the old fence out and build the new one, usually in a day or two on site."],
        local=("From an older ranch home to a newer subdivision", [
            "On older streets, we're usually replacing weathered wood or rusted chain link, and homeowners often switch to vinyl so they stop painting. On newer streets, the HOA often dictates material and color, so we confirm the approved options first. Tear-out and haul-away show up on the quote as their own line.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm fence repair for Brandon homes.",
        intro=["After a storm, deal with safety first and the fence second. Then call us: we secure pool barriers and dog yards first and work through the rest."],
        local=("Trees and tall solid fences", [
            "Established Brandon neighborhoods have mature trees, and a falling limb takes out a fence section faster than wind does. Tall solid privacy fences also catch more wind than open ones. When we rebuild, we set posts deeper and talk with you about whether a slightly more open design makes sense on the most exposed run.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Florida pool barrier law", "Gates that self-close and self-latch", "Aluminum or vinyl", "Old barriers tested and fixed", "County inspection in mind"],
        sections=[
            ("What the law asks for", [f"Florida requires a residential pool barrier at least 4 feet high on the outside, going all the way around the pool, set back from the water's edge, with no way for a young child to get through, under or over it ({LAW}). Gates open outward, away from the pool, and close and latch by themselves, with the latch release out of a child's reach."]),
            ("Testing an existing barrier", ["Open each gate a little and let go, then all the way and let go. If it doesn't shut and latch both times, the hinge or latch needs replacing. We can do that without replacing the whole fence."]),
            ("Aluminum or vinyl", ["Aluminum keeps the pool in view from the house. Vinyl gives privacy from the neighbors or the street. Either can be built as a compliant barrier as long as the outside face gives no footholds."]),
        ],
        faqs=[("Can my backyard fence be the pool barrier?", "Yes, if it fully encloses the pool and every section and gate meets the barrier requirements."),
              ("My pool gate doesn't latch anymore. Do I need a new fence?", "Usually not. New hinges or a new latch often solves it."),
              ("Is a fence the only option?", f"No. For new pools, Florida also recognizes approved covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Every gate closes and latches", "4' minimum, measured outside", "No washouts under the fence", "Nothing climbable outside", "House doors to pool protected"],
        sections=[
            ("How to read this list", [f"These items come from Florida's pool barrier law ({LAW}). The Hillsborough County inspector also applies the building code, so this is a pre-check, not a pass."]),
            ("The gate test", ["Let the gate go from half open, then from fully open. It should close and latch both times, open away from the pool and have its release on the pool side, out of a child's reach."]),
            ("Height and the bottom edge", ["Measure 4 feet from the outside at the lowest point. Walk the bottom of the fence for spots where soil has washed out and opened a gap."]),
            ("Next to the fence", [f"Pumps, AC units, planters and furniture on the outside can serve as a step. Doors and windows from the house to the pool area need an approved safety feature ({FEAT})."]),
        ],
        faqs=[("What fails most often?", "Gates that close but don't latch every time."),
              ("Can you fix my barrier before the inspection?", "Yes. Book a visit and we'll walk it, test it and quote any fixes."),
              ("Does my old pool fence still meet the rules?", "It may. Test the gates and check the gaps; we can confirm on site.")]),
    "fence-gates": dict(
        glance=["Sized to what passes through", "Framed to stay square", "Double gates for trailers and boats", "Drop rods on wide gates", "Self-closing pool hardware"],
        sections=[
            ("Picking a width", ["A 4' walk gate handles people and trash bins. Riding mowers usually want 5'. Trailers, boats and vehicles call for a double drive gate sized to the widest load plus clearance."]),
            ("Why gates sag", ["Undersized posts, shallow posts or no frame inside the gate. We use internal metal frames on vinyl and wood gates and set gate posts deeper than the rest."]),
            ("Hardware that matters", ["Self-closing hinges and gravity latches for pools and pets, drop rods for double gates, and a latch a dog can't bump open."]),
        ],
        faqs=[("Can you widen my existing gate?", "Often, by resetting a post and building a new gate or a double gate."),
              ("Will a double gate sag over time?", "Not if the posts and frame are built for the span."),
              ("Can I add a gate to my current fence?", "Usually, on most fence types.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Ready for an opener", "Set back from the road", "Matches your fence", "Opener quoted separately"],
        sections=[
            ("Swing or slide", ["A swing gate needs a level, clear arc on the inside. A slide gate needs room alongside the fence and handles sloped or short driveways better."]),
            ("Getting off the road", ["On a busy street, set the gate back far enough that the car clears the road while it opens, if the lot allows."]),
            ("Openers", ["Openers are quoted as their own line, covering the operator, safety sensors and power. Automated gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can I add an opener later?", "Yes, if the gate and posts are built for it now."),
              ("Does an HOA need to approve a driveway gate?", "If you're in one, almost always."),
              ("Is solar an option?", "Often, when power is far from the gate.")]),
    "dog-fence": dict(
        glance=["Height matched to your dog", "No gaps at the bottom", "Solid panels for reactive dogs", "Dig guard if needed", "Dog-proof latches"],
        sections=[
            ("How tall", ["4' holds most small and medium dogs. Jumpers, climbers and big athletic breeds usually need 5' or 6'."]),
            ("Solid or open", ["Solid privacy panels cut down on barking at the street. Open aluminum with puppy picket panels works for small dogs where you want to keep the view."]),
            ("Diggers and gates", ["A buried wire dig guard stops tunneling. Most escapes are through a gate, so we fit self-closing hinges and latches a dog can't nudge."]),
        ],
        faqs=[("What height for a large dog?", "Usually 5' to 6'."),
              ("My dog barks at everything going by. What helps?", "A solid privacy fence that blocks the view of the street."),
              ("Can you dog-proof my existing fence?", "Often, with a dig guard, new latches or bottom fill.")]),
    "puppy-picket-fence": dict(
        glance=["Extra pickets along the bottom", "Same open aluminum look", "Good around pools", "Matching self-closing gates", "No rust, no paint"],
        sections=[
            ("What's different about it", ["A puppy picket panel is an aluminum panel with short added pickets in the lowest section, typically the bottom 12 to 18 inches. That narrows the gap down there from just under 4 inches to roughly 2."]),
            ("Who it's for", ["Toy breeds, small dogs and puppies. It won't contain a dog that jumps or climbs; that needs height or a solid fence."]),
            ("Finishing it right", ["Use matching puppy picket gates with self-closing hinges, keep the bottom rail close to grade, and add a dig guard for a digger."]),
        ],
        faqs=[("Does puppy picket cost more?", "Some, since each panel has more pickets. We can quote both so you can compare."),
              ("Can I add it to my existing aluminum fence?", "Sometimes. Send us a photo of your style."),
              ("Will my HOA allow it?", "Where open aluminum is allowed it usually is, since it reads as the same style. We confirm first.")]),
    "fence-replacement": dict(
        glance=["Old fence torn out and hauled", "New posts at proper depth", "Switch materials if you like", "HOA and county checked", "Tear-out listed separately"],
        sections=[
            ("Repair or replace?", ["A few bad boards or one loose post: repair. Posts leaning along the run, or rot and rust in several spots: replace."]),
            ("What happens, in order", ["Measure and quote, HOA approval if you have one, any county permit, then tear-out and install, usually back to back."]),
            ("Changing materials", ["Replacement is the natural time to move from wood or chain link to vinyl or aluminum, subject to any HOA rules."]),
        ],
        faqs=[("Can you reuse my old posts?", "Rarely. New posts are what make the new fence last."),
              ("Will my yard be torn up?", "We work along the fence line and haul off the old material and debris."),
              ("How long does it take?", "Typically one to two days on site.")]),
    "hurricane-fence-repair": dict(
        glance=["Stay clear of downed lines", "Photos before cleanup", "Pool barriers first", "Repair-or-replace in writing", "Deeper posts on rebuilds"],
        sections=[
            ("First steps", ["Keep away from downed power lines, take pictures of every damaged section, close up and from a distance, before any cleanup, and keep kids and pets away from a pool if its barrier is down."]),
            ("Repair or replace", ["If the posts are still firm, swapping the broken panels or boards is usually enough. A run of leaning or lifted posts usually means rebuilding that run."]),
            ("Rebuilding stronger", ["Deeper posts and sturdier panels hold up better. On the most exposed run, a design with some gaps lets wind through."]),
        ],
        faqs=[("Will my homeowner's policy pay?", "That's between you and your insurer; wind coverage varies by policy. We'll give you a written estimate to send them."),
              ("Does the HOA have to sign off on the rebuild?", "Putting back the same fence usually isn't treated like a new one. Changing the design typically goes back through review."),
              ("How soon can you come?", "Call as soon as it's safe. If the downed section was a pool barrier or the only thing keeping a dog in, say so and it moves up the list.")]),
}

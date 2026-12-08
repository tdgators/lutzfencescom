# -*- coding: utf-8 -*-
"""wesleychapelfencing.com — its own look and its own words.

Voice: plain-spoken and planner-minded. Short sentences, a written scope, a clear order of steps,
and no surprises. Audience: busy, commuting households in Wesley Chapel's master-planned
communities along the I-75 / SR 56 corridor (HOAs, often CDDs, new construction, builder fences
due for an upgrade, pools, pets, pond and preserve lots). Not Starkey's "kids and dogs" tone and
not North Tampa's refined HOA tone.
Permits: Wesley Chapel is unincorporated Pasco County, so any permit goes through Pasco County.
Keep permit wording hedged (requirements depend on the fence and the address). Never name
manufacturers or quote numbers. Licensing/insurance wording must match sites.py. Territory FL42."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Communities verified as Wesley Chapel (unincorporated Pasco County); see the report for sources.
TOWNS = [
    ("Wesley Chapel", "wesley-chapel"), ("Wiregrass Ranch", "wiregrass-ranch"), ("Seven Oaks", "seven-oaks"),
    ("Meadow Pointe", "meadow-pointe"), ("Epperson", "epperson"), ("Union Park", "union-park"),
    ("Lexington Oaks", "lexington-oaks"),
]

COPY = dict(
    hero_lead="A clear plan, a written scope and an install date in writing for Wesley Chapel fences — HOA paperwork included.",
    why_local=("Owner-Operated", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly, who answer for every Wesley Chapel job."),
    about_lead="Wesley Chapel Fencing is the Wesley Chapel and Wiregrass team of 76 FENCE Tampa.",
    about_story=["Wesley Chapel Fencing is part of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly."],
    service_areas_meta="76 FENCE Tampa installs fences in Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe, Epperson, Union Park, and Lexington Oaks.",
    faq_lead="Straight answers for Wesley Chapel homeowners.",
    local_section=None,
    local_faqs=[],
    town_intros=[
        "Most {town} fence projects follow the same path: a site visit, a written scope, an HOA submission, then an install date. {brand} runs every step and tells you where things stand.",
        "{brand} replaces thin builder fences, adds pool barriers and fences pond lots across {town}. You get one written quote that lists every gate and every foot.",
        "If you live in {town}, your time is probably tight. {brand} keeps the visit short, sends the quote in writing and books the install around your week.",
        "Before anything is ordered for a {town} yard, {brand} checks the HOA guidelines, the lot survey and any easement along the back line, so install day goes to plan.",
    ],
    town_why=[
        "Tom &amp; Kate Donnelly own and run {brand}, so a {town} homeowner with a question reaches the people who made the plan.",
        "Each {town} fence is covered by the manufacturer's material warranty and by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
        "We're licensed in Hillsborough, Pasco, and Hernando counties and fully insured, and we sort out any Pasco County permit a {town} job needs.",
    ],
    town_permit=[
        "{town} sits in unincorporated Pasco County, so there's no city permit office involved; any permit your fence needs is a Pasco County permit. Requirements depend on the fence and the lot, and we check them for your address.",
        "Most {town} neighborhoods have an HOA, and some areas also have a CDD that looks after ponds and common land. We read the rules that apply to your lot before we draw the fence line.",
    ],
)

THEME = dict(
    body_class="theme-rugged",
    fonts_href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Barlow Semi Condensed', 'Arial Narrow', Arial, sans-serif",
        "--font-body": "'IBM Plex Sans', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--head-spacing": ".01em",
        "--accent": "#2557d6",
        "--accent-dark": "#1b2433",
        "--eyebrow": "#2557d6",
        "--alt-bg": "#f2f4f8",
        "--hero-eyebrow": "#a9c1ff",
        "--hero-bg": "linear-gradient(125deg, #141c2b 0%, #24324a 100%)",
        "--btn-radius": "6px",
        "--section-pad": "68px",
    },
    hero="split",
    hero_image="hero/westchase-hero.webp",  # reused from westchase (AI scenery)
    hero_video="westchase-hero.mp4",
    home_sections=[
        ("process", False), ("local", True), ("services", False), ("neighborhoods", True), ("why", False),
        ("reviews", True), ("warranty", False), ("pricing", True), ("faq", False),
    ],
    detail_layout="cards",
    town_sections=["intro", "materials", "nearby", "faq"],
)

LICENSED = "Licensed in Hillsborough, Pasco, and Hernando counties and fully insured. Our crews are covered by general liability and workers' comp."

CONTENT = {
    "labels": {"estimate": "Book a Site Visit", "glance": "Quick Facts", "or_call": "or call", "read_more": "Details &rarr;",
               "related_materials": "Other Materials", "related_styles": "Related Styles",
               "related_commercial": "More for Communities &amp; Businesses", "related_other": "Related Services",
               "modal_title": "Book Your Free Site Visit"},
    "reviews": {"picks": ['elizabeth_h', 'delores', 'craig', 'miguel', 'margarita', 'mik'],
                "title": "Wesley Chapel Fencing Reviews",
                "lead": "Real Google reviews from 76 FENCE Tampa customers.",
                "leave_title": "Did We Build Your Wesley Chapel Fence?",
                "leave_text": "A short Google review helps your neighbors pick a contractor. It only takes a minute.",
                "cta_title": "Want the Same Experience?",
                "cta_sub": "Book a free site visit and get a written, line-item quote.",
                "meta_title": "Reviews | Wesley Chapel Fencing by 76 FENCE Tampa",
                "meta": "5-star Google reviews of 76 FENCE Tampa, the team behind Wesley Chapel Fencing. Read them, or leave one of your own.",
                "intro": "76 FENCE Tampa has two Google Business Profiles, one for the Lutz office and one for the Tampa office, and both carry a 5.0-star rating. Below is a sample; the full reviews are on Google."},
    "financing": {"title": "Pay for Your Fence Over Time", "lead": "Wisetack financing, set up alongside your written quote.",
                  "cta_title": "Ask for Financing at Your Site Visit",
                  "cta_sub": "We'll send the written quote and you can check Wisetack options against it.",
                  "intro": "If you'd rather spread the cost out, ask for Wisetack financing at your site visit. You can check your options and choose a monthly plan before the install is booked."},
    "care": {"title": "Fence Care Without the Weekend Project",
             "lead": "Short upkeep routines for vinyl, aluminum, wood and chain link in Wesley Chapel yards.",
             "intro": "A few minutes a season keeps most fences working. Here's what to check, by material, and what to do when a gate or latch stops behaving.",
             "cta_title": "Gate Sagging or Post Loose?",
             "cta_sub": "We repair most fence types in Wesley Chapel, including ones another company installed.",
             "local": {"title": "Sprinklers, Ponds &amp; Pool Gates", "paragraphs": [
        "Irrigation heads that spray a fence all summer leave stains and speed up wear on wood. Aim them away from the fence line, and rinse vinyl when you see buildup.",
        "On pond and preserve lots, keep vines and brush trimmed back from the fence. Once a quarter, open each pool gate and let it go: it should swing shut and latch without help."]}},
    "footer_about": "Wesley Chapel Fencing (wesleychapelfencing.com) is the Wesley Chapel website of 76 FENCE Tampa, a member of the national 76 FENCE network, serving Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe, Epperson, Union Park, and Lexington Oaks.",
    "cta": {"title": "Get Your Fence on the Calendar", "sub": "Book a free site visit in Wesley Chapel and get a written quote you can take to your HOA."},
    "warranty_box": {
        "eyebrow": "In writing",
        "title": "76 Weeks of Workmanship Coverage",
        "text": "Install day starts the clock. For {weeks} weeks ({approx}), the {issuer} {name} means any defect in the way we put up {context} is ours to correct, free of charge. Material defects fall under the manufacturer's own warranty.",
    },

    "home": {
        "meta_title": "Wesley Chapel Fencing | Fence Installation in Wesley Chapel, FL — 76 FENCE Tampa",
        "meta_description": "Fence installation for Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe and Epperson. Written quotes, HOA packets, licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Wesley Chapel Fencing · 76 FENCE Tampa",
            "h1": "Wesley Chapel Fences, Planned and Built on Schedule",
            "lead": "One site visit, one written quote, one HOA packet, one install date. We fence Wesley Chapel's newer communities without the back-and-forth.",
            "cta": "Book a Site Visit",
            "badges": ["Written Scope &amp; Quote", "HOA Packet Prepared", '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>'],
        },
        "process": {
            "eyebrow": "The Plan",
            "title": "Four Steps From Quote to Finished Fence",
            "intro": "You'll know what happens next at every stage.",
            "steps": [
                ("1. Site Visit", "We walk the lot, measure, mark gates and check your survey for easements and pond setbacks."),
                ("2. Written Scope", "You get a quote that lists material, height, color, gates and footage, line by line."),
                ("3. HOA &amp; County", "We prepare the HOA submission and confirm what Pasco County needs for your address."),
                ("4. Install", "Once you're approved, we set a date, build the fence and leave the site clean."),
            ],
        },
        "local": {
            "eyebrow": "Built for Wesley Chapel",
            "title": "What Wesley Chapel Lots Need From a Fence",
            "intro": "Newer homes, active HOAs, water out back and a pool on the way. These four come up on almost every visit.",
            "cards": [
                ("Builder Fence Upgrades", "Many new homes come with a light-duty builder fence or none at all. We replace or extend it with heavier panels and properly set posts."),
                ("HOA &amp; CDD Rules", "Associations here usually set the style, color and height. We work from your community's guidelines and assemble the submission."),
                ("Pond &amp; Preserve Lots", "Open aluminum keeps the water view and still closes off the yard. We check easements before we lay out the back line."),
                ("Pool Barriers", "Self-closing, self-latching gates and barriers built to Florida's pool safety law, timed to your pool's final inspection."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "Fence Materials for Wesley Chapel Homes",
            "intro": "Each material does one job best. Here's the short version.",
            "more": "Details &rarr;",
        },
        "neighborhoods": {
            "eyebrow": "Communities",
            "title": "Where We Fence Around Wesley Chapel",
            "intro": "Pick your community for local notes on HOAs, lots and permits.",
            "more": "Community details &rarr;",
        },
        "why": {
            "eyebrow": "Why Us",
            "title": "Straightforward From First Call to Final Walkthrough",
            "intro": "Wesley Chapel Fencing is 76 FENCE Tampa, owned and run by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("Line-Item Quotes", "Footage, gates, hardware and removal are listed separately, so you can see exactly what you're paying for."),
                ("76-Week Workmanship Warranty", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers the install; the manufacturer covers the materials."),
                ("HOA Submissions Prepared", "Drawings, product details and a marked-up survey, ready for your review committee."),
                ("Pasco County Permits", "We check what Pasco County requires for your fence and file any permit it needs."),
                ("Wisetack Financing", "Spread the cost into monthly payments with <a href=\"financing.html\">Wisetack financing</a>."),
            ],
        },
        "reviews": {
            "eyebrow": "Reviews",
            "title": "What Customers Say About 76 FENCE Tampa",
            "intro": "Both of our Google Business Profiles, Lutz and Tampa, are rated 5.0 stars.",
        },
        "pricing": {
            "eyebrow": "Cost",
            "title": "Budgeting for a Wesley Chapel Fence",
            "intro": "Use the table for a ballpark by lot size and fence type. Your written quote will show your exact footage, gates and any removal of an old builder fence.",
            "button": "See the Pricing Guide",
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "Wesley Chapel and the SR 56 Corridor",
            "intro": "We work across Wesley Chapel's communities on both sides of I-75.",
        },
        "faq": {"eyebrow": "FAQ", "title": "Quick Answers"},
    },

    "about": {
        "title": "About Wesley Chapel Fencing",
        "lead": "76 FENCE Tampa's Wesley Chapel team, owned and run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Who We Are",
        "story_title": "Organized Fencing for a Busy Area",
        "story": [
            "Wesley Chapel Fencing is part of 76 FENCE Tampa, the locally owned 76 FENCE location run by Tom &amp; Kate Donnelly. We build and repair fences in Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe, Epperson, Union Park, and Lexington Oaks.",
            "Wesley Chapel homeowners tend to want the same things from a contractor: a quote that's easy to read, help with the HOA, and an install that happens when it was promised. Our process is built around those three.",
            "Being part of the national 76 FENCE network gives us training and supplier relationships. Being owner-operated means the people who signed off on your plan are the people you call.",
        ],
        "owners_eyebrow": "Ownership",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom has more than 20 years in information technology for the banking and finance industries, where he worked as a principal engineer and led teams around the world. He brings that same planning discipline to measuring lots and laying out fence lines.",
        "kate": "Kate has more than 20 years as an intelligence analyst for the federal government and holds a master's degree. She runs the paperwork side, from HOA submissions to permits to the install calendar, with the same eye for detail.",
        "cta_title": "Start With a Site Visit",
        "cta_sub": "Book a free visit and get a written quote from the owners' team.",
        "meta": "Wesley Chapel Fencing is 76 FENCE Tampa, owned by Tom and Kate Donnelly, serving Wesley Chapel, Wiregrass Ranch, Seven Oaks, Meadow Pointe, and Epperson.",
    },
    "areas": {
        "title": "Wesley Chapel Service Area",
        "lead": "Fence installation and repair across Wesley Chapel's communities in Pasco County.",
        "h2": "Communities on Our Route",
        "intro": "Select a community for local notes. If yours isn't listed but it's nearby, call and ask.",
    },
    "contact": {
        "title": "Book a Free Site Visit",
        "lead": "Send a few details about your lot and we'll set up a time to measure.",
        "side_html": "<div class=\"divider\"></div><h3>Helpful to Have Ready</h3><p>Your property survey, your HOA's fence guidelines if you have them, and a note about any pool, pets or pond out back. With those in hand, the site visit is quicker and the quote is more accurate.</p>",
    },
    "faq": {
        "title": "Wesley Chapel Fence FAQ",
        "lead": "HOAs, Pasco County permits, timing, pools and builder fences.",
        "cta_title": "Have a Question We Didn't Cover?",
        "cta_sub": "Call and we'll give you a straight answer.",
    },
    "faqs": [
        ("Does my Wesley Chapel HOA have to approve the fence?",
         "Almost certainly. Most Wesley Chapel communities have fence guidelines and a review step before anything goes in. We prepare the submission for you; our <a href=\"hoa-fence-approval-guide.html\">HOA approval guide</a> explains what's usually included."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, including general liability and workers' compensation. Ask and we'll send a certificate of insurance."),
        ("Who issues fence permits in Wesley Chapel?",
         "Wesley Chapel is unincorporated, so it's Pasco County, not a city. Whether your fence needs a permit depends on what you're building and where, and pool barriers have their own rules. We check for your address and handle any permit that's required."),
        ("How long does the whole process take?",
         "On site, most residential fences take one to two days. The overall timeline is usually set by HOA review and any county permit, so we start the paperwork as soon as you approve the quote."),
        ("Can you replace the fence the builder put in?",
         "Yes. We remove the old fence and set new posts and panels, often back to back on the same day. It's also a good moment to change material or add a gate, if your HOA allows it."),
        ("What fence works on a pond or preserve lot?",
         "Usually open aluminum, which many associations require on water and preserve lots anyway. We confirm easements and setbacks on your survey before we lay out the line."),
        ("Do you build pool fences that meet Florida law?",
         "Yes. We build pool barriers with self-closing, self-latching gates to Florida's pool safety requirements, and we can time the work to your pool builder's final inspection."),
        ("What's included in the written quote?",
         "Material, height, color, total footage, each gate, hardware, and removal of any old fence, each listed separately. There's no obligation."),
        ("What does the warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers defects in how we installed and assembled the fence. Materials are covered separately by the manufacturer."),
        ("Will my fence block the drainage easement behind my house?",
         "It shouldn't, and we plan so it doesn't. Many back lines here include drainage or utility easements, and some associations restrict fencing inside them. We mark them from your survey and adjust the layout before you submit to the HOA."),
        ("What's a CDD, and does it affect my fence?",
         "Many Wesley Chapel communities have a Community Development District that maintains ponds, drainage and common areas. Depending on your lot, its land or easements can sit along your back line, so we check the survey before we set posts."),
        ("Can I finance a fence?",
         "Yes. Ask about Wisetack financing at your site visit."),
    ],
    "gallery": {
        "title": "Fence Types We Install in Wesley Chapel",
        "lead": "The materials and styles Wesley Chapel homeowners ask about most.",
        "meta": "Vinyl, aluminum, wood, composite and more: fence types 76 FENCE Tampa installs in Wesley Chapel, Wiregrass Ranch and Seven Oaks.",
        "label": "{cat} &middot; Wesley Chapel",
        "intro_html": "<p class=\"hub-intro\">Use this as a quick reference before your site visit. Aluminum for pond and pool lots, vinyl for privacy between close neighbors, and a few other options. Select a type for the details.</p>",
        "tiles": [("Aluminum", "aluminum", "aluminum-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Community &amp; HOA", "security", "hoa-fencing.html"), ("Split Rail", "split-rail", "split-rail-fence.html")],
    },
    "pricing": {
        "title": "Fence Costs in Wesley Chapel",
        "lead": "Ballpark numbers for Wesley Chapel lots, to set a budget before anyone measures.",
        "intro_html": "<p style=\"max-width:760px\">Many Wesley Chapel backyards are new-construction lots of similar size, so the ranges below are a reasonable first estimate. The written quote replaces these with your actual footage, gates and options.</p>",
        "factors": [
            ("Linear Footage", "The biggest single factor: more feet means more material and more labor."),
            ("Builder Fence Removal", "Taking out an existing builder fence is priced as its own line item."),
            ("Gates &amp; Pool Hardware", "Each gate is its own line item; pool gates also carry self-closing, self-latching hinges and latches."),
        ],
        "cta_title": "Get Your Exact Number",
        "cta_sub": "We'll measure your lot and send a line-item quote.",
        "meta": "Typical fence installation costs in Wesley Chapel, FL by material and yard size, plus the factors that change your price.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Compare materials quickly and pick one your HOA will approve.",
        "intro": ["In Wesley Chapel's newer communities, aluminum and vinyl make up most of what we build, and composite is gaining ground. Here's what each one is good at."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Privacy between close neighbors, with almost no upkeep.",
            "meta": "Vinyl privacy fence installation in Wesley Chapel, Wiregrass Ranch and Union Park.",
            "intro": ["New-construction lots in Wesley Chapel often sit close together. A vinyl privacy fence screens the neighbors' windows and needs nothing more than an occasional hose-down."],
            "sections": [
                ("Matching your HOA", ["Communities often limit vinyl to set colors, commonly white or tan. We confirm your association's approved options before we quote."]),
                ("Replacing a builder fence", ["When vinyl replaces a light-duty builder fence, we reset the posts and use heavier panels, so the new run stays straight."]),
            ],
            "glance": ["No painting or sealing", "Full privacy", "HOA color options", "Pool gates available"],
        },
        "aluminum-fence": {
            "tagline": "The standard choice for pond, preserve and pool lots.",
            "meta": "Aluminum pool and pond-lot fence installation in Wesley Chapel and Epperson.",
            "intro": ["Aluminum closes off the yard without hiding the water or the woods behind it. It doesn't rust, and many Wesley Chapel associations require an open style on lots that back up to a pond or preserve."],
            "sections": [
                ("Pool barriers", ["We build aluminum pool barriers with self-closing, self-latching gates to Florida's pool safety requirements."]),
                ("Small dogs", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add short pickets along the bottom to close the gaps small dogs fit through."]),
            ],
            "glance": ["Rust-free", "Keeps the view", "Pool-code builds", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "A natural look at a lower starting price.",
            "meta": "Wood fence installation in Wesley Chapel and Seven Oaks.",
            "intro": ["Wood costs less up front and looks warm, though it needs sealing to hold up. It's more common in Wesley Chapel's established neighborhoods than in the newest ones."],
            "sections": [("Maintenance", ["Plan to seal or stain within the first year and again every few years to slow weathering."])],
            "glance": ["Pine or cedar", "Lower upfront cost", "Needs sealing"],
        },
        "composite-fence": {
            "tagline": "The look of wood, without the sealing schedule.",
            "meta": "Composite fence installation in Wiregrass Ranch and Wesley Chapel.",
            "intro": ["Composite looks like wood but doesn't rot or need staining. It suits homeowners who want a premium privacy fence and no maintenance list."],
            "sections": [],
            "glance": ["No staining", "Wood appearance"],
        },
        "chain-link-fence": {
            "tagline": "Practical fencing for side yards and dog runs.",
            "meta": "Chain link fence installation in Wesley Chapel.",
            "intro": ["Chain link is the most economical option for utility areas, dog runs and larger lots where an HOA allows it. Black vinyl-coated chain link is less noticeable."],
            "sections": [],
            "glance": ["Lowest cost", "Black coating available"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel fencing and entry gates.",
            "meta": "Ornamental steel fence and gate installation in Wesley Chapel and Lexington Oaks.",
            "intro": ["Powder-coated ornamental steel and matching gates work for front entries and larger properties that want something heavier than aluminum."],
            "sections": [],
            "glance": ["Powder-coated finish", "Matching gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "The styles Wesley Chapel homeowners pick most, and where each one fits."},
    "styles": {
        "privacy-fence": {"desc": "Solid panels that block the view from next door.", "tagline": "Screen out the neighbors.", "meta": "Privacy fence installation in Wesley Chapel and Union Park.", "intro": ["On tight new-construction lots, a 6' privacy fence is the quickest way to make a backyard feel like your own."], "sections": [], "glance": ["Typically 6'", "Vinyl or composite"]},
        "semi-privacy-fence": {"desc": "Spaced boards that screen most of the view and let air through.", "tagline": "Screening with airflow.", "meta": "Semi-privacy fence installation in Wesley Chapel.", "intro": ["Semi-privacy fencing blocks most sightlines while letting the breeze move through the yard."], "sections": [], "glance": ["Lets air through"]},
        "horizontal-fence": {"desc": "Horizontal boards for a clean, current look.", "tagline": "A modern line.", "meta": "Horizontal fence installation in Wiregrass Ranch.", "intro": ["Horizontal fences suit newer home designs. Not every HOA allows them, so we check your guidelines first."], "sections": [], "glance": ["Modern look", "Check HOA first"]},
        "picket-fence": {"desc": "Low pickets that frame a front yard or garden.", "tagline": "Simple front-yard framing.", "meta": "Picket fence installation in Wesley Chapel and Meadow Pointe.", "intro": ["A short picket fence defines a front yard or garden bed without closing it off."], "sections": [], "glance": ["Usually 3' to 4'"]},
        "split-rail-fence": {"desc": "Open rails for marking lines on larger lots.", "tagline": "Mark the line, keep it open.", "meta": "Split rail fence installation in Wesley Chapel.", "intro": ["Split rail marks property lines on larger Wesley Chapel lots. Add wire mesh if it needs to hold a dog."], "sections": [], "glance": ["Open look", "Mesh option"]},
    },

    "commercial_hub": {
        "title": "Commercial &amp; Community Fencing",
        "lead": "Fencing for associations, CDDs and businesses around Wesley Chapel.",
        "intro": "Wesley Chapel keeps adding amenity centers, retail and offices, and each one needs fencing that's planned around a budget cycle and a board vote. We fence community pools, perimeters, pond edges and entry areas, plus business sites and dumpster pads. Every proposal is written so a board member or property manager can see the scope, the footage and the gates at a glance, and we schedule the work around residents and business hours.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Perimeter fencing and gates for commercial sites.", "tagline": "Secure perimeters for business sites.", "meta": "Commercial perimeter fencing in Wesley Chapel.", "intro": ["Chain link and steel perimeters with commercial-grade gates for business and industrial properties."], "sections": [], "glance": ["Commercial gates"]},
        "security-fencing": {"desc": "Fencing that controls access to a facility.", "tagline": "Controlled access.", "meta": "Security fencing in Wesley Chapel.", "intro": ["Ornamental and chain link security fencing with heavy-duty hardware for facilities that need controlled entry."], "sections": [], "glance": ["Heavy-duty hardware"]},
        "hoa-fencing": {"desc": "Fencing for community pools, perimeters and amenity areas.", "tagline": "Fencing for associations and CDDs.", "meta": "HOA and CDD fencing in Wesley Chapel communities.", "intro": ["We quote and install amenity, pool and perimeter fencing for associations and community development districts, with proposals written for board review."], "sections": [], "glance": ["Board-ready proposals"]},
        "dumpster-enclosures": {"desc": "Screened enclosures for dumpsters and service areas.", "tagline": "Hide the service area.", "meta": "Dumpster enclosures in Wesley Chapel.", "intro": ["Dumpster enclosures with gates wide enough for collection trucks, finished to match the property."], "sections": [], "glance": ["Truck-width gates"]},
    },
    "other": {
        "fence-repair": {"tagline": "Fix the gate, post or panel that's failing.", "meta": "Fence repair in Wesley Chapel.", "intro": ["We repair sagging gates, leaning posts and broken panels on most fence types, including fences we didn't build."], "sections": [], "glance": ["Gates, posts, panels"]},
        "fence-staining": {"tagline": "Protect a wood fence from sun and sprinklers.", "meta": "Fence staining in Wesley Chapel.", "intro": ["Stain and sealer slow the damage Florida sun and irrigation do to wood fencing."], "sections": [], "glance": ["Stain or sealer"]},
        "artificial-grass": {"tagline": "A green yard without mowing.", "meta": "Artificial grass installation in Wesley Chapel.", "intro": ["Synthetic turf for dog runs and side yards where grass won't grow, with no mowing or watering."], "sections": [], "glance": ["No mowing"]},
        "diy-fence": {"tagline": "Help for homeowners who build their own.", "meta": "DIY fence help in Wesley Chapel.", "intro": ["Materials at contractor pricing, post-hole digging and planning visits for do-it-yourself projects."], "sections": [], "glance": ["Contractor pricing"]},
        "deck-railing": {"tagline": "Railing that matches the fence.", "meta": "Railing installation in Wesley Chapel.", "intro": ["Aluminum, composite and wood railing for decks, porches and lanais."], "sections": [], "glance": ["Matches your fence"]},
        "retaining-walls": {"tagline": "Hold back soil and manage runoff.", "meta": "Retaining walls in Wesley Chapel.", "intro": ["Retaining walls level sloped areas and control runoff, giving a fence firm ground to stand on."], "sections": [], "glance": ["Runoff control"]},
    },

    "towns": {
        "title": "Fence Installation in {town}",
        "lead": "Written quotes, HOA packets and scheduled installs for {town} homes, from 76 FENCE Tampa.",
        "materials_eyebrow": "Materials",
        "materials_title": "What We Install in {town}",
        "nearby_title": "Other Communities Nearby",
        "faq_title": "{town} Fence Questions",
        "cta_title": "Book a {town} Site Visit",
        "cta_sub": "We'll measure the lot and send a line-item quote.",
        "meta_title": "{town} Fence Installation | Wesley Chapel Fencing by 76 FENCE Tampa",
        "meta_description": "Fence installation in {town}, FL with written quotes, HOA packets and Pasco County permits handled. 76 FENCE Tampa, licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", built for {town} lots.",
        "snippets": {
            "vinyl-fence": "Low-upkeep vinyl privacy",
            "wood-fence": "Pine and cedar wood",
            "aluminum-fence": "Aluminum for pools, ponds and preserves",
            "chain-link-fence": "Economical chain link",
            "composite-fence": "Composite with a wood look",
            "steel-wrought-iron-fence": "Ornamental steel and entry gates",
        },
        "faq_picks": [0, 2, 4, 5],
        "notes": {
            "wesley-chapel": "Wesley Chapel is unincorporated Pasco County: mostly master-planned communities with HOAs, plus some older neighborhoods and larger lots outside them.",
            "wiregrass-ranch": "Wiregrass Ranch is a large master-planned area with many newer neighborhoods, each with its own association guidelines for fences.",
            "seven-oaks": "Seven Oaks is one of Wesley Chapel's more established communities, where pond lots and pools are common and fence standards come from the HOA.",
            "meadow-pointe": "Meadow Pointe is made up of many separate neighborhoods, so fence rules can change from one section to the next. We check which set applies to your street.",
            "epperson": "Epperson, the community built around a crystal lagoon, is newer construction where many homes are getting their first fence or upgrading a builder fence.",
            "union-park": "Union Park, near SR 56 and Meadow Pointe Boulevard, has newer single-family homes and townhomes on compact lots, so privacy fencing is a frequent request.",
            "lexington-oaks": "Lexington Oaks is an established golf community, and lots near the course or ponds often call for open aluminum that keeps the view.",
        },
    },
    "hoa_guide": {
        "title": "HOA Fence Approval in Wesley Chapel",
        "lead": "What Wesley Chapel associations usually ask for, and how we put the submission together.",
        "local": {
            "title": "How It Usually Works Here",
            "paragraphs": [
                "Nearly every Wesley Chapel community is master-planned, and most publish fence guidelines covering material, color, height and where the fence may sit on the lot. Approval typically comes before any work starts.",
                "Some communities also have a CDD that owns ponds, drainage areas or buffers next to homes. If your back line meets CDD land or an easement, that can affect placement, so we look at the survey first and flag it in the submission.",
            ],
        },
        "intro": "Wesley Chapel associations generally want to see the fence before it's built: what it's made of, how tall it is, what color, and exactly where it runs on the lot. Here's how the process typically goes and what to include.",
        "cta_title": "We'll Assemble Your HOA Submission",
        "cta_sub": "Drawings, product details and a marked survey, then the install once you're approved.",
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Wesley Chapel homes, ready for final inspection.",
        intro=["In Wesley Chapel, a pool is often added a year or two after closing. The barrier has to be finished and correct before the pool can pass final inspection, so we plan the fence and the pool schedule together."],
        local=("Pools on new-construction lots", [
            "On compact lots, the pool barrier and the yard fence are often the same fence, which means every gate has to meet pool rules. On pond lots, aluminum is the usual pick because it keeps the water view. We work from your pool builder's timeline so the barrier isn't the item holding up inspection.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="A pool barrier pre-check for Wesley Chapel and Pasco County homes.",
        intro=["Wesley Chapel is unincorporated Pasco County, so the pool inspection comes from the county. The state barrier law is the same statewide; use this list to check your barrier a few days ahead."],
        local=("What trips up new Wesley Chapel pools", [
            "On new pools, we often see a builder fence pressed into service as the pool barrier, with gates that swing the wrong way or don't latch on their own. Pool equipment pads set right next to the fence are another common miss. Both are cheaper to fix before the inspector arrives.",
        ])),
    "fence-gates": dict(
        tagline="Walk and drive gates for Wesley Chapel yards.",
        intro=["The gate is the part of a fence that gets used every day: trash bins, mowers, the dog. We size it for what goes through it and hang it so it stays square."],
        local=("Trash bins and side yards", [
            "On many Wesley Chapel lots, the side yard is narrow and the gate is where the trash and recycling bins come out each week. We plan gate width and swing around the bins and the AC unit, and we check whether your HOA wants the bins screened.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for Wesley Chapel properties.",
        intro=["In Wesley Chapel, a driveway gate usually makes sense on a larger lot or an older property outside the newest subdivisions, where the drive runs back from the road."],
        local=("Larger lots and HOA review", [
            "Where an association is involved, a driveway gate almost always needs approval because it faces the street. On larger lots, we set the gate back so a car can pull off the road while it opens, and build it ready for an opener if you may want one later.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for Wesley Chapel homes.",
        intro=["A dog fence has one job: the dog stays in the yard. We size it for the dog you have, not the average dog, and we fix the weak spots before they become escapes."],
        local=("Pond lots and wildlife", [
            "Lots backing onto ponds and preserves bring wildlife close to the yard, and plenty of dogs will try to chase it. Open aluminum with puppy picket panels or a dig guard keeps the dog home while you keep the view.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Wesley Chapel yards.",
        intro=["If you have a small dog and a lot that backs onto water or woods, puppy picket aluminum is the straightforward fix: the open fence your HOA expects, with the gaps closed down low."],
        local=("Open fences on water and preserve lots", [
            "Many Wesley Chapel associations call for open aluminum along ponds and preserves. Puppy picket panels look like the standard style from a distance, so they usually fit the guidelines. We confirm that with your HOA before we order, and we check the survey for easements on the back line.",
        ])),
    "fence-replacement": dict(
        tagline="Replace the builder fence in Wesley Chapel.",
        intro=["A builder fence can start leaning only a few years after closing. Replacing it is a one- or two-day job once the paperwork is done."],
        local=("Builder fences that don't hold up", [
            "Builder-installed fences are often light panels on shallow posts. We pull them out, reset posts at proper depth, and put up heavier panels in a color and style your HOA approves. Removal and haul-away go on the quote as their own line.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm fence repair for Wesley Chapel.",
        intro=["After a storm, the first fences to go down are usually the newest and lightest. We secure pool barriers first, then work through repairs and replacements."],
        local=("Open lots, light fences", [
            "Newer Wesley Chapel communities have few mature trees to break the wind, so a fence takes the full gust. If your builder fence went down, a rebuild with deeper posts and heavier panels is a sensible upgrade, and it's a good time to get the HOA submission moving.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Meets Florida pool barrier law", "Scheduled with your pool builder", "Gates that close and latch alone", "Aluminum for pond lots", "HOA-approved style"],
        sections=[
            ("The rules in brief", [f"Under Florida law, a residential pool barrier is at least 4 feet tall on the outside, surrounds the pool, sits back from the water and gives a small child no way under, through or over ({LAW}). Gates swing away from the pool and close and latch by themselves, with the release out of a child's reach."]),
            ("Timing it with the pool", ["Tell us when your pool is scheduled. We submit to the HOA early and book the install so the barrier is finished before the pool's final inspection."]),
            ("Material choice", ["Aluminum is the most common pick on pond and preserve lots because it keeps the view. Vinyl suits yards where privacy from the neighbors matters more. Either way, the outside face gives no footholds."]),
        ],
        faqs=[("Does my whole yard fence count as the pool barrier?", "It can, if it surrounds the pool and every part, including each gate, meets the barrier requirements."),
              ("When should I book the fence?", "As soon as the pool has a start date, so HOA approval doesn't hold up final inspection."),
              ("Is a fence the only option?", f"No. For new pools, Florida also lists covers, alarms and door devices as approved safety features ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gate closes and latches alone", "4' minimum measured outside", "No gaps under the bottom rail", "Equipment away from the fence", "Doors to the pool protected"],
        sections=[
            ("How to use this list", [f"These checks follow Florida's pool barrier law ({LAW}). The county inspector also applies the building code, so treat this as a pre-check, not a guarantee."]),
            ("Gate test", ["Open the gate partway and let go, then fully open and let go. It should close and latch both times, swing away from the pool and have the release on the pool side out of a child's reach."]),
            ("Height and gaps", ["Measure 4 feet from the outside at the lowest spot, especially where the yard slopes. Look for soil washed out under the bottom rail."]),
            ("Things next to the fence", [f"Pool pumps, AC units, planters and furniture on the outside can count as climbing aids. Doors that open onto the pool need an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Can a builder fence serve as the barrier?", "Only if it meets every requirement, gates included. Many need new hardware first."),
              ("What fails most often?", "Gates that don't close and latch reliably on their own."),
              ("Can you check my barrier before inspection?", "Yes. Book a visit and we'll walk it with you.")]),
    "fence-gates": dict(
        glance=["Sized for bins and mowers", "Steel-framed so they stay square", "Self-closing hinges available", "Double gates for trailers", "Pool-rated hardware"],
        sections=[
            ("Width", ["4' handles foot traffic and trash bins, 5' fits most riding mowers, and a double drive gate covers trailers, boats and vehicles."]),
            ("Keeping it square", ["Vinyl and wood gates go on internal metal frames, and gate posts go deeper than line posts so the gate doesn't drop over time."]),
            ("Closing on its own", ["Self-closing hinges and gravity latches matter for pools and pets. Pool gates must also open away from the water."]),
        ],
        faqs=[("Can I add a gate to my existing fence?", "Usually, yes, on most fence types."),
              ("Does the HOA need to see a new gate?", "Often, as part of the fence submission."),
              ("Why does my gate drag?", "Typically an undersized or shallow post, or no frame inside the gate.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Built ready for an opener", "Set back for pull-off", "Matched to your fence", "Openers quoted separately"],
        sections=[
            ("Swing or slide", ["Swing gates need a level arc to open into. Slide gates fit sloped drives, short setbacks and wide openings, as long as there's room alongside."]),
            ("Placement", ["On larger lots, setting the gate back from the road lets a car pull off while it opens."]),
            ("Openers", ["An opener is quoted as its own line, with the operator, sensors and power. Automated gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Does the HOA need to approve a driveway gate?", "In most communities, yes."),
              ("Can I add an opener later?", "Yes, if the gate and posts are built for it from the start."),
              ("Is solar power possible?", "Often, for gates far from the house.")]),
    "dog-fence": dict(
        glance=["Height for your dog", "Puppy picket for small breeds", "Dig guard on request", "Latches dogs can't open", "HOA-approved designs"],
        sections=[
            ("Height", ["4' holds most small and medium dogs. Jumpers, climbers and large athletic breeds usually need 5' to 6'."]),
            ("The bottom of the fence", ["Puppy picket panels close the low gaps on aluminum. A buried wire dig guard stops tunneling, which matters on soft ground near ponds."]),
            ("Gates", ["Most escapes are through a gate left open. Self-closing hinges and latches a dog can't nudge fix that."]),
        ],
        faqs=[("What height for a large dog?", "Usually 5' to 6', depending on the dog."),
              ("Will open aluminum work for a dog that barks at passersby?", "A privacy fence usually works better for reactive dogs."),
              ("Can you add a dig guard to my current fence?", "Often, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Tighter gaps along the bottom", "Fits open-fence HOA styles", "Keeps pond views", "Matching self-closing gates", "Rust-free aluminum"],
        sections=[
            ("How it's built", ["A puppy picket panel is a standard aluminum panel with short pickets added between the regular ones along the bottom, usually the lowest 12 to 18 inches. That cuts the gap there from just under 4 inches to about 2."]),
            ("When it makes sense", ["It's meant for toy breeds, small dogs and puppies. It won't stop a cat that climbs, and it isn't a fix for a dog that jumps; that calls for more height."]),
            ("Gates and edges", ["Order matching puppy picket gates with self-closing hinges, keep the bottom rail close to the ground, and add a dig guard if your dog digs."]),
        ],
        faqs=[("Will my HOA accept puppy picket?", "Usually, where open aluminum is allowed, because it reads as the same style. We confirm before ordering."),
              ("Can it be added to my current aluminum fence?", "Sometimes. Send a photo and we'll check your style."),
              ("Does it cost more than standard aluminum?", "Somewhat, because each panel has more pickets. Your quote shows both.")]),
    "fence-replacement": dict(
        glance=["Builder fence removed", "Posts reset at proper depth", "Heavier panels", "HOA submission prepared", "Removal listed on the quote"],
        sections=[
            ("Replace or repair", ["A few bad boards or one leaning post can be repaired. Posts moving along the whole run, or panels pulling loose in several spots, point to replacement."]),
            ("The order of work", ["Site visit and quote, HOA submission, any county permit, then removal and installation, usually back to back."]),
            ("Changing materials", ["Replacement is the easiest time to switch from wood to vinyl or aluminum, as long as your HOA approves the change."]),
        ],
        faqs=[("Why is my fence leaning after only a few years?", "Usually shallow posts or light panels."),
              ("Can you reuse the old posts?", "Rarely. New posts are what make the new fence last."),
              ("How long is install?", "Typically one to two days on site.")]),
    "hurricane-fence-repair": dict(
        glance=["Check for downed lines first", "Photograph before cleanup", "Pool barriers secured first", "Written repair-or-replace call", "Deeper posts on rebuilds"],
        sections=[
            ("First steps", ["Stay away from downed lines, photograph the damage from several angles before moving anything, and close off the pool area if the barrier is down."]),
            ("Repair or replace", ["Broken panels on solid posts can usually be repaired. Posts that are leaning or lifted along a run usually mean replacement."]),
            ("Rebuilding", ["Deeper posts and heavier panels hold up far better than light builder fences. Open designs let wind pass through."]),
        ],
        faqs=[("Will insurance cover it?", "Many policies cover wind damage; check with your agent. We provide written estimates."),
              ("Do I need HOA approval to rebuild?", "Like-for-like repairs often don't; a new design usually does."),
              ("How quickly can you come out?", "Call early, and tell us if the fence is a pool barrier or holds pets in.")]),
}

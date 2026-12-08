# -*- coding: utf-8 -*-
"""zephyrhillsfencing.com — its own look and its own words.

Voice: the "which Zephyrhills is yours?" site. The same town holds four very different kinds of
address: older streets inside city limits (including the downtown historic district), 55+ and
manufactured-home communities with park or association rules, new subdivisions spreading east from
Wesley Chapel, and country lots on the outskirts under Pasco County. The right fence, and who has a
say in it, depends on which one you live in, so the angle is "start with the address". Friendly,
orienting, plain-spoken; a local guide sorting out the situation before talking materials.
Not Spring Hill's neighborly honest-price tone, not Wesley Chapel's crisp-planner tone, not Brandon's
privacy-from-roads tone, not Valrico's porch-to-acre tone, not Brooksville's rural practical tone.
Permits: the City of Zephyrhills is incorporated (Wikipedia: incorporated 1914), so homes inside city
limits go through the city; the CDPs and other unincorporated areas go through Pasco County. Keep the
wording hedged ("we check your address and handle any permit that's needed"). Never name
manufacturers or quote code numbers, heights or setbacks beyond the pool statute. Licensing and
insurance wording must match sites.py. Territory FL40/FL42.

Town locations checked Dec 2026: Zephyrhills is a city in Pasco County, incorporated 1914 (Wikipedia);
Zephyrhills North (28.249N 82.165W), Zephyrhills South (28.215N 82.189W) and Zephyrhills West
(28.242N 82.196W) are Pasco County CDPs (Wikipedia / Census), placed against the city centre at about
28.233N 82.181W; Crystal Springs is a Pasco County CDP at 28.184N 82.138W, southeast of the city
(Wikipedia / Census); Lake Bernadette is a golf community west of Zephyrhills with its own Community
Development District (Florida Auditor General special-district filings; listings for the HOA);
Silverado is a newer Zephyrhills subdivision off Chancey Road with its own Community Development
District (Florida Auditor General filings; builder and listing sites). The Zephyrhills Downtown
Historic District is on the National Register (2001, NPS / Wikipedia) and the city has a preservation
board that issues Certificates of Appropriateness (city archive)."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

TOWNS = [
    ("Zephyrhills", "zephyrhills"), ("Zephyrhills North", "zephyrhills-north"),
    ("Zephyrhills South", "zephyrhills-south"), ("Zephyrhills West", "zephyrhills-west"),
    ("Crystal Springs", "crystal-springs"), ("Lake Bernadette", "lake-bernadette"), ("Silverado", "silverado"),
]

AREA_LIST = "Zephyrhills, Zephyrhills North, Zephyrhills South, Zephyrhills West, Crystal Springs, Lake Bernadette, and Silverado"

LOCAL_SECTION = dict(
    eyebrow="Four Kinds of Address",
    title="Which Zephyrhills Do You Live In?",
    intro="Before anyone talks about vinyl or aluminum, it helps to know what sort of property this is. Around here, that answer changes who gets a say and which fence makes sense.",
    cards=[
        ("In Town", "Older streets inside city limits, some of them in or near the downtown historic district. The City of Zephyrhills reviews the work, and the fence should suit a house that has been there a while."),
        ("In a Community", "55+ neighborhoods, manufactured-home communities and resort-style parks often keep their own rules about whether a fence is allowed at all, and what kind. The office or board comes first."),
        ("In a New Subdivision", "Builder neighborhoods growing east from Wesley Chapel usually come with an association, written style rules and a review step. New construction also means fresh grading and young landscaping."),
        ("Out on the Edge", "Country lots and horse property past the subdivisions fall under Pasco County. Here the questions are long runs, wide gates and keeping animals where they belong."),
    ],
)

COPY = dict(
    hero_lead="Fencing for every kind of Zephyrhills address: in-town streets, 55+ and manufactured-home communities, new subdivisions and country lots.",
    why_local=("We Start With Your Address", "76 FENCE Tampa is owned by Tom &amp; Kate Donnelly. Our first step on any Zephyrhills job is working out who has a say in the fence: the city, the county, a community office or an association."),
    about_lead="Zephyrhills Fencing is the east Pasco name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
    about_story=[
        "Zephyrhills Fencing is part of 76 FENCE Tampa, a locally owned 76 FENCE business run by Tom &amp; Kate Donnelly.",
        "We build for downtown bungalows, retiree communities, brand-new subdivisions and acreage on the edge of town.",
    ],
    service_areas_meta=f"Zephyrhills Fencing by 76 FENCE Tampa builds privacy, pet, pool and acreage fencing in {AREA_LIST}.",
    faq_lead="Straight answers for Zephyrhills owners, whether you live in town, in a community with its own rules, in a new subdivision or out past the edge of the city.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "The first question we ask about a {town} fence is a simple one: what kind of property is it? A home on an older street, a lot in a community with park rules, a builder home and a few acres each lead to a different plan, and {brand} sorts that out on the first visit.",
        "{town} homeowners call {brand} for dog yards, pool enclosures, privacy along a side street and new fence to replace an old one that finally gave up. We look at the house, the neighbors and any community rules before suggesting a style.",
        "Some {town} owners live here all year and some split the year with another home. Either way, {brand} plans the visit, the approvals and the install dates so the project doesn't need you standing in the yard every day.",
        "Around {town}, a fence might need to please a city reviewer, a county permit office, a park manager or an association board, and occasionally two of them. {brand} finds out which before anything gets ordered.",
    ],
    town_why=[
        "{brand} belongs to Tom &amp; Kate Donnelly, so {town} customers reach the owners, not a call center, when there's a question about the layout or the schedule.",
        "Every {town} fence we build is backed by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; the materials keep their own manufacturer coverage on top of that.",
        "{brand} is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, and we confirm the rules for your {town} address before we draw anything.",
    ],
    town_permit=[
        "Fence permits around {town} come from either the City of Zephyrhills or Pasco County, depending on which side of the city line the address sits. We check your address and handle any permit that's needed.",
        "Beyond the permit, many {town} homes answer to a community office or an association with its own standards. We ask for those rules early so the fence you pick is one that can actually be approved.",
        "Whether your {town} home falls under the city or the county, what a fence needs depends on its type, where it stands on the lot and whether it protects a pool. We check your address and handle any permit that's needed.",
    ],
)

THEME = dict(
    body_class="theme-classic",
    fonts_href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Atkinson+Hyperlegible:wght@400;700&display=swap",
    vars={
        "--font-head": "'Outfit', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--font-body": "'Atkinson Hyperlegible', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--head-spacing": "-.005em",
        "--accent": "#1280bf",
        "--accent-dark": "#0c3550",
        "--eyebrow": "#0f6fa6",
        "--gold": "#e9a800",
        "--alt-bg": "#eef7fc",
        "--hero-eyebrow": "#ffd75e",
        "--hero-bg": "linear-gradient(135deg, #0c3550 0%, #12669a 100%)",
        "--btn-radius": "8px",
        "--section-pad": "70px",
    },
    hero="split",
    hero_image="hero/southtampa-hero.webp",  # reused from southtampa (AI scenery)
    hero_video="southtampa-hero.mp4",
    home_sections=[
        ("local", False), ("estimate", True), ("why", False), ("neighborhoods", True), ("services", False),
        ("process", True), ("reviews", False), ("warranty", True), ("budget", False), ("faq", True), ("areas", False),
    ],
    detail_layout="cards",
    town_sections=["intro", "nearby", "materials", "faq"],
)

LICENSED = "Licensed in Hillsborough, Pasco, and Hernando counties and fully insured, with general liability and workers' compensation coverage."

CONTENT = {
    "labels": {"estimate": "Request a Free Visit", "glance": "The Short Version", "or_call": "or call", "read_more": "Read on &rarr;",
               "related_materials": "Other Materials Worth a Look", "related_styles": "Other Looks to Compare",
               "related_commercial": "Other Commercial Work", "related_other": "More Ways We Help",
               "related_new": "Keep Reading", "page_faq": "Questions We Hear",
               "modal_title": "Request Your Free Zephyrhills Visit"},
    "trust": [
        ("Licensed &amp; Insured", "Hillsborough, Pasco &amp; Hernando counties"),
        ("City or County", "We check which rules apply"),
        ("76-Week Warranty", '<a href="warranty.html">On our workmanship</a>'),
        ("Owner-Run", "Tom &amp; Kate Donnelly"),
    ],
    "reviews": {"picks": ['elizabeth_c', 'jacqueline', 'janet', 'margarita', 'michael_c', 'miguel'],
                "title": "Zephyrhills Fencing Reviews",
                "lead": "Google reviews written for 76 FENCE Tampa, the company that runs Zephyrhills Fencing.",
                "intro": "76 FENCE Tampa has two Google Business Profiles, one for the Lutz office and one for the Tampa office, and both carry a 5.0-star rating. A handful are below; every review is on Google.",
                "leave_title": "Did We Build Your Fence?",
                "leave_text": "A short Google review helps your Zephyrhills neighbors know what working with us is like. We appreciate every one.",
                "cta_title": "Thinking About a Fence?",
                "cta_sub": "Request a free visit and we'll follow up with a written quote.",
                "meta_title": "Reviews | Zephyrhills Fencing by 76 FENCE Tampa",
                "meta": "Read Google reviews of 76 FENCE Tampa, the team behind Zephyrhills Fencing, or leave a review of your own."},
    "financing": {"title": "Fence Financing for Zephyrhills Homeowners",
                  "lead": "Monthly payments through Wisetack, for a single dog yard or a whole-property project.",
                  "intro": "Whether it's a pool enclosure in a new subdivision or a long run of fence on the edge of town, you don't have to pay all at once. Mention Wisetack financing when we visit, then compare the payment options with your written quote before deciding. Financing is subject to credit approval.",
                  "cta_title": "Ask About Financing During Your Visit",
                  "cta_sub": "Let us know you're interested in monthly payments and we'll include the details with your quote.",
                  "meta_title": "Zephyrhills Fence Financing with Wisetack | Zephyrhills Fencing",
                  "meta": "Spread the cost of a Zephyrhills fence over time with Wisetack financing, subject to credit approval. Ask during your free visit."},
    "care": {"title": "Fence Care Around Zephyrhills",
             "lead": "Easy upkeep for town lots, community homes, new subdivisions and country fence lines.",
             "intro": "A little attention a few times a year keeps a fence straight and its gates working. What that looks like depends a bit on where the fence stands.",
             "local": {"title": "When You're Away Part of the Year", "paragraphs": [
                 "If you spend part of the year somewhere else, walk the fence before you leave and again when you get back. Look for leaning posts, gates that no longer latch, and vines or shrubs pushing into the panels while nobody was watching.",
                 "Pool gates deserve the most care. Before a long absence, open the gate and let it go: it should swing shut and latch on its own. On rentals, give tenants the same simple check and ask them to report a gate that sticks."]},
             "cta_title": "Gate Not Latching or Post Leaning?",
             "cta_sub": "We repair fences around Zephyrhills, including ones another company installed.",
             "meta_title": "Fence Care Tips for Zephyrhills Homes | Zephyrhills Fencing",
             "meta": "Simple upkeep for vinyl, aluminum, wood and chain link fences in Zephyrhills, including seasonal-resident checks and keeping pool gates latching."},
    "footer_about": f"Zephyrhills Fencing (zephyrhillsfencing.com) is the Zephyrhills website of 76 FENCE Tampa, part of the national 76 FENCE network. We build fences for in-town homes, community homes, new subdivisions and acreage in {AREA_LIST}.",
    "cta": {"title": "Tell Us Where You Live", "sub": "Request a free visit anywhere in the Zephyrhills area. We'll sort out which rules apply, measure the yard, and send a written quote."},
    "warranty_box": {
        "eyebrow": "Backed by Us",
        "title": "Seventy-Six Weeks on Every Install",
        "text": "The {issuer} {name} starts the day we finish and lasts {weeks} weeks ({approx}). If our installation of {context} develops a problem in that window, say a post we set shifts or a gate we hung stops closing right, we come back and fix it at no cost. Materials carry their own manufacturer coverage.",
    },
    "hoa_guide": {
        "title": "Community Rules, Associations &amp; Your Zephyrhills Fence",
        "lead": "How to find out who has to sign off on a fence around Zephyrhills, and what to bring when you ask.",
        "intro": "Zephyrhills has more kinds of community rules than most towns its size. A new subdivision may have an association with a written fence standard; a 55+ or manufactured-home community may have park rules that limit fences or rule them out; an older street in town may have none at all. Here's how to tell which applies and what a request usually includes.",
        "local": {
            "title": "How It Usually Works Around Zephyrhills",
            "paragraphs": [
                "In parks and 55+ communities, start with the office or the board before anything else. Rules vary widely: some allow only certain styles or heights, some limit fences to the back of the home, and some don't allow them at all. If you lease the lot rather than own it, the park's rules carry even more weight.",
                "Newer subdivisions such as Silverado and golf neighborhoods such as Lake Bernadette typically have a homeowners' association, and some also have a community development district. Older streets in town and rural parcels often have neither, though recorded deed restrictions can still exist. Whatever applies, we put together the drawing and product details reviewers tend to ask for.",
            ],
        },
        "cta_title": "Need a Hand With the Paperwork?",
        "cta_sub": "We'll prepare the layout and product information, then build once you're approved.",
        "meta_title": "Fence Approval in Zephyrhills Communities &amp; HOAs | Zephyrhills Fencing",
        "meta": "How Zephyrhills homeowners in subdivisions, 55+ and manufactured-home communities, and rural lots can check fence rules and prepare an approval request.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Zephyrhills Fencing | Fence Company in Zephyrhills, FL — 76 FENCE Tampa",
        "meta_description": "Privacy, pet, pool and replacement fencing for Zephyrhills homes, 55+ communities, new subdivisions and acreage. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Zephyrhills Fencing · 76 FENCE Tampa",
            "h1": "Old Zephyrhills, New Zephyrhills, the Right Fence for Both",
            "lead": "An in-town bungalow, a home in a 55+ community, a new build and a few acres outside the city each play by different rules. We figure out yours first, then build the fence that fits.",
            "cta": "Request a Free Visit",
            "badges": ["City &amp; County Rules Checked", "Community Approvals Handled",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Owner-Run Business"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Zephyrhills Picks Us",
            "title": "We Know a Town With Several Sets of Rules",
            "intro": "Zephyrhills Fencing is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("City or County, Sorted", "Homes inside city limits go through the City of Zephyrhills; the rest go through Pasco County. We check your address and handle any permit that's needed."),
                ("Community Rules Respected", "We ask for park, 55+ or association rules up front, so the fence you choose is one that can be approved."),
                ("76-Week Workmanship Warranty", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers how we built it; manufacturers cover the materials."),
                ("Easy for Part-Year Residents", "Tell us when you're in town and when you're not, and we'll plan the visit, approvals and install around those dates."),
                ("Wisetack Financing", "Pay monthly with <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "In &amp; Around Town",
            "title": "Zephyrhills Communities We Serve",
            "intro": "The city itself, the neighborhoods that ring it and the newer communities to the west and north. Choose one for local notes.",
            "more": "See local notes &rarr;",
        },
        "process": {
            "eyebrow": "How It Goes",
            "title": "Address First, Fence Second",
            "intro": "The order matters in a town with this many sets of rules. Here's how we take a Zephyrhills project from first call to finished gate.",
            "steps": [
                ("Sort Out the Rules", "We confirm whether you're inside city limits or in the county, and whether a park, 55+ community or association has its own standards."),
                ("Visit &amp; Measure", "We look at the house, the yard, the neighbors and anything the fence has to work around, then talk through what you need it to do."),
                ("Quote &amp; Approvals", "You get a written quote and drawing. We handle any permit that's needed and help with community or association paperwork."),
                ("Build &amp; Walk Through", "The crew installs, cleans up and walks the finished fence with you, testing every gate before we leave."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "Which Material Suits Your Kind of Home",
            "intro": "A bungalow, a community home, a builder house and a country lot rarely want the same thing. Here's what each material does best.",
            "more": "Read more &rarr;",
        },
        "styles": {
            "eyebrow": "Styles",
            "title": "Popular Fence Styles Around Zephyrhills",
            "intro": "Start with the look you want, then we'll check it against any rules and match a material.",
            "more": "View this style &rarr;",
        },
        "reviews": {
            "eyebrow": "Reviews",
            "title": "What Our Customers Have Said",
            "intro": "A few reviews from our Lutz and Tampa Google profiles, each rated 5.0 stars.",
        },
        "budget": {
            "eyebrow": "Planning a Budget",
            "title": "What Shapes the Cost in Zephyrhills",
            "intro": "Material is only part of it. The kind of property you have changes the numbers too.",
            "button": "See the Pricing Guide",
            "cards": [
                ("Old Fence Coming Out", "Replacing a worn fence on an established lot means removal and haul-away first. We list it separately so you can see it."),
                ("Rules That Limit Choices", "When a community or association allows only certain styles or colors, that sets the material, and with it much of the cost."),
                ("Length and Gates", "A small dog yard and a long country boundary are different jobs. Total footage and the number and width of gates drive the price."),
            ],
        },
        "pricing": {
            "eyebrow": "Cost",
            "title": "Budgeting for a Zephyrhills Fence",
            "intro": "The ranges cover a typical residential yard. Removal, rules and acreage can move the number, so plan around your written quote.",
            "button": "Open the Pricing Guide",
        },
        "gallery": {
            "eyebrow": "What We Build",
            "title": "Fence Types for Zephyrhills Homes",
            "intro": "The materials we put up most often in town, in communities and on country lots. Pick one for details.",
            "button": "See Every Fence Type",
            "tiles": [
                ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum Pool Fence", "aluminum", "aluminum-fence.html"),
                ("Picket", "picket", "picket-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"),
                ("Wood", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Visit",
            "title": "Start With Three Quick Details",
            "intro": "Tell us your address, whether a park or association has rules, and what the fence needs to do. We'll take it from there.",
            "points": ["City or county checked", "Community rules gathered", "Yard measured on site", "Written quote, no pressure"],
        },
        "commercial": {
            "eyebrow": "Commercial",
            "title": "Fencing for Businesses, Parks and Associations",
            "intro": "Beyond single homes, we fence storefronts, community amenities and park common areas around east Pasco.",
        },
        "diy": {
            "eyebrow": "DIY Help",
            "title": "Prefer to Build It Yourself?",
            "intro": "Handy owners can take on the work and still lean on us for the hard parts.",
            "tiles": [
                ("Contractor-Price Materials", "Get panels, posts, gates and hardware through us and install on your own time."),
                ("Post Holes Dug", "We dig the holes along your marked line, and you set the posts and panels."),
                ("Layout Visit", "A paid visit to mark the line, plan the gates and write up exactly what to buy."),
            ],
        },
        "areas": {
            "eyebrow": "Where We Work",
            "title": "Zephyrhills &amp; the Communities Around It",
            "intro": "From downtown streets to the subdivisions and country roads at the edge of town.",
        },
        "faq": {"eyebrow": "FAQ", "title": "What Zephyrhills Owners Ask Us"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Zephyrhills Fencing",
        "lead": "A Zephyrhills fence team from a company Tom &amp; Kate Donnelly own and manage themselves.",
        "story_eyebrow": "Who We Are",
        "story_title": "One Town, Many Kinds of Homes",
        "story": [
            f"Zephyrhills Fencing is what 76 FENCE Tampa goes by in east Pasco. Tom &amp; Kate Donnelly own it, and it's part of the national 76 FENCE network. Our crews build and repair fences in {AREA_LIST}.",
            "What we like about working here is the variety. One week it's a picket fence in front of an older house near downtown; the next it's a pool enclosure in a brand-new subdivision, a small dog yard behind a home in a 55+ community, or a long boundary line on a few acres. Each one starts with the same question: whose rules apply?",
            "The national network gives us training, tested methods and steady supply. Owning the business ourselves means you can reach the people who made the plan, during the job and long after the crew has packed up.",
        ],
        "owners_eyebrow": "Meet the Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom came to fencing after a long career, more than 20 years, building technology for banks and financial companies, where he worked as a principal engineer and ran teams in several countries. He still thinks like an engineer: on a Zephyrhills job, he wants the rules, the measurements and the gate swings settled on paper before the crew arrives.",
        "kate": "Kate worked for more than 20 years as an intelligence analyst in federal service and holds a master's degree. At 76 FENCE Tampa she tracks every permit, community approval and install date, and she makes sure customers, including those who are out of state part of the year, always know where their project stands.",
        "cta_title": "Let's Talk About Your Fence",
        "cta_sub": "Request a free visit and go over the plan with our team in person.",
        "meta": "Zephyrhills Fencing is 76 FENCE Tampa, owned by Tom and Kate Donnelly, building fences for in-town homes, 55+ communities, new subdivisions and acreage around Zephyrhills.",
    },
    "areas": {
        "title": "Zephyrhills Service Area",
        "lead": f"Privacy, pet, pool, replacement and acreage fencing in {AREA_LIST}.",
        "h2": "Where You'll Find Our Crews",
        "intro": "Choose a community for notes on local rules and property types. Don't see yours? Call and ask.",
    },
    "contact": {
        "title": "Request a Free Visit",
        "lead": "Share a few details about your home and the fence you're picturing, and we'll set up a time to stop by.",
        "side_html": "<div class=\"divider\"></div><h3>Helpful to Mention</h3><p>Your address, so we can tell whether the city or the county reviews the work. Whether you live in a park, a 55+ community or a subdivision with an association, and whether you own or lease the lot. What the fence is for: a dog, a pool, privacy, a rental, or animals on acreage.</p><h3>Away Part of the Year?</h3><p>Let us know your dates. We'll plan the visit and the paperwork around when you're here.</p>",
    },
    "faq": {
        "title": "Zephyrhills Fencing FAQ",
        "lead": "City and county permits, community rules, pools, pets, rentals and acreage.",
        "cta_title": "Have Another Question?",
        "cta_sub": "Give us a call. We're glad to help, whether you're ready to build or still deciding.",
    },
    "faqs": [
        ("Who issues fence permits in Zephyrhills, the city or the county?",
         "It depends on the address. Homes inside Zephyrhills city limits go through the City of Zephyrhills, and homes in the surrounding unincorporated areas go through Pasco County. Plenty of addresses with a Zephyrhills mailing address are actually in the county. We check your address and handle any permit that's needed."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, with general liability and workers' compensation. We're happy to send a certificate of insurance."),
        ("I live in a 55+ or manufactured-home community. Can I put up a fence?",
         "Often, but check with the community office or board first. Rules vary a great deal: some allow only certain styles or heights, some limit where a fence can go, and some don't allow fences. If you lease your lot, the park's rules matter even more. Get the rules in writing and we'll design within them."),
        ("My house is near downtown. Is there anything extra to consider?",
         "Possibly. Zephyrhills has a downtown historic district, and the city has a preservation board that reviews changes to some properties there. If your home is in that area, we'll find out whether any extra review applies before we pick a style."),
        ("I'm in a new subdivision. What should I do before choosing a fence?",
         "Find your association's fence guidelines; they usually spell out allowed materials, colors and placement. Many associations also want a drawing and product sheet with the request. We prepare those for you and schedule once you have approval."),
        ("What fence works best for a dog?",
         "For most dogs, a solid vinyl privacy fence or aluminum with puppy picket panels does the job. Bigger jumpers need more height, and diggers benefit from wire buried along the bottom. Self-closing gates matter most, since an open gate is how most dogs get out."),
        ("Do you fence rental properties?",
         "Yes. For rentals we usually suggest low-maintenance materials, sturdy gate hardware and latches that are simple for tenants to use. If the property is in a community with rules, we'll check those too."),
        ("What's the best fence around a pool?",
         "Aluminum is the common choice because it keeps the view open, and vinyl works where privacy matters. Either way, gates must close and latch on their own to satisfy Florida's pool barrier law."),
        ("Can you fence acreage or horse property outside town?",
         "Yes. Board fence, split rail with wire, woven wire and chain link all have a place on larger lots, along with wide gates for trucks and trailers. Tell us what you keep on the land and we'll suggest a layout."),
        ("I'm only here part of the year. Can you still do the job?",
         "Yes. Let us know your dates and we'll arrange the site visit while you're here, then handle the approvals and keep you updated by phone or email through the install."),
        ("What does your warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers problems with how we installed the fence. The materials are covered separately by their manufacturer."),
        ("Do you offer financing?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> during your visit. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types We Build Around Zephyrhills",
        "lead": "Choices for town lots, community homes, new subdivisions and acreage.",
        "meta": "Vinyl, aluminum, picket, chain link, wood, split rail and more: fence types 76 FENCE Tampa installs in Zephyrhills and nearby communities.",
        "label": "{cat} &middot; Zephyrhills",
        "intro_html": "<p class=\"hub-intro\">The right pick in Zephyrhills often depends on where the home is. Vinyl and aluminum suit most subdivisions and community homes, pickets fit older in-town streets, and chain link, wood and split rail carry the long runs on bigger lots. Tap a type for details.</p>",
        "tiles": [("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "Zephyrhills Fence Costs",
        "lead": "Typical ranges for a residential yard, and the local factors that push a quote up or down.",
        "intro_html": "<p style=\"max-width:760px\">These figures assume a standard backyard. Taking out an old fence, meeting a community's required style, or fencing a long line on acreage changes the total, and your written quote shows each of those on its own line.</p>",
        "factors": [
            ("Removing the Old Fence", "On established lots, the existing fence usually has to come out first. Removal and disposal appear as a separate line."),
            ("Required Styles", "If your community or association specifies a material or color, that choice sets much of the per-foot cost."),
            ("Long Runs &amp; Wide Gates", "Country boundaries and vehicle gates add footage and heavier posts compared with a small backyard."),
        ],
        "cta_title": "Get a Quote for Your Address",
        "cta_sub": "We'll check the rules, measure the yard and send a written quote.",
        "meta": "Typical fence prices in Zephyrhills, FL by material, plus what changes the cost: old-fence removal, community style rules, long runs and gates.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Matching a material to the home, the rules and the job the fence has to do.",
        "intro": ["In Zephyrhills, the material question often gets partly answered by the address. A community may require one look, a new subdivision may list approved colors, and a country lot needs something that covers distance. Here's where each material fits."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Privacy that cleans up with a hose.",
            "meta": "Vinyl privacy fence installation in Zephyrhills, Silverado and Lake Bernadette.",
            "intro": ["Vinyl is the most requested material in Zephyrhills subdivisions and a good pick for rentals and part-year homes, because it never needs painting. It blocks the view, holds up to sun and rain, and rinses clean."],
            "sections": [
                ("Approved colors", ["Many associations list the vinyl colors they'll accept, and some communities name a single one. We check before quoting so there are no surprises at review."]),
                ("For homes you're away from", ["If you leave for part of the year, vinyl is one less thing to worry about. There's no stain to renew and nothing to rot while you're gone."]),
            ],
            "glance": ["No painting or staining", "Full privacy", "Good for rentals", "Matching gates"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-proof fencing for pools and pets.",
            "meta": "Aluminum fence installation in Zephyrhills and Lake Bernadette.",
            "intro": ["Aluminum marks off a yard without closing it in, which makes it the usual choice around pools and on lots facing a pond or golf course. It won't rust and keeps its finish for a long time."],
            "sections": [
                ("Pool enclosures", ["We build aluminum pool barriers with self-closing, self-latching gates to meet Florida's pool barrier law."]),
                ("Small dogs", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add extra pickets near the bottom so a small dog can't squeeze through."]),
            ],
            "glance": ["Rust-proof", "Open view", "Pool-ready gates", "Puppy picket available"],
        },
        "wood-fence": {
            "tagline": "Classic wood privacy at a lower starting cost.",
            "meta": "Wood fence installation in Zephyrhills and Crystal Springs.",
            "intro": ["Wood suits older in-town homes and country properties alike, and it usually costs less to put in than vinyl. The trade-off is upkeep: it needs sealing to hold up in Florida weather."],
            "sections": [("Keeping it sound", ["Seal or stain within the first year and then every few years, and keep sprinklers from soaking the same boards every day."])],
            "glance": ["Lower upfront cost", "Privacy or board styles", "Needs regular sealing"],
        },
        "composite-fence": {
            "tagline": "The look of wood without the upkeep.",
            "meta": "Composite fence installation in Zephyrhills.",
            "intro": ["Composite gives you a wood-grain privacy fence that doesn't need staining and won't rot, a good middle ground for owners who like wood but not the maintenance."],
            "sections": [("Who tends to choose it", ["Owners of older in-town homes who want the warmth of wood next to a porch or patio, and part-year residents who don't want to come back to a fence that needs refinishing."]),
                         ("Check the guidelines", ["Some associations list composite by name and some don't mention it at all. We confirm it's acceptable before you commit."])],
            "glance": ["Wood-grain look", "No stain needed"],
        },
        "chain-link-fence": {
            "tagline": "Affordable, tough fencing for dogs, rentals and long lines.",
            "meta": "Chain link fence installation in Zephyrhills, Zephyrhills South and Crystal Springs.",
            "intro": ["Chain link is a practical answer for dog runs, rental yards and long boundaries on larger lots. Black vinyl-coated mesh looks neater than plain galvanized and fades into the background."],
            "sections": [("Rentals and older lots", ["For a rental or an established in-town lot, chain link gives a secure yard for tenants' pets at a modest cost, and it shrugs off the wear a busy yard puts on a fence."]),
                         ("Out on the edges", ["On country lots, it covers long distances economically and pairs well with wide drive-through gates."])],
            "glance": ["Budget-friendly", "Black coating option"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for front yards and entrances.",
            "meta": "Ornamental steel fence installation in Zephyrhills.",
            "intro": ["Powder-coated ornamental steel adds a solid, finished look to a front yard or entry, with gates to match."],
            "sections": [("Where it fits around Zephyrhills", ["Steel suits a formal front yard on an older street, the entrance to a long country drive, or a community entry where a heavier look is wanted. It's stronger than aluminum, so it also works where security matters."]),
                         ("Finish and upkeep", ["The powder coat protects the metal. Touch up any chips or scratches promptly so rust can't get a start."])],
            "glance": ["Powder-coated", "Matching gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "The looks Zephyrhills homeowners choose, from front-yard pickets to full backyard privacy."},
    "styles": {
        "privacy-fence": {"desc": "Tall, solid panels for a backyard the street and neighbors can't see into.", "tagline": "A backyard that's yours alone.", "meta": "Privacy fence installation in Zephyrhills and Silverado.", "intro": ["Privacy fencing is the most common request in Zephyrhills subdivisions, especially on corner lots and where homes sit close together. Check community rules first, since some limit height or placement."], "sections": [], "glance": ["Vinyl, wood or composite", "Rules checked first"]},
        "semi-privacy-fence": {"desc": "Slim spaces between boards so a breeze gets in but most eyes don't.", "tagline": "Screened, not sealed.", "meta": "Semi-privacy fence installation in Zephyrhills.", "intro": ["Semi-privacy fencing screens a yard while letting breezes pass, a comfortable choice beside a patio or garden."], "sections": [], "glance": ["Lets air through"]},
        "horizontal-fence": {"desc": "Long boards laid flat, a look that suits newer builder homes.", "tagline": "A newer look.", "meta": "Horizontal fence installation in Zephyrhills.", "intro": ["Horizontal fencing suits newer homes and modern landscaping. Not every association permits it, so we check before you commit."], "sections": [], "glance": ["Modern style", "Association check"]},
        "picket-fence": {"desc": "Low pickets that dress up a front walk on an older street.", "tagline": "A fit for older streets.", "meta": "Picket fence installation in Zephyrhills.", "intro": ["Pickets suit the older homes on Zephyrhills's in-town streets, framing a front walk or garden without hiding the house."], "sections": [], "glance": ["Front-yard friendly"]},
        "split-rail-fence": {"desc": "Two or three rails to outline a country lot or driveway.", "tagline": "Country lines, open views.", "meta": "Split rail fence installation in Zephyrhills and Crystal Springs.", "intro": ["Split rail outlines a country lot or driveway without much visual weight. Add wire mesh behind it if it needs to keep a dog in."], "sections": [], "glance": ["Rural look", "Wire mesh option"]},
    },

    "commercial_hub": {
        "title": "Commercial &amp; Community Fencing",
        "lead": "Fencing for businesses, associations and parks around Zephyrhills.",
        "intro": "Outside of single homes, much of our Zephyrhills work is for shops, offices, contractors and the many managed communities in and around town. A clubhouse pool, a park entrance, a fenced storage yard and a dumpster pad behind a restaurant each get a written proposal that spells out every section, gate and material, so the person signing off knows exactly what they are approving. Crews work around business hours and residents' routines.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Chain link or steel around contractor yards, storage lots and shops.", "tagline": "Perimeter fencing for working properties.", "meta": "Commercial and industrial perimeter fencing in Zephyrhills.",
                               "intro": ["Contractor yards, storage lots and service businesses around Zephyrhills need a perimeter that stays put and a gate that handles daily traffic. We build chain link and steel perimeters with heavy-duty gates sized for the vehicles that use them."],
                               "sections": [("Gates that take a beating", ["Commercial gates open and close far more often than a backyard gate. We set heavier posts, use stronger hinges and plan the swing or slide around how trucks actually move on the lot."])],
                               "glance": ["Chain link or steel", "Heavy-duty gates", "Sized for trucks"]},
        "security-fencing": {"desc": "Locking, climb-resistant fencing for equipment and utility areas.", "tagline": "Keep the wrong people out.", "meta": "Security fencing in Zephyrhills.",
                             "intro": ["For equipment, inventory or utility areas, security fencing limits who can get in and makes climbing over harder. We install steel and chain link options with locking hardware."],
                             "sections": [("Planning access", ["We'll talk through who needs to get in, how often, and how, so gates and locks match the way the site really runs."])],
                             "glance": ["Locking hardware", "Climb-resistant options"]},
        "hoa-fencing": {"desc": "Pools, clubhouses and entrances in subdivisions, 55+ neighborhoods and parks.", "tagline": "Fencing for boards, parks and managers.", "meta": "HOA, community and park fencing in Zephyrhills.",
                        "intro": ["Zephyrhills has a lot of managed communities: subdivisions with associations, 55+ neighborhoods and residential parks. We quote and build fencing for their pools, clubhouses, entrances and boundaries."],
                        "sections": [("Proposals a board can read", ["Each proposal separates sections, gates and materials so a board or manager can compare options and approve the scope without guesswork. We schedule work around residents."])],
                        "glance": ["Pools and amenities", "Clear, itemized proposals"]},
        "dumpster-enclosures": {"desc": "Screens around the trash bins behind a store, office or clubhouse.", "tagline": "Hide the dumpster, keep the truck happy.", "meta": "Dumpster enclosure installation in Zephyrhills.",
                                "intro": ["A dumpster enclosure keeps trash out of sight from the street and the parking lot. We build gated enclosures wide enough for the collection truck, in materials that suit the building."],
                                "sections": [("Gates that survive pickup day", ["Enclosure gates get banged around. We use heavy posts, drop rods to hold gates open, and hardware meant for frequent use."])],
                                "glance": ["Truck-width gates", "Matches the building"]},
    },
    "other": {
        "fence-repair": {"tagline": "Bring a tired fence back into line.", "meta": "Fence repair in Zephyrhills and nearby communities.",
                         "intro": ["Plenty of fences around Zephyrhills don't need replacing, just attention: a gate that drags across the walk, a post knocked crooked by a mower, a run of boards a storm loosened. We repair most fence types, including ones another company put up."],
                         "sections": [("Common fixes", ["Re-hanging or re-framing a drooping gate, resetting or swapping a leaning post, replacing damaged boards, pickets or vinyl panels, and swapping out worn hinges and latches."]),
                                      ("When repair stops making sense", ["If posts are failing all along a run, patching one spot just moves the problem down the line. We'll tell you plainly when a section, or the whole fence, is due for replacement."])],
                         "glance": ["Most fence types", "Gates rehung", "Posts reset", "Other installers' fences too"]},
        "fence-staining": {"tagline": "Sealer and stain that keep wood from graying out.", "meta": "Fence staining in Zephyrhills.",
                           "intro": ["Central Florida sun and summer rain wear on bare wood quickly. A coat of stain or clear sealer slows the graying, splitting and warping, and makes an older fence look cared for again."],
                           "sections": [("When to do it", ["New wood should dry out for a while before the first coat. After that, most fences benefit from a fresh coat every few years, sooner on the sunniest sides."])],
                           "glance": ["Stain or clear seal", "New or older wood"]},
        "artificial-grass": {"tagline": "Green ground where real grass won't cooperate.", "meta": "Artificial grass installation in Zephyrhills.",
                             "intro": ["Synthetic turf works well inside a new dog yard, along a narrow side yard, or under trees where sod keeps dying. It stays green without mowing, watering or fertilizer."],
                             "sections": [("Pairing it with a fence", ["If you're fencing a dog area anyway, planning the turf at the same time means the edges and drainage line up with the fence instead of fighting it."])],
                             "glance": ["No mowing or watering", "Good for dog yards"]},
        "diy-fence": {"tagline": "Build it yourself with backup from a pro.", "meta": "DIY fence support in Zephyrhills.",
                      "intro": ["Some owners would rather do the labor themselves. We can supply materials at contractor pricing, dig the post holes along your line, or come out for a paid layout visit that marks the line and lists exactly what to buy."],
                      "sections": [("Check the rules first", ["Building it yourself doesn't skip the paperwork. City or county permits and any community or association approval still apply, so confirm those before buying materials."])],
                      "glance": ["Contractor-price materials", "Holes dug for you", "Layout visits"]},
        "deck-railing": {"tagline": "Porch, deck and lanai rails to go with the fence.", "meta": "Deck and porch railing installation in Zephyrhills.",
                         "intro": ["If you're updating the fence, the railing on the front porch, back deck or lanai steps can match it. We install aluminum, composite and wood railing."],
                         "sections": [("Steps and older porches", ["On older in-town homes, a sturdy rail on porch steps is often the most useful upgrade of all. We check that the structure underneath can hold a rail before we quote."])],
                         "glance": ["Aluminum, composite or wood", "Styled like the fence"]},
        "retaining-walls": {"tagline": "Level ground so the fence has something solid to stand on.", "meta": "Retaining wall installation in Zephyrhills.",
                            "intro": ["Where a yard slopes or water keeps washing soil away, a low retaining wall can flatten things out and steer runoff, giving a fence line firm footing."],
                            "sections": [("On newer lots", ["Fresh grading in new subdivisions sometimes settles or erodes along the back line. A wall can stop that before it undermines the fence posts."])],
                            "glance": ["Steadies slopes", "Steers runoff"]},
    },

    "towns": {
        "title": "Fence Company in {town}, FL",
        "lead": "Privacy, pet, pool and replacement fencing for {town} homes, from 76 FENCE Tampa.",
        "materials_eyebrow": "Choices",
        "materials_title": "Materials That Suit {town} Homes",
        "nearby_title": "Other Communities Close By",
        "faq_title": "{town} Fence Questions",
        "cta_title": "Request a Free {town} Visit",
        "cta_sub": "We'll check which rules apply, measure the yard and send a written quote.",
        "meta_title": "{town} Fence Company | Zephyrhills Fencing by 76 FENCE Tampa",
        "meta_description": "Fence installation in {town}, FL: privacy, pet, pool and replacement fencing from 76 FENCE Tampa. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", a good match for {town} homes.",
        "snippets": {
            "vinyl-fence": "Low-upkeep vinyl privacy",
            "wood-fence": "Wood privacy and board fence",
            "aluminum-fence": "Aluminum for pools and pets",
            "chain-link-fence": "Chain link for dogs and long lines",
            "composite-fence": "Composite with a wood look",
            "steel-wrought-iron-fence": "Ornamental steel for front yards",
        },
        "faq_picks": [0, 2, 5, 9],
        "notes": {
            "zephyrhills": "Zephyrhills is an incorporated city in east Pasco County, so homes inside city limits answer to the City of Zephyrhills rather than the county. It has an older downtown, with a historic district on the National Register, ringed by established neighborhoods and newer growth.",
            "zephyrhills-north": "Zephyrhills North is a Census-designated community just northeast of the city. It's unincorporated, so fence permits there come from Pasco County, not the city.",
            "zephyrhills-south": "Zephyrhills South is a Census-designated community on the city's south side. Being outside city limits, it falls under Pasco County for permits, and community rules vary from one neighborhood or park to the next.",
            "zephyrhills-west": "Zephyrhills West is a Census-designated community west of the city line. It's unincorporated Pasco County, and it sits between the older town and the newer growth coming from the Wesley Chapel side.",
            "crystal-springs": "Crystal Springs is a small Census-designated community southeast of Zephyrhills. It's unincorporated, so Pasco County handles fence permits there.",
            "lake-bernadette": "Lake Bernadette is a golf community west of Zephyrhills with a homeowners' association and its own community development district. Expect a review step, and open aluminum is often the easiest fit on lots facing the course or water.",
            "silverado": "Silverado is a newer Zephyrhills subdivision off Chancey Road with its own community development district. Builder homes there usually come with an association and fence guidelines, so we start with those.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool enclosures for Zephyrhills homes, in town, in communities and in new subdivisions.",
        intro=["Every residential pool in Florida needs a proper barrier, but who reviews it depends on where you live. Homes inside city limits go through the City of Zephyrhills; homes outside go through Pasco County. Communities and associations may add their own style rules on top."],
        local=("Pools in new subdivisions and communities", [
            "In a new subdivision, the pool and the fence often go in close together, and the association usually wants to see the fence before it's built. We coordinate with your pool builder's schedule, prepare the approval package, and plan the enclosure so it's done in time for the final inspection. In 55+ and manufactured-home communities, ask the office first whether a pool fence needs its own approval.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="Get a Zephyrhills pool barrier ready for inspection.",
        intro=["Whether the City of Zephyrhills or Pasco County does your inspection depends on your address, but Florida's barrier law is the same either way. Go through this list a few days before the inspector is due."],
        local=("What we see missed most often", [
            "On newer lots, fresh sod and settling soil can leave a gap under the bottom rail that wasn't there on install day. On older lots, a pool fence sometimes connects to an aging side fence with loose boards or a gate that no longer latches. Both are worth fixing before the appointment.",
        ])),
    "fence-gates": dict(
        tagline="Gates for Zephyrhills yards, rentals and country lots.",
        intro=["The gate is the part of a fence that gets used every day, and the part most likely to cause trouble. We plan each one around who uses it: you, a lawn service, tenants, a pet, or a truck."],
        local=("Gates that work for everyone who uses them", [
            "On rentals and part-year homes, gates often get used by people who aren't the owner: tenants, yard crews and pool service. We favor simple, sturdy latches, self-closing hinges where safety matters, and posts heavy enough that the gate stays square for years.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for country lots and larger homes around Zephyrhills.",
        intro=["On the edges of Zephyrhills, a driveway gate gives a property a clear entrance and helps keep dogs and livestock off the road."],
        local=("Country drives", [
            "Where a drive meets a county road, we set the gate far enough back that a car, or a truck towing a trailer, can pull off the road while it opens. If power is far away, a solar-powered opener may be an option, and we build the gate ready for an opener either way.",
        ])),
    "dog-fence": dict(
        tagline="Dog fencing for Zephyrhills homes of every kind.",
        intro=["A good dog fence depends on the dog, but around Zephyrhills it also depends on where you live: what a community allows, how close the neighbors are, and how much ground there is to cover."],
        local=("Fitting a dog yard to the rules", [
            "In communities that limit fences, a small enclosed area off the back door is sometimes allowed when a full perimeter isn't. In subdivisions, vinyl or aluminum with puppy picket usually meets the guidelines. On acreage, a dedicated dog yard near the house is easier to keep secure than the whole boundary. We'll check what's allowed and suggest the simplest design that works.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Zephyrhills homes with small dogs.",
        intro=["Puppy picket aluminum keeps a small dog in without giving up the open look of a standard aluminum fence. Extra pickets at the bottom close the gaps a little dog could slip through."],
        local=("Small dogs, open views and community rules", [
            "Many Zephyrhills homes face a pond, a golf course or a common area, and associations there often prefer open aluminum. Puppy picket keeps that look while making the fence safe for a small dog. We confirm with your association or community office before ordering, and match the gates so there's no weak spot.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing worn-out fences on established Zephyrhills lots.",
        intro=["Many of Zephyrhills's older neighborhoods have fences that have been standing a long time. When posts lean and boards fail along the whole run, replacement usually makes more sense than another round of repairs."],
        local=("Upgrading while you're at it", [
            "Replacing an old fence is a good moment to change materials, move a gate to where you actually walk, or switch to something low-maintenance if you're away part of the year or renting the home out. Inside city limits or out, we check the rules for your address first. Removal and haul-away appear as their own line on the quote.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm damage repair for Zephyrhills fences.",
        intro=["After a storm, deal with the fences that keep people and pets safe first: pool barriers, then dog yards, then everything else."],
        local=("If you weren't home when it hit", [
            "Part-year residents and landlords often learn about storm damage from a neighbor or a tenant. Ask someone to send photos before any cleanup, and if a pool barrier is down, have the area secured right away. We can assess the fence, give you a written estimate for your insurer, and rebuild with deeper posts where it makes sense.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Florida's barrier law", "City or county review handled", "Self-closing, self-latching gates", "Aluminum or vinyl", "Community styles followed"],
        sections=[
            ("The legal basics", [f"Florida's residential pool barrier statute calls for a barrier at least 4 feet tall measured on the outside, surrounding the pool, with no gaps a young child could get through and nothing to climb, placed away from the water's edge ({LAW}). Gates have to open away from the pool, close and latch on their own, and keep the release beyond a child's reach."]),
            ("Timing with your pool builder", ["Tell us when the pool is expected to be finished. We schedule the fence to be complete before final inspection and start any community or association review early."]),
            ("Picking a material", ["Aluminum keeps the yard open to view, and vinyl gives privacy. Whichever you choose, the outside face can't offer easy hand- or footholds."]),
        ],
        faqs=[("Can my existing fence count as the pool barrier?", "Sometimes, if it meets every requirement, including the gates. Often a dedicated enclosure is simpler."),
              ("When should I book the fence?", "As soon as your pool builder gives you a completion date."),
              ("Are there options besides a fence?", f"For new pools, Florida law also lists other safety features such as covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gates close and latch alone", "Height checked on the outside", "No gap under the bottom", "Nothing to climb nearby", "House doors addressed"],
        sections=[
            ("How to use this checklist", [f"These points come from Florida's pool barrier statute ({LAW}). Your inspector also applies the building code, so think of this as preparation, not a guarantee."]),
            ("Gate test", ["Push the gate partly open and let go, then swing it all the way and let go. Both times it should shut and latch by itself, open away from the pool, and have its release out of a child's reach."]),
            ("Measure and look down", ["Check the 4-foot height from the outside at the lowest spot, and look for soil that has washed out or settled under the bottom rail."]),
            ("Clear the outside", [f"Pool pumps, AC units, planters and furniture next to the fence can be treated as climbing aids. Doors from the house that open onto the pool area need an approved safety feature too ({FEAT})."]),
        ],
        faqs=[("Who inspects my pool barrier?", "The City of Zephyrhills or Pasco County, depending on your address."),
              ("What fails most often?", "Gates that don't reliably swing shut and latch on their own."),
              ("Can you look it over first?", "Yes. Book a visit and we'll check it with you.")]),
    "fence-gates": dict(
        glance=["Planned for who uses it", "Heavier posts on wide gates", "Self-closing where it matters", "Single or double", "Pool-rated hardware"],
        sections=[
            ("Choosing a width", ["A narrow gate is fine for people and trash cans; a wider one suits a mower; a double gate is for vehicles and trailers. We size each gate to what has to pass through it."]),
            ("Keeping it square", ["Vinyl and wood gates get internal metal frames, and gate posts go in deeper and heavier than the rest of the line so the gate doesn't sag."]),
            ("Latches and hinges", ["Self-closing hinges and dependable latches matter most around pools and pets. A pool gate also has to open away from the water."]),
        ],
        faqs=[("Can you add a gate to an existing fence?", "Usually, on most fence types."),
              ("Why does my gate sag or drag?", "Most often an undersized or shallow post, or a gate built without an internal frame."),
              ("What latch is best for a rental?", "A simple, sturdy one that tenants can work easily and that closes reliably.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Set back from the road", "Built ready for an opener", "Solar may be an option", "Matches your fence"],
        sections=[
            ("Swing or slide", ["A swing gate needs a clear, reasonably flat arc to open. A slide gate works better on a slope, a short setback or a very wide opening, if there's room beside the drive."]),
            ("Room to pull off", ["Setting the gate back from the road lets a vehicle, or a truck with a trailer, get clear of traffic while the gate opens."]),
            ("Adding an opener", ["Openers are quoted separately, including the operator, safety sensors and power. Automatic gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can an opener be added later?", "Yes, as long as the gate and posts are built for one from the start."),
              ("Will solar work for my gate?", "Often, where running power to the gate isn't practical."),
              ("Do I need approval?", "In a community with an association, usually yes. On a county lot, we check what applies.")]),
    "dog-fence": dict(
        glance=["Sized to your breed", "Bottom gaps closed up", "Buried wire for tunnelers", "Gates that shut themselves", "Allowed by your community"],
        sections=[
            ("Picking a height", ["Little and middle-sized dogs rarely test a 4-foot fence. Big dogs that jump or scramble usually call for 5 or 6 feet, if your community permits that height."]),
            ("Stopping the squeeze and the dig", ["Small dogs look for gaps near the ground, so aluminum gets puppy picket panels and vinyl runs close to grade. For dogs that tunnel, a band of wire buried just inside the fence line takes away the shortcut."]),
            ("Where dogs really get out", ["Usually it's the gate: a lawn crew, a guest or a tenant leaves it ajar. Hinges that swing it shut and a latch a nose can't lift close that gap."]),
        ],
        faqs=[("What height does a big dog need?", "Usually 5 or 6 feet, where community rules allow; we'll match it to your dog."),
              ("My park restricts fences. Is there anything I can do?", "Ask the office whether a small enclosed area by the back door is allowed. We can work within that."),
              ("Can buried wire be added to a fence I already have?", "In most cases, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Tighter spacing down low", "Reads as ordinary aluminum", "Keeps pond and course views", "Gates matched", "Rust-proof metal"],
        sections=[
            ("What's different about the panel", ["Along the lower part of each panel, short extra pickets sit between the full-height ones. Up top, the fence looks like any aluminum fence; down where a small dog would push, the openings shrink."]),
            ("Good fits and poor fits", ["Toy breeds, dachshunds, young puppies and other little dogs are what it's built for. A determined climber, a high jumper or a cat will need a taller or different design."]),
            ("Don't forget the gate", ["A gate without the extra pickets leaves a gap a small dog will find. We match the gates, fit self-closing hinges, keep the bottom rail low and can add buried wire for diggers."]),
        ],
        faqs=[("Does it pass association review?", "In most neighborhoods that already permit open aluminum it does, because from the street it reads as the same fence. We confirm before ordering."),
              ("Can you retrofit the fence I already have?", "It depends on the existing panels. Text or email a few pictures and we'll let you know."),
              ("Is it more expensive than regular aluminum?", "Slightly, since each panel carries more pickets. The quote lists the difference.")]),
    "fence-replacement": dict(
        glance=["Tear-out and disposal included", "Fresh posts throughout", "A chance to rethink the layout", "Lower-upkeep options", "Itemized quote"],
        sections=[
            ("Signs it's time", ["Look down the fence line from one end. If it wanders, if several posts wobble when you push them, or if you're replacing boards every season, you're paying to keep a fence alive that has reached the end of its life."]),
            ("What happens, in order", ["We visit and quote, sort out any city or county permit and community sign-off, then take down the old fence and put up the new one in the same stretch of days, so pets and pools aren't left open."]),
            ("Trading up", ["Many Zephyrhills owners use a replacement to move from wood to vinyl, add a wider gate for a mower or golf cart, or switch to a style a community now prefers. We check what the rules allow before you decide."]),
        ],
        faqs=[("Is replacing cheaper than fixing it piece by piece?", "Over a few years it often is, once most of the posts are failing. We'll give you an honest read on which makes sense."),
              ("Do I have to be home while you work?", "Not necessarily. We just need access to the yard and any pets kept inside."),
              ("How long does the changeover take?", "A typical backyard is usually a day or two of work on site; bigger jobs take longer.")]),
    "hurricane-fence-repair": dict(
        glance=["Stay away from downed lines", "Photos before cleanup", "Pool and pet fences first", "Written estimates", "Stronger rebuilds"],
        sections=[
            ("Right after the storm", ["Keep clear of downed power lines, take photos from several angles before anything is moved, and secure the pool area and any pets."]),
            ("Fix or rebuild", ["Panels on solid posts can often be put back or replaced. Posts that are snapped, leaning or lifted along a run usually mean replacing that section."]),
            ("Building it back better", ["Deeper posts and sturdier materials hold up better, and open designs let wind pass through."]),
        ],
        faqs=[("Will my insurance pay for it?", "Many policies cover wind damage; ask your agent. We provide written estimates."),
              ("Do I need approval to rebuild?", "A like-for-like repair often doesn't; a different design might, especially in a community with rules."),
              ("How soon can you come out?", "Call early, and tell us if a pool barrier or a pet depends on the fence.")]),
}

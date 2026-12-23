# -*- coding: utf-8 -*-
"""valricofence.com — its own look and its own words.

Voice: the "in-between property" site. Many Valrico-area homes sit on lots that are part suburban
yard and part country ground: a patio and pool near the house, then open land, pasture or woods
toward the back and sides. The angle is one company and one layout for both ends of the lot,
from the privacy run beside the lanai to the field fence and the gate at the end of the drive.
Calm, observant, practical. Not Brooksville's rock-and-acreage tone, not Starkey's families-and-kids
tone, not Spring Hill's neighborly honest-price tone, not Brandon's privacy-from-busy-roads tone.
Permits: Valrico, Bloomingdale, Dover, Durant and the golf communities are unincorporated
Hillsborough County; keep the wording hedged ("we check the rules for your address and draw the fence diagram you'd send with a permit application"). Never name manufacturers or quote numbers, heights or setbacks. Licensing and
insurance wording must match sites.py. Territory FL47.

Town locations checked Dec 2026: Valrico, Bloomingdale and Dover are Hillsborough County CDPs
(Wikipedia / Census); Durant is an unincorporated Hillsborough community on CR 676 east-southeast of
Brandon (Wikipedia); River Hills Country Club is a gated golf community in Valrico (Hillsborough
County plat listing "River Hills Country Club Parcel 20" + listings); Diamond Hill is a gated golf
community in north Valrico, ZIP 33594 (Hillsborough County plat listing "Diamond Hill Ph 1A");
Buckhorn is a cluster of Valrico subdivisions around Buckhorn Springs Golf & Country Club
(listing sites only)."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

TOWNS = [
    ("Valrico", "valrico"), ("Bloomingdale", "bloomingdale"), ("Dover", "dover"), ("Durant", "durant"),
    ("Buckhorn", "buckhorn"), ("River Hills", "river-hills"), ("Diamond Hill", "diamond-hill"),
]

AREA_LIST = "Valrico, Bloomingdale, Dover, Durant, Buckhorn, River Hills, and Diamond Hill"

LOCAL_SECTION = dict(
    eyebrow="Two Kinds of Ground",
    title="A Yard Up Front, Open Land Out Back",
    intro="Plenty of properties east of Brandon change character halfway back. The fence should change with them, and still read as one plan.",
    cards=[
        ("Near the House", "Privacy panels beside the patio, a pool barrier around the lanai and a dog run off the back door: the part of the lot you live in every day."),
        ("Out Toward the Line", "Past the lawn, the job often turns to field fence, board fence or wire for a pasture, a garden plot or simply marking where your land ends."),
        ("Where They Meet", "The transition is where most layouts go wrong. We plan the corner posts, the change in height and the crossing gate so the two styles join cleanly."),
        ("Gates for Every Use", "A walk gate for the mower, a wide pair for a trailer or tractor, and a driveway gate at the road if you want one. Each is sized for what actually goes through it."),
    ],
)

COPY = dict(
    hero_lead="Fencing for Valrico properties that are half backyard and half country lot, planned as one layout from the patio to the property line.",
    why_local=("One Crew, Both Ends of the Lot", "76 FENCE Tampa is owned by Tom &amp; Kate Donnelly, and the same team plans the backyard privacy run and the back-acre field fence."),
    about_lead="Valrico Fence is the east Hillsborough team of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
    about_story=[
        "Valrico Fence belongs to 76 FENCE Tampa, the locally owned 76 FENCE location led by Tom &amp; Kate Donnelly.",
        "We fence suburban yards, larger rural parcels and the many properties around Valrico that are a bit of both.",
    ],
    service_areas_meta=f"Valrico Fence by 76 FENCE Tampa installs residential, pasture and gate projects in {AREA_LIST}.",
    faq_lead="Answers for Valrico-area owners fencing a backyard, a few acres, or both at once.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Lots in {town} range from a tidy subdivision backyard to several acres with a barn. {brand} lays out both kinds of fence, and the gate that connects them, on a single plan.",
        "When a {town} owner calls us, the project is often two projects: privacy close to the house and something open and sturdy farther out. {brand} prices and schedules them together.",
        "{brand} walks the whole {town} property before suggesting a material, because the right fence beside a pool is rarely the right fence along a pasture.",
        "In {town}, we fence pools, dog yards, garden plots, paddocks and driveways. {brand} matches each stretch to its job and keeps the finished line looking deliberate.",
    ],
    town_why=[
        "Tom &amp; Kate Donnelly own {brand}, so {town} customers deal with the people responsible for the layout, the crew and the follow-up.",
        "Every {town} installation carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>, while the materials keep their manufacturer's coverage.",
        "{brand} serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and we look up the county rules for your {town} address before we draw the line.",
    ],
    town_permit=[
        "{town} is part of unincorporated Hillsborough County, so county rules apply rather than a city's. What a fence needs depends on its type, its location on the lot and whether it guards a pool; we check the rules for your address and draw the fence diagram you'd send with a permit application.",
        "Some {town} homes sit inside an association with its own fence standards, and others sit on open land with none. We find out which describes your property before you pick a style.",
    ],
)

THEME = dict(
    body_class="theme-refined",
    fonts_href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'DM Serif Display', Georgia, 'Times New Roman', serif",
        "--font-body": "'Figtree', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "400",
        "--head-spacing": ".005em",
        "--accent": "#7a2a5c",
        "--accent-dark": "#2d1428",
        "--eyebrow": "#8e3369",
        "--alt-bg": "#f8f1f5",
        "--hero-eyebrow": "#f1c4de",
        "--hero-bg": "linear-gradient(130deg, #2d1428 0%, #5a1f47 100%)",
        "--btn-radius": "10px",
        "--section-pad": "76px",
    },
    hero="split",
    hero_image="hero/brooksville-hero.webp",  # reused from brooksville (AI scenery)
    hero_video="brooksville-hero.mp4",
    home_sections=[
        ("local", False), ("why", True), ("neighborhoods", False), ("process", True), ("services", False),
        ("reviews", True), ("budget", False), ("warranty", True), ("faq", False), ("areas", True),
    ],
    detail_layout="longform",
    town_sections=["intro", "faq", "nearby", "materials"],
)

LICENSED = "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties; licensed and insured, carrying general liability and workers' compensation."

CONTENT = {
    "labels": {"estimate": "Schedule a Property Walk", "glance": "At a Glance", "or_call": "or phone", "read_more": "Keep reading &rarr;",
               "related_materials": "Compare Other Materials", "related_styles": "More Styles to Consider",
               "related_commercial": "More Commercial &amp; Farm Work", "related_other": "Other Services",
               "related_new": "Related Reading", "page_faq": "Common Questions",
               "modal_title": "Schedule Your Free Property Walk"},
    "trust": [
        ("Licensed &amp; Insured", "Serving communities in Hillsborough, Pasco, Hernando, Pinellas &amp; Polk counties"),
        ("Yard &amp; Acreage", "Privacy, pool and field fencing"),
        ("76-Week Warranty", '<a href="warranty.html">Covers our workmanship</a>'),
        ("Owner-Led", "Tom &amp; Kate Donnelly"),
    ],
    "reviews": {"picks": ['janet', 'gooch', 'elizabeth_h', 'mik', 'michael_g', 'mike_w'],
                "title": "Valrico Fence Customer Reviews",
                "lead": "Google reviews left for 76 FENCE Tampa, the company behind Valrico Fence.",
                "intro": "76 FENCE Tampa keeps two Google Business Profiles, the Lutz office and the Tampa office, and each one holds a 5.0-star rating. Here is a selection; you can read every review on Google.",
                "leave_title": "Did We Fence Your Property?",
                "leave_text": "If we built your fence, a few lines on Google tell other east Hillsborough owners what to expect. Thank you for taking the time.",
                "cta_title": "Planning a Fence of Your Own?",
                "cta_sub": "Schedule a free property walk and we'll send a written quote afterward.",
                "meta_title": "Reviews | Valrico Fence by 76 FENCE Tampa",
                "meta": "Google reviews of 76 FENCE Tampa, the team behind Valrico Fence. Read what customers wrote, or add your own review."},
    "financing": {"title": "Financing a Fence Project in Valrico",
                  "lead": "Wisetack monthly payments for yard and acreage projects alike.",
                  "intro": "Fencing a backyard and a few acres in one go can add up. If you'd rather pay monthly, ask about Wisetack financing during your property walk, then review the options against your quote before you commit. Financing is subject to credit approval.",
                  "cta_title": "Bring Up Financing on Your Walk",
                  "cta_sub": "Say you'd like monthly payments, and we'll send the financing details along with your quote.",
                  "meta_title": "Fence Financing in Valrico with Wisetack | Valrico Fence",
                  "meta": "Pay for a Valrico fence over time with Wisetack financing, subject to credit approval. Ask during your free property walk."},
    "care": {"title": "Looking After a Fence on a Mixed Property",
             "lead": "Seasonal upkeep for privacy panels near the house and wire or board fence farther out.",
             "intro": "A fence that runs from a manicured yard into open ground ages differently along its length. These routines keep both ends in working order.",
             "local": {"title": "Pasture Lines, Gates &amp; Growth", "paragraphs": [
                 "On the open side of a property, vines, grass and saplings creep into wire fence and pull on it. Walk that line a few times a year, cut back what's climbing, and check that the wire is still snug on every post.",
                 "Gates that see tractors, trailers or livestock take more abuse than any panel. Look at hinges, latches and the post they hang on each season, and keep the pool gate near the house closing and latching by itself every time."]},
             "cta_title": "Wire Sagging or Gate Dropping?",
             "cta_sub": "We repair privacy, pool and field fencing across the Valrico area, even if someone else installed it.",
             "meta_title": "Fence Care for Valrico Yards and Acreage | Valrico Fence",
             "meta": "Upkeep tips for vinyl, aluminum, wood, wire and chain link fences on Valrico properties: clearing fence lines, checking gates and keeping pool gates latching."},
    "footer_about": f"Valrico Fence (valricofence.com) is the Valrico website of 76 FENCE Tampa, a member of the national 76 FENCE network. We fence homes, small farms and everything between in {AREA_LIST}.",
    "cta": {"title": "Let's Walk Your Property", "sub": "Book a free visit anywhere around Valrico. We'll look at the yard and the back acreage, then send one written quote for both."},
    "warranty_box": {
        "eyebrow": "Our Promise",
        "title": "Workmanship Covered for 76 Weeks",
        "text": "From the day we finish, the {issuer} {name} runs {weeks} weeks ({approx}). If something in how we built {context} goes wrong in that time, such as a post we set or a gate we hung, we return and correct it at no charge. Materials are backed separately by their manufacturer.",
    },
    "hoa_guide": {
        "title": "Associations, Golf Communities &amp; Your Valrico Fence",
        "lead": "Who might need to approve a fence around Valrico, and what to gather before you ask.",
        "intro": "Around Valrico, the answer to \"who approves my fence?\" depends heavily on where you live. Gated golf communities and planned subdivisions usually have written standards and a review step, while many rural parcels have no association at all. Here's how to tell which group you're in and what a typical submission contains.",
        "local": {
            "title": "How It Tends to Work Around Valrico",
            "paragraphs": [
                "Gated golf neighborhoods such as River Hills and Diamond Hill have property owner or homeowner associations, and rules can differ from one village or section to the next. Lots on or near a fairway or pond are where restrictions on style and placement come up most, so check your section's standards before choosing a material.",
                "Older subdivisions and acreage toward Dover and Durant often have no active association, though some carry recorded deed restrictions. If you aren't sure, your closing papers or title company can tell you. Whatever applies, we prepare the drawing and product details a reviewer usually asks for.",
            ],
        },
        "cta_title": "Want Help With the Submission?",
        "cta_sub": "We'll prepare the layout and product details, then install once you have approval.",
        "meta_title": "HOA &amp; Association Fence Approval in Valrico | Valrico Fence",
        "meta": "How Valrico-area homeowners in golf communities, subdivisions and rural parcels can check association rules and prepare a fence approval request.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Valrico Fence Company | Fence Installation in Valrico, FL",
        "meta_description": "Fence installation in Valrico, FL for backyards, pools and acreage, plus walk, double and driveway gates. Free written estimates. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Valrico Fence · 76 FENCE Tampa",
            "h1": "Valrico Fence Installation, From Back Porch to Back Acre",
            "lead": "Need a fence company in Valrico? We install privacy, pool and pasture fencing for subdivision yards and open land, with one layout, one crew and one written quote.",
            "cta": "Schedule a Property Walk",
            "badges": ["Yard &amp; Acreage Fencing", "Driveway &amp; Farm Gates",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Owner-Led Team"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Valrico Calls Us",
            "title": "Comfortable on a Quarter Acre or Five",
            "intro": "Valrico Fence is 76 FENCE Tampa, led by owners Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("Mixed-Property Layouts", "We draw the privacy run, the open fencing and the gates as one connected plan instead of separate jobs."),
                ("76-Week Workmanship Warranty", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> stands behind the installation; manufacturers back the materials."),
                ("Gates Sized for Real Use", "Walk gates, double gates for equipment and driveway gates, each planned around what passes through."),
                ("County Rules Checked", "Valrico is unincorporated Hillsborough County. We check the rules for your address and draw the fence diagram you'd send with a permit application."),
                ("Wisetack Financing", "Spread larger projects into monthly payments with <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "Around Valrico",
            "title": "Communities We Serve East of Brandon",
            "intro": "Subdivisions, gated golf neighborhoods and open country, all within a short drive. Choose yours for local notes.",
            "more": "Fencing here &rarr;",
        },
        "process": {
            "eyebrow": "How a Project Runs",
            "title": "Walk It, Draw It, Build It",
            "intro": "Bigger properties need a little more planning up front. Here's the order we work in.",
            "steps": [
                ("Walk the Property", "We cover the whole parcel with you, house to back line, and note gates, grades, trees and anything that grazes."),
                ("Draw One Layout", "You get a drawing and written quote that show each section, its material and every gate, so nothing is left vague."),
                ("Clear the Paperwork", "We check county requirements for your address and help with any association review."),
                ("Build in Order", "Crews set the near-house fencing and the outer runs in a sensible sequence, then walk the finished line with you."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "Matching Material to Each Stretch of Fence",
            "intro": "Different parts of the property call for different materials. Here's where each one earns its place.",
            "more": "Learn more &rarr;",
        },
        "styles": {
            "eyebrow": "Styles",
            "title": "Fence Styles Seen Around Valrico",
            "intro": "From solid privacy to open rail, pick the look first and we'll match a material.",
            "more": "See this style &rarr;",
        },
        "reviews": {
            "eyebrow": "Customer Reviews",
            "title": "What 76 FENCE Tampa Customers Report",
            "intro": "A sample of reviews from our Lutz and Tampa Google profiles, both rated 5.0 stars.",
        },
        "budget": {
            "eyebrow": "Budgeting",
            "title": "What Moves the Price on a Mixed Property",
            "intro": "On lots that combine yard and acreage, cost depends less on one material and more on how the property is split up.",
            "button": "View the Pricing Guide",
            "cards": [
                ("How the Footage Divides", "A short run of privacy fence near the house and a long run of open fence out back price very differently. The split matters as much as the total."),
                ("Gates and Openings", "Equipment gates, driveway gates and pool gates each add to the cost, and wide openings need heavier posts."),
                ("Ground Conditions", "Removing brush, or working around trees and low spots, can add labor. We note it on the quote. A heavily overgrown line may need a professional clearing company first."),
            ],
        },
        "pricing": {
            "eyebrow": "Cost",
            "title": "A Starting Budget for Valrico",
            "intro": "The ranges suit a typical backyard. Acreage and mixed layouts depend on footage and gates, so your written quote is the number to plan around.",
            "button": "Open the Pricing Guide",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "What We Build Around Valrico",
            "intro": "The materials we install most on yards and open land. Choose one to read more.",
            "button": "Browse All Fence Types",
            "tiles": [
                ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum Pool Fence", "aluminum", "aluminum-fence.html"),
                ("Wood Board", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"),
                ("Chain Link", "chain-link", "chain-link-fence.html"), ("Composite", "composite", "composite-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Visit",
            "title": "Show Us the Whole Property",
            "intro": "Tell us what you want fenced near the house and farther out. We'll come walk it and send a written quote.",
            "points": ["Whole parcel walked", "Gate sizes planned", "County rules checked", "Written quote, no obligation"],
        },
        "commercial": {
            "eyebrow": "Commercial &amp; Farm",
            "title": "Fencing for Businesses, Associations and Small Farms",
            "intro": "Beyond homes, we fence business sites, community amenities and working land around east Hillsborough.",
        },
        "diy": {
            "eyebrow": "Do It Yourself",
            "title": "Building Part of It Yourself?",
            "intro": "Some owners take on the long outer runs themselves. We can still help.",
            "tiles": [
                ("Materials at Contractor Pricing", "Buy the panels, posts, wire and hardware through us and build on your schedule."),
                ("Holes Dug for You", "We auger the post holes along your line and you set the fence."),
                ("Layout Visit", "A paid visit to stake the line, size the gates and write a materials list."),
            ],
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "Valrico, Bloomingdale, Dover &amp; Nearby",
            "intro": "We cover east-central Hillsborough County, from planned neighborhoods to rural roads.",
        },
        "faq": {"eyebrow": "FAQ", "title": "Questions From Valrico Owners"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Valrico Fence",
        "lead": "Yard and acreage fencing east of Brandon, from a business Tom &amp; Kate Donnelly own and run.",
        "story_eyebrow": "Our Story",
        "story_title": "Built for Properties That Are a Bit of Both",
        "story": [
            f"Tom &amp; Kate Donnelly lead 76 FENCE Tampa, and Valrico Fence is its name east of Brandon; the business belongs to the national 76 FENCE network. Our crews install and repair fencing in {AREA_LIST}.",
            "A lot of the properties we see out here don't fit neatly into one box. The front half is a family yard with a pool or a dog; the back half might be pasture, garden, woods or simply open ground. We like those jobs, because getting the layout right means thinking about the whole parcel at once.",
            "Belonging to a national network brings training, proven systems and dependable supply. Local ownership means something simpler: whoever walked your land and sketched the plan is still the person who picks up when you call later.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Before fencing, Tom built a career of more than 20 years in banking and finance technology, as a principal engineer and as the leader of teams spread across the globe. On a Valrico parcel, that habit of mapping a system before touching it turns into a layout that's measured and settled before a single post is ordered.",
        "kate": "Kate's background is more than 20 years of federal intelligence analysis, along with a master's degree. Today she keeps the calendar, the county permits and any association submissions moving, and she's the one who tells customers exactly what comes next.",
        "cta_title": "Meet Us on Your Property",
        "cta_sub": "Schedule a free walk-through and talk the plan over with our team.",
        "meta": "Valrico Fence is 76 FENCE Tampa, owned by Tom and Kate Donnelly, fencing yards and acreage in Valrico, Bloomingdale, Dover, Durant, and nearby communities.",
    },
    "areas": {
        "title": "Valrico Area Service Map",
        "lead": f"Residential, acreage and gate projects in {AREA_LIST}.",
        "h2": "Where We Build",
        "intro": "Pick a community for notes on lots and local rules. Nearby but not listed? Give us a call.",
    },
    "contact": {
        "title": "Schedule a Free Property Walk",
        "lead": "Tell us about the property and the fencing you have in mind, and we'll arrange a time to come out.",
        "side_html": "<div class=\"divider\"></div><h3>Useful Details to Mention</h3><p>Roughly how much of the property you want fenced, and whether any part holds horses, goats or other animals. Note where you'd want gates and how wide the equipment is that has to pass through. A survey helps, especially on larger parcels.</p><h3>Part Yard, Part Acreage?</h3><p>That's our specialty. Describe both ends of the lot and we'll plan them together on a single visit.</p>",
    },
    "faq": {
        "title": "Valrico Fence FAQ",
        "lead": "Backyards, acreage, gates, pools, animals and county rules.",
        "cta_title": "Still Have a Question?",
        "cta_sub": "Call us and ask. We'll talk it through, whether you're ready to build or just planning.",
    },
    "faqs": [
        ("Can you fence my backyard and my pasture in the same project?",
         "Yes, and that's often the better way to do it. We plan both sections on one layout so the materials meet properly at the transition, the gates line up, and the crews work in a logical order. You get one quote covering everything."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, including general liability and workers' compensation. We can send a certificate of insurance on request."),
        ("Does a fence in Valrico need a permit?",
         "Valrico is unincorporated Hillsborough County, so county rules apply. Requirements depend on the type of fence, where it sits and whether it serves as a pool barrier. We check the rules for your address and draw the fence diagram you'd send with a permit application."),
        ("What fencing works for horses or other livestock?",
         "It depends on the animal. Board fence and open rail suit horses, while woven wire or field fence is the usual answer for goats, sheep and smaller stock. Tell us what you keep and we'll recommend a design."),
        ("How wide should a gate be for a tractor or trailer?",
         "Measure the widest piece of equipment you own and add working room. A double gate is common for vehicle access, and heavy gates need larger, deeper posts. We size each opening during the property walk."),
        ("I live in River Hills or Diamond Hill. Can you build my fence?",
         "Yes. Both are gated golf communities with association standards, which can vary by section. We'll prepare the drawing and product details for your review, then schedule once you're approved."),
        ("What's the best fence around a pool?",
         "Aluminum is a popular choice because it keeps the view open; vinyl works where you also want privacy. Either way, gates must close and latch by themselves to meet Florida's pool barrier law."),
        ("Can you install a driveway gate on a long drive?",
         "Yes. We build swing and slide driveway gates and can set them back from the road so a vehicle can pull off while the gate opens. Openers are quoted separately."),
        ("Which fence needs the least maintenance?",
         "Vinyl and aluminum need the least, usually just an occasional rinse. Wood looks great but needs sealing, and wire fence needs the line kept clear of growth."),
        ("What does the warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers defects in how we installed the fence. Materials are covered separately by their manufacturer."),
        ("How long does installation take?",
         "A typical backyard is one to two days on site. Larger acreage layouts take longer, and we give you a schedule with the quote."),
        ("Can I finance a fence?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> during your property walk. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types We Install Around Valrico",
        "lead": "Options for the yard near the house and the land beyond it.",
        "meta": "Vinyl, aluminum, wood, split rail, chain link and more: fence types 76 FENCE Tampa installs in Valrico, Bloomingdale, Dover and Durant.",
        "label": "{cat} &middot; Valrico",
        "intro_html": "<p class=\"hub-intro\">Most Valrico projects mix two or three of these. Privacy and pool fencing cluster around the house, while split rail, wire and chain link handle longer runs farther out. Tap any type for the details.</p>",
        "tiles": [("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "What a Fence Costs in Valrico",
        "lead": "Typical ranges for a residential yard, plus what changes the math on larger parcels.",
        "intro_html": "<p style=\"max-width:760px\">The table is built around ordinary backyards. If your project also covers pasture, a long side line or a driveway gate, those pieces are priced by their own footage and hardware, and your written quote breaks them out.</p>",
        "factors": [
            ("Mix of Materials", "Privacy panels, aluminum and field fence each have their own cost per foot, so the proportions on your property matter."),
            ("Gates &amp; Wide Openings", "Equipment and driveway gates need heavier posts and hardware than a walk gate."),
            ("Line Clearing", "Brush, roots or old wire along the route add labor and appear as a separate line on the quote."),
        ],
        "cta_title": "Get a Number for Your Property",
        "cta_sub": "We'll walk the parcel and send a written quote that breaks out each section.",
        "meta": "Typical fence costs in Valrico, FL by material and yard size, and the factors that change the price on mixed yard-and-acreage properties.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Which material belongs near the house, which belongs out on the line, and why.",
        "intro": ["Around Valrico we often use more than one material on a single property. Vinyl and aluminum dominate near the house; wood, chain link and open rail carry the longer runs. Here's what each does well."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Private, tidy and easy to keep clean near the house.",
            "meta": "Vinyl privacy fence installation in Valrico, Bloomingdale and Buckhorn.",
            "intro": ["Vinyl is the usual choice for the part of the property you live in: around the patio, beside the neighbor's yard or screening a work area. It doesn't need paint or stain, and a hose takes care of most cleaning."],
            "sections": [
                ("Where vinyl stops", ["On a mixed property, vinyl usually covers the first stretch from the house, then gives way to something more open. We plan the end post and the transition so the change looks intentional."]),
                ("Association colors", ["In planned neighborhoods and golf communities, approved colors are often limited. We confirm the options for your section before quoting."]),
            ],
            "glance": ["No painting or sealing", "Solid privacy", "Pairs with open fencing farther out", "Matching gates"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-free fencing for pools, views and small dogs.",
            "meta": "Aluminum fence installation in Valrico, River Hills and Diamond Hill.",
            "intro": ["Aluminum encloses a space without blocking the view, which is why it shows up around pools and on lots that look over a fairway, pond or field. It won't rust and holds its finish for years."],
            "sections": [
                ("Around the pool", ["We build aluminum pool barriers with gates that close and latch by themselves, following Florida's pool barrier law."]),
                ("Keeping small dogs in", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add short pickets near the ground so small dogs can't slip between the bars."]),
            ],
            "glance": ["Won't rust", "Keeps sightlines open", "Pool barrier builds", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "Warm, traditional fencing for yards and board-fenced paddocks.",
            "meta": "Wood privacy and board fence installation in Valrico and Dover.",
            "intro": ["Wood works two ways around Valrico: as a privacy fence near the house and as a board fence along a paddock or front field. It costs less to install than most options but needs regular sealing to last."],
            "sections": [("Upkeep", ["Seal or stain within the first year and repeat every few years, especially on runs that catch irrigation or sit in full sun."])],
            "glance": ["Privacy or board styles", "Lower upfront cost", "Needs sealing"],
        },
        "composite-fence": {
            "tagline": "A wood appearance without the refinishing.",
            "meta": "Composite fence installation in Valrico and River Hills.",
            "intro": ["Composite gives a privacy fence the look of wood with no staining schedule and no rot. It's a good fit beside a patio or pool where appearance matters most."],
            "sections": [],
            "glance": ["Wood look", "No staining"],
        },
        "chain-link-fence": {
            "tagline": "Durable, economical fencing for long runs and work areas.",
            "meta": "Chain link fence installation in Valrico, Dover and Durant.",
            "intro": ["Chain link is an efficient way to cover a lot of ground: side lines, garden plots, dog runs and equipment yards. Black vinyl-coated mesh blends into trees and pasture better than bare galvanized."],
            "sections": [],
            "glance": ["Cost-effective on long runs", "Black coating option"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for entrances and estate frontages.",
            "meta": "Ornamental steel fence and gate installation in Valrico and Diamond Hill.",
            "intro": ["Powder-coated ornamental steel suits a formal front line or the entrance to a long drive, where a heavier look and matching gate make a statement."],
            "sections": [],
            "glance": ["Powder-coated", "Matching entry gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "The looks Valrico owners choose, from full privacy at the house to open rail at the road."},
    "styles": {
        "privacy-fence": {"desc": "Full-height panels with no gaps, for a yard nobody can see into.", "tagline": "Your own private yard.", "meta": "Privacy fence installation in Valrico and Bloomingdale.", "intro": ["A privacy fence turns the area behind the house into an outdoor room. On larger parcels, it often covers only the yard and then hands off to open fencing beyond."], "sections": [], "glance": ["Common at 6'", "Vinyl, wood or composite"]},
        "semi-privacy-fence": {"desc": "Boards set with narrow gaps, so it filters the view instead of walling it off.", "tagline": "Screening with a breeze.", "meta": "Semi-privacy fence installation in Valrico.", "intro": ["Semi-privacy fencing softens the view without trapping heat, a good compromise beside a garden or along a side yard."], "sections": [], "glance": ["Air moves through"]},
        "horizontal-fence": {"desc": "Boards run sideways for a sleek line that suits newer houses.", "tagline": "A modern profile.", "meta": "Horizontal fence installation in Valrico.", "intro": ["Horizontal fencing suits newer homes and modern landscaping. Some associations restrict it, so we check first."], "sections": [], "glance": ["Contemporary look", "Association check"]},
        "picket-fence": {"desc": "Short, spaced pickets around a porch, garden bed or front walk.", "tagline": "Classic front-yard framing.", "meta": "Picket fence installation in Valrico and Durant.", "intro": ["A picket fence frames a front yard, a kitchen garden or a farmhouse porch without shutting anything in."], "sections": [], "glance": ["Typically 3' to 4'"]},
        "split-rail-fence": {"desc": "Two or three rails between posts, outlining land without hiding it.", "tagline": "Mark the land, keep the view.", "meta": "Split rail fence installation in Valrico, Dover and Durant.", "intro": ["Split rail outlines a property, a driveway or a front field with very little visual weight. Add welded wire behind it if it needs to hold a dog."], "sections": [], "glance": ["Open and rural", "Wire backing option"]},
    },

    "commercial_hub": {
        "title": "Commercial, Community &amp; Farm Fencing",
        "lead": "Fencing for businesses, associations and working land in east Hillsborough.",
        "intro": "East of Brandon, commercial work ranges from retail and office sites to community amenity areas and agricultural parcels. We fence perimeters, pools, equipment yards, service areas and pasture, with proposals that separate each section and gate so an owner, manager or board can review the scope clearly. Scheduling is planned around business hours, residents or field work as needed.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Boundary lines and heavy gates around yards, lots and working land.", "tagline": "Perimeters for working sites.", "meta": "Commercial and agricultural perimeter fencing in Valrico and Dover.", "intro": ["Chain link and steel perimeters with heavy gates for businesses, equipment yards and farm operations."], "sections": [], "glance": ["Heavy gates"]},
        "security-fencing": {"desc": "Barriers and controlled entries that keep unwanted visitors out.", "tagline": "Access you control.", "meta": "Security fencing in Valrico.", "intro": ["Ornamental steel and chain link security fencing with sturdy hardware for sites that need restricted access."], "sections": [], "glance": ["Restricted access"]},
        "hoa-fencing": {"desc": "Amenity, pool and boundary work for owners' associations.", "tagline": "Fencing for communities.", "meta": "HOA and POA fencing in Valrico-area communities.", "intro": ["We quote and install amenity, pool and boundary fencing for homeowner and property owner associations, with proposals prepared for board review."], "sections": [], "glance": ["Board-ready proposals"]},
        "dumpster-enclosures": {"desc": "Gated screens that hide trash containers and loading spots.", "tagline": "Screen the service area.", "meta": "Dumpster enclosures in Valrico.", "intro": ["Enclosures with gates wide enough for collection trucks, finished to suit the building."], "sections": [], "glance": ["Truck-width gates"]},
    },
    "other": {
        "fence-repair": {"tagline": "Fix the gate, post, panel or wire run that's failing.", "meta": "Fence repair in Valrico.", "intro": ["We repair dragging gates, leaning posts, broken panels and sagging wire on most fence types, whoever built them."], "sections": [], "glance": ["Gates, posts, panels, wire"]},
        "fence-staining": {"tagline": "Protect wood privacy and board fence from the weather.", "meta": "Fence staining in Valrico.", "intro": ["Stain and sealer slow the graying and checking that sun and rain cause on wood fencing."], "sections": [], "glance": ["Stain or sealer"]},
        "artificial-grass": {"tagline": "Turf for dog runs and shady spots.", "meta": "Artificial grass installation in Valrico.", "intro": ["Synthetic turf for dog runs, side yards and patches where grass won't take, with no mowing or watering."], "sections": [], "glance": ["No mowing"]},
        "diy-fence": {"tagline": "Support for owners building their own runs.", "meta": "DIY fence help in Valrico.", "intro": ["Materials at contractor pricing, post holes dug and layout visits for owners who want to build some or all of the fence themselves."], "sections": [], "glance": ["Contractor pricing"]},
        "retaining-walls": {"tagline": "Hold soil in place and steer runoff.", "meta": "Retaining walls in Valrico.", "intro": ["Retaining walls level a slope and manage runoff so a fence line has stable ground."], "sections": [], "glance": ["Runoff control"]},
    },

    "towns": {
        "title": "Fencing in {town}, FL",
        "lead": "Yard, pool, acreage and gate fencing for {town} properties, from 76 FENCE Tampa.",
        "materials_eyebrow": "Options",
        "materials_title": "Fence Materials for {town}",
        "nearby_title": "Nearby Communities",
        "faq_title": "Fencing Questions in {town}",
        "cta_title": "Schedule a {town} Property Walk",
        "cta_sub": "We'll walk the lot and send a written quote that covers every section.",
        "meta_title": "{town} Fence Company | Valrico Fence by 76 FENCE Tampa",
        "meta_description": "Fence installation in {town}, FL: privacy, pool, pasture and driveway gate fencing from 76 FENCE Tampa. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", suited to {town} properties.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy near the house",
            "wood-fence": "Wood privacy and board fence",
            "aluminum-fence": "Aluminum for pools and open views",
            "chain-link-fence": "Chain link for long runs",
            "composite-fence": "Wood-look composite",
            "steel-wrought-iron-fence": "Ornamental steel and entry gates",
        },
        "faq_picks": [0, 2, 4, 7],
        "notes": {
            "valrico": "Valrico is an unincorporated community in Hillsborough County, east of Brandon. Properties range from subdivision lots to larger parcels with room for animals and equipment.",
            "bloomingdale": "Bloomingdale sits southwest of Valrico, between Brandon and FishHawk. Most homes are in established subdivisions, where backyard privacy, pools and dogs drive the fence plan.",
            "dover": "Dover is a rural community in eastern Hillsborough County, west of Plant City. Larger parcels and agricultural land make field fence, long runs and wide gates common requests.",
            "durant": "Durant is a rural area southeast of Brandon along County Road 676, where homes often sit on acreage and a single property can need both yard fencing and pasture fencing.",
            "buckhorn": "The Buckhorn area is a group of Valrico subdivisions around a golf club. Some sections have association guidelines, so we confirm what applies before you choose a style.",
            "river-hills": "River Hills is a gated golf community in Valrico with its own owners' association, and fence standards can differ between sections. On course and pond lots, open fencing usually makes the most sense.",
            "diamond-hill": "Diamond Hill is a gated golf community in north Valrico. Association review comes first, and open aluminum is a frequent fit for lots that face the course.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Valrico homes, from compact yards to country lots.",
        intro=["A pool fence has to meet state law no matter how big the property is. On larger Valrico parcels, it's usually smarter to fence the pool area on its own than to rely on a long perimeter fence as the barrier."],
        local=("A barrier sized to the pool, not the parcel", [
            "When a property runs back toward pasture or woods, a perimeter fence is hard to keep child-proof along its full length, and farm gates rarely meet pool rules. We usually enclose the pool deck separately with aluminum or vinyl, so the barrier is compact, the gates are pool-rated, and the rest of the land can be fenced for animals or boundaries.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="A pre-inspection checklist for Valrico pool barriers.",
        intro=["Valrico is unincorporated Hillsborough County, so county inspectors handle the pool inspection. Florida's barrier law applies statewide; run through this list a few days before your appointment."],
        local=("Common misses on larger properties", [
            "On acreage, we see pool barriers that tie into an existing farm fence, which leaves wire gaps or a gate that doesn't self-latch. Another frequent problem is ground that slopes away from the fence, opening space under the bottom rail. Both are easier to fix before the inspector comes.",
        ])),
    "fence-gates": dict(
        tagline="Walk gates, equipment gates and pasture gates for Valrico properties.",
        intro=["On a property with yard and open land, gates do a lot of work: the mower, the trailer, the feed truck, the dog. We plan each one for its traffic so it opens easily and stays level."],
        local=("Gates between the yard and the land", [
            "The gate where the backyard meets the open acreage is the busiest on many Valrico lots. We size it for the widest equipment that crosses, set heavier posts for wide spans, and choose a latch that animals on either side can't nudge open.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for long drives and country frontages around Valrico.",
        intro=["Many Valrico-area homes sit well back from the road, and a driveway gate gives the property a defined entrance while keeping animals in and casual traffic out."],
        local=("Long drives and rural roads", [
            "On rural frontages, we set the gate back far enough for a vehicle, or a truck with a trailer, to pull completely off the road before it opens. Where power is a long way off, we'll talk through solar options for an opener, and we build the gate and posts ready for one either way.",
        ])),
    "dog-fence": dict(
        tagline="Dog fencing for Valrico yards and acreage.",
        intro=["Dogs on bigger properties have more to chase: deer, rabbits, livestock next door. The fence needs to fit both the dog and the land around it."],
        local=("A dog yard inside a bigger property", [
            "On acreage, fencing every foot of the boundary for a dog is costly and hard to keep tight. A dedicated dog yard off the back of the house, in vinyl, aluminum with puppy picket, or coated chain link, is often the better plan. We can add a dig guard where the ground is soft.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Valrico yards with small dogs.",
        intro=["If you want an open aluminum fence but have a small dog, puppy picket panels close the gaps near the ground while keeping the look of a standard fence."],
        local=("Small dogs on open lots", [
            "On golf-course lots and properties that look out over fields, owners often prefer to keep the view, and many associations require open fencing there anyway. Puppy picket aluminum does both. We confirm with your association before ordering and plan the gates to match.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing tired fencing on Valrico properties, near the house or out on the line.",
        intro=["Old wood privacy fence near the house and sagging wire out back often wear out around the same time. Replacing them together keeps the property consistent and saves a second mobilization."],
        local=("Updating a whole property at once", [
            "When we replace fencing on a mixed property, it's a chance to rethink the layout: move a gate to where you actually drive, change the privacy run to a lower-maintenance material, or swap old barbed wire for something safer for horses. Removal and haul-away appear as their own line on the quote.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm repairs for Valrico fences, from privacy panels to pasture lines.",
        intro=["After a storm, the priority is anything holding in children or animals: pool barriers first, then pasture and dog fencing, then the rest."],
        local=("Fallen trees and long fence lines", [
            "On wooded or rural parcels, storm damage usually comes from limbs and trees landing on the fence rather than wind alone. We clear the line, reset or replace damaged posts, and re-tension or replace wire so livestock stay put. Photograph everything before cleanup for your insurer.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Meets Florida's pool barrier law", "Separate enclosure on large lots", "Self-closing, self-latching gates", "Aluminum or vinyl", "Association styles respected"],
        sections=[
            ("What the law requires", [f"Florida requires a residential pool barrier at least 4 feet high on the outside, fully around the pool, without gaps a small child could pass through or footholds to climb, set back from the water's edge ({LAW}). Gates must open outward from the pool and close and latch automatically, with the release out of a child's reach."]),
            ("Coordinating with the pool build", ["Let us know when the pool contractor expects to finish. We plan the fence so it's complete before final inspection, and get you the drawing early for any association review."]),
            ("Choosing the material", ["Aluminum keeps an open view of the yard and land beyond, while vinyl adds privacy. Either way, the outside face must not offer handholds or footholds."]),
        ],
        faqs=[("Can my perimeter fence be the pool barrier?", "In some cases, but on larger properties a separate pool enclosure is usually simpler and safer."),
              ("When should I schedule the fence?", "Once the pool has a completion date, so the fence doesn't delay inspection."),
              ("Are there alternatives to a fence?", f"For new pools, Florida law also allows options such as covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gates self-close and self-latch", "4' measured on the outside", "No gaps at the bottom", "Nothing to climb outside", "House doors addressed"],
        sections=[
            ("Using this list", [f"These items follow Florida's pool barrier statute ({LAW}). The inspector also applies the building code, so treat this as preparation rather than a guarantee."]),
            ("Testing the gate", ["Open the gate a little and release it, then open it fully and release it. It should swing closed and latch both times, open away from the pool, and have its release where a child can't reach."]),
            ("Height and ground", ["Measure 4 feet from the outside at the lowest point, especially where the ground slopes. Check for washouts under the bottom rail."]),
            ("Climbing aids", [f"Pool equipment, AC units, woodpiles and furniture beside the fence can count as climbing aids. Doors from the house to the pool need an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Can a farm fence serve as part of the barrier?", "Rarely. Wire and farm gates usually don't meet the requirements."),
              ("What fails most often?", "Gates that don't close and latch reliably on their own."),
              ("Can you check my barrier first?", "Yes. Book a visit and we'll go through it with you.")]),
    "fence-gates": dict(
        glance=["Sized for your equipment", "Heavy posts for wide spans", "Animal-proof latches", "Double gates available", "Pool-rated hardware"],
        sections=[
            ("Picking a width", ["A 4' gate handles people and bins, a 5' gate fits most riding mowers, and a double gate covers trucks, trailers and tractors."]),
            ("Staying level", ["Vinyl and wood gates get internal metal frames, and gate posts are set deeper and larger than line posts so the gate doesn't sag."]),
            ("Closing and latching", ["Self-closing hinges and secure latches matter for pools and animals. Pool gates must also open away from the water."]),
        ],
        faqs=[("Can you add a gate to my existing fence?", "Usually, on most fence types."),
              ("Why does my gate drag?", "Typically a post that's too small or shallow, or a gate without an internal frame."),
              ("What latch works with horses?", "One they can't lip open; we'll recommend a style for your animals.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Set back for pull-off", "Ready for an opener", "Solar options", "Matched to your fence"],
        sections=[
            ("Swing or slide", ["Swing gates need a clear, fairly level arc. Slide gates suit sloped drives, short setbacks and wide openings, provided there's room alongside."]),
            ("Setback from the road", ["Setting the gate back lets a vehicle, or a truck and trailer, get fully off the road while it opens."]),
            ("Openers", ["Openers are quoted separately, with operator, safety sensors and power. Automated gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can I add an opener later?", "Yes, if the gate and posts are built for it from the start."),
              ("Does solar power work?", "Often, where running power to the gate isn't practical."),
              ("Do I need association approval?", "In gated or planned communities, usually yes.")]),
    "dog-fence": dict(
        glance=["Tall enough for your breed", "Tight bottom gaps for little dogs", "Buried wire for diggers", "Latches a nose can't open", "A fenced dog yard off the house"],
        sections=[
            ("How tall", ["For a typical small or mid-size dog, 4' is usually plenty. Big, athletic dogs and determined jumpers generally call for 5' or 6'."]),
            ("Along the ground", ["On aluminum, puppy picket panels shrink the spaces near grade. For a dog that tunnels, we bury a strip of wire along the inside of the line."]),
            ("At the gate", ["A gate someone forgot to shut is the usual way out. Hinges that pull it closed and a latch a dog can't paw loose take care of that."]),
        ],
        faqs=[("How tall should the fence be for a big dog?", "Most large breeds need 5' or 6'; we'll size it to yours."),
              ("Should I fence the whole acreage for my dog?", "A dedicated dog yard is often more practical and secure."),
              ("Can buried wire go along a fence I already have?", "In most cases, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Narrower gaps near the ground", "Looks like standard aluminum", "Keeps the view open", "Matching self-closing gates", "Rust-free"],
        sections=[
            ("What it is", ["Puppy picket is an aluminum panel with extra short pickets between the standard ones along the bottom, usually across the lowest 12 to 18 inches. That narrows the gap there from just under 4 inches to about 2."]),
            ("Who it's for", ["It's designed for small breeds and puppies. It won't contain a climbing cat or a dog that jumps; those need height or a different design."]),
            ("Gates and the bottom edge", ["Use matching puppy picket gates with self-closing hinges, keep the bottom rail close to grade, and add a dig guard for diggers."]),
        ],
        faqs=[("Will my association allow it?", "Usually, where open aluminum is allowed, since it looks like the same style. We confirm first."),
              ("Can it be added to an existing aluminum fence?", "Sometimes. Send a photo and we'll check."),
              ("Does it cost more?", "Somewhat, because each panel has more pickets. Your quote shows the difference.")]),
    "fence-replacement": dict(
        glance=["Old fence removed", "Posts reset properly", "Layout updated", "Material upgrades", "Removal itemized"],
        sections=[
            ("Repair or replace", ["One leaning post or a few broken boards can be repaired. Movement along a whole run, or failing wire in many places, usually means replacement."]),
            ("Order of work", ["Property walk and quote, any association review and county permit, then removal and installation, normally back to back."]),
            ("Changing materials", ["Replacement is the natural time to switch materials or move a gate, as long as any association rules allow it."]),
        ],
        faqs=[("Why is my fence leaning?", "Usually shallow posts, rot at the base or soft ground."),
              ("Can you reuse the old posts?", "Rarely. New posts are what make the new fence last."),
              ("How long does it take?", "A backyard is typically one to two days on site; larger properties take longer.")]),
    "hurricane-fence-repair": dict(
        glance=["Avoid downed lines", "Photograph before cleanup", "Pool and animal fencing first", "Repair-or-replace assessment", "Deeper posts on rebuilds"],
        sections=[
            ("First steps", ["Keep clear of downed power lines, photograph the damage from several angles before moving anything, and secure the pool area and any animals."]),
            ("Repair or replace", ["Panels or wire on sound posts can usually be repaired. Posts that are broken, leaning or lifted along a run usually mean replacement."]),
            ("Rebuilding stronger", ["Deeper posts and heavier materials hold up better. Open designs let wind pass through."]),
        ],
        faqs=[("Will insurance cover it?", "Many policies cover wind damage; check with your agent. We provide written estimates."),
              ("Do I need approval to rebuild?", "Like-for-like repairs often don't; design changes may."),
              ("How quickly can you come?", "Call early, and tell us if animals or a pool depend on the fence.")]),
}

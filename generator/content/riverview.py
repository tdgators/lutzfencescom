# -*- coding: utf-8 -*-
"""riverviewfences.com — its own look and its own words.

Voice: the first-time buyer's guide. Riverview is a large, fast-growing unincorporated community in
south Hillsborough County along the Alafia River, mostly newer master-planned subdivisions with
HOAs, plus older streets and riverfront lots, busy commuter roads (US 301, Boyette Rd, Big Bend Rd),
young families, dogs, pools, and pond or preserve lots. Many owners here are buying a fence for the
first time, often on a home they just closed on. The angle is "your first fence": explain the order
things happen in (association approval, survey and layout, permit and utility locate, install), what
to ask any fence company, and where the surprises usually hide. Patient and explanatory, like a
knowledgeable friend walking you through a purchase you've never made. Not Wesley Chapel's crisp
one-visit planner, not Starkey's kids-and-dogs warmth, not North Tampa's refined HOA tone, not
Brandon's straight-answers-and-road-noise.

Permits: Riverview and every listed place are unincorporated Hillsborough County. Keep it hedged:
"we look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide." No code numbers, heights or setbacks
beyond the state pool barrier law (Fla. Stat. 515.29 / 515.27). 811 wording follows the Call 811
article in articles.py (Fla. Stat. ch. 556, at least 2 full business days' notice, free).
Never name manufacturers, quote prices, or claim years, job counts or response times.

Town locations checked Dec 2026 (Wikipedia unless noted): Riverview is an unincorporated CDP in
Hillsborough County; the Alafia River flows through its northern part. Boyette is an unincorporated
community in the eastern part of the Riverview CDP (a former CDP, merged into Riverview in 2010).
Progress Village is a CDP bordering Riverview on the west, with I-75 as its eastern edge. Gibsonton
is a CDP bordered by Riverview to the north and east and Hillsborough Bay to the west; the Alafia
runs through it and US 41 crosses its center. Apollo Beach is a CDP southwest of Riverview on Tampa
Bay with an extensive canal system. Panther Trace: Hillsborough County plat listings ("Panther Trace Ph 1B/C", "Panther Trace Phase 1
Townhomes") and Florida Auditor General filings for Panther Trace I and II Community Development
Districts (clubhouses on Bramfield Dr and Newgate Crest Dr, Riverview). Dec 2026."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Every place here is unincorporated Hillsborough County, so both town_permit lines say so.
TOWNS = [
    ("Riverview", "riverview"), ("Boyette", "boyette"), ("Panther Trace", "panther-trace"),
    ("Progress Village", "progress-village"), ("Gibsonton", "gibsonton"), ("Apollo Beach", "apollo-beach"),
]

AREA_LIST = "Riverview, Boyette, Panther Trace, Progress Village, Gibsonton, and Apollo Beach"

LOCAL_SECTION = dict(
    eyebrow="Before You Buy",
    title="Four Things New Owners Rarely Know to Ask",
    intro="Most Riverview homeowners we meet have never bought a fence before. Nobody hands you a checklist at closing, so here's the short one we wish everybody had.",
    cards=[
        ("Where Is My Property Line, Really?", "Sod seams, sprinkler heads and the neighbor's mulch bed are not boundary markers. The survey in your closing paperwork is the place to start, and we lay the fence out from it."),
        ("Does My Association Have to Say Yes?", "In most Riverview subdivisions, yes, and before any post goes in. Ask for the current fence guidelines in writing; we'll build the application packet from them."),
        ("What's Buried Under the Yard?", "Irrigation lines, pool pump wiring and cable drops often run right where a fence wants to go. Public lines get marked through 811; private ones need a conversation with us."),
        ("What Happens Behind the Pond?", "Retention ponds, conservation areas and easements along the back of many lots can limit where a fence may stand. We check the plat and the association rules before drawing the line."),
    ],
)

COPY = dict(
    hero_lead="New fences and replacements across Riverview: we tear out the old fence, haul it away and build the new one, with the approvals you'll need, the layout and the price explained up front.",
    why_local=("Owners Who Explain Every Step", "76 FENCE Tampa belongs to Tom &amp; Kate Donnelly. On a Riverview job, they make sure you understand the plan, the paperwork and the price before anything gets built."),
    about_lead="Riverview Fences is the South Hillsborough name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
    about_story=[
        "Riverview Fences is how 76 FENCE Tampa works with homeowners along the Alafia and south toward the bay. Tom &amp; Kate Donnelly own the business.",
        "Much of our work here is replacing a fence that has leaned, rotted or simply worn out: we tear the old one down, haul it off and build the new one in its place. The rest is often a family's very first fence, so we spend real time on the explaining either way.",
    ],
    service_areas_meta=f"Riverview Fences by 76 FENCE Tampa installs privacy, pool, dog and gate fencing for homeowners in {AREA_LIST}.",
    faq_lead="Answers for Riverview homeowners replacing an old fence or buying their first: tear-out, approvals, surveys, permits, pools, pets and price.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Buying your first fence in {town}? {brand} walks you through it in order: what your association needs, where the line sits, what's buried in the yard, and then the build.",
        "Plenty of {town} calls start with an old fence that's leaning, rotting or falling apart. {brand} tears it down, hauls it away and builds the replacement, with each step laid out before work begins.",
        "In {town}, the fence itself is often the easy part. {brand} walks you through the approval, the layout and the locate first, so installation day goes the way you pictured it.",
        "Whether it's replacing a tired builder fence or enclosing a brand-new yard, {brand} gives {town} owners a written plan they can actually follow, start to finish.",
    ],
    town_why=[
        "Tom &amp; Kate Donnelly own {brand}, so the people explaining your {town} quote are the ones accountable for the result.",
        "Your {town} installation carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>, while materials keep the coverage their makers provide.",
        "{brand} serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and we'll walk you through which approvals your {town} address needs.",
    ],
    town_permit=[
        "{town} is unincorporated, so Hillsborough County is the government reviewing fence work there, and your association may have its own say first. We look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide.",
        "There's no city government in {town}; it sits in unincorporated Hillsborough County. Whether a permit applies can depend on the fence and what it encloses, especially a pool. We look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide.",
    ],
)

THEME = dict(
    body_class="theme-modern",
    fonts_href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,600;7..72,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Literata', Georgia, 'Times New Roman', serif",
        "--font-body": "'Plus Jakarta Sans', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--head-spacing": "-.01em",
        "--accent": "#2d6a66",
        "--accent-dark": "#132e2c",
        "--eyebrow": "#2f7a72",
        "--alt-bg": "#eef4f2",
        "--hero-eyebrow": "#9fd9cc",
        "--hero-bg": "linear-gradient(140deg, #132e2c 0%, #1f4a47 50%, #2d6a66 100%)",
        "--btn-radius": "3px",
        "--section-pad": "74px",
    },
    hero="split",
    hero_image="hero/starkey-hero.webp",  # reused from starkey (AI scenery)
    hero_video="starkey-hero.mp4",
    home_sections=[
        ("process", False), ("local", True), ("why", False), ("neighborhoods", True), ("services", False),
        ("budget", True), ("reviews", False), ("warranty", True), ("faq", False), ("areas", True),
    ],
    detail_layout="longform",
    town_sections=["intro", "faq", "materials", "nearby"],
)

LICENSED = "76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, carrying general liability and workers' compensation coverage."

CONTENT = {
    "labels": {"estimate": "Plan My Fence", "glance": "Before You Decide", "or_call": "or reach us at", "read_more": "Keep going &rarr;",
               "related_materials": "Compare These Materials Too", "related_styles": "Styles to Weigh Against It",
               "related_commercial": "Related Community &amp; Business Work", "related_other": "Other Help We Offer",
               "related_new": "Next on Your Reading List", "page_faq": "First-Timer Questions",
               "modal_title": "Plan Your Fence With Us"},
    "trust": [
        ("Licensed &amp; Insured", "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties"),
        ("Every Step Explained", "Approval, layout, locate, install"),
        ("76-Week Warranty", '<a href="warranty.html">For how we build it</a>'),
        ("Owned by Tom &amp; Kate", "76 FENCE Tampa"),
    ],
    "reviews": {"picks": ['elizabeth_c', 'angel', 'elizabeth_h', 'mark_i', 'mark_l', 'miguel'],
                "title": "Riverview Fences Reviews",
                "lead": "Google reviews left for 76 FENCE Tampa, the company that runs Riverview Fences.",
                "intro": "Our Lutz office and our Tampa office each keep a Google Business Profile, and both are rated 5.0 stars. Below is a selection; the complete set lives on Google.",
                "leave_title": "Was Your Fence One of Ours?",
                "leave_text": "If you're a recent customer, a few sentences on Google tell the next first-time buyer in South Hillsborough what to expect. Thank you for taking the time.",
                "cta_title": "Ready to Start Your Own?",
                "cta_sub": "Book a free visit; your written, itemized quote follows.",
                "meta_title": "Reviews | Riverview Fences by 76 FENCE Tampa",
                "meta": "See Google reviews of 76 FENCE Tampa, the company behind Riverview Fences, and share your own experience."},
    "financing": {"title": "Fence Financing for Riverview Homeowners",
                  "lead": "Monthly payment options through Wisetack, handy when a new house has already stretched the budget.",
                  "intro": "Plenty of families fence a yard within months of moving in, right when closing costs and new furniture have taken their share. If paying over time makes more sense, bring up Wisetack financing during your visit and weigh the offer against your itemized quote before you decide. Financing is subject to credit approval.",
                  "cta_title": "Mention Financing When We Visit",
                  "cta_sub": "Tell us you'd like to see payment options and we'll include the details with your quote.",
                  "meta_title": "Riverview Fence Financing with Wisetack | Riverview Fences",
                  "meta": "Pay for a Riverview fence over time with Wisetack financing, subject to credit approval. Ask about it at your free visit."},
    "care": {"title": "Looking After Your First Fence in Riverview",
             "lead": "Simple habits that keep a new privacy, pool or dog fence working the way it did on day one.",
             "intro": "Nobody tells new owners that a fence needs a little attention. It doesn't take much, and most of it is noticing problems early.",
             "local": {"title": "Sprinklers, Ponds &amp; Busy Yards", "paragraphs": [
                 "Reclaimed or well-water sprinklers hitting the same boards every night stain vinyl and soak wood. Turn the heads so they water the lawn, not the fence, and rinse any rust-colored spotting while it's fresh.",
                 "On lots that back up to a pond or preserve, vines and brush creep in from the far side. Trim them back a couple of times a year, and after a heavy rain check that soil hasn't washed out under the bottom rail, especially on a pool barrier."]},
             "cta_title": "Something Loose, Leaning or Not Latching?",
             "cta_sub": "We repair fences all over South Hillsborough, including ones we didn't install.",
             "meta_title": "Fence Care Tips for Riverview Homes | Riverview Fences",
             "meta": "Easy upkeep for vinyl, wood and aluminum fences in Riverview: aiming sprinklers, clearing pond-side growth and keeping pool gates latching."},
    "footer_about": f"Riverview Fences (riverviewfences.com) is the Riverview website of 76 FENCE Tampa, part of the national 76 FENCE network. We help homeowners plan and install fences in {AREA_LIST}.",
    "cta": {"title": "Let's Plan Your Fence Together", "sub": "Wherever you are in South Hillsborough, we'll come walk the yard, explain each step and follow up with an itemized written quote."},
    "warranty_box": {
        "eyebrow": "After Installation",
        "title": "76 Weeks of Coverage on Our Work",
        "text": "Our {name} from {issuer} starts on completion day and lasts {approx}, {weeks} weeks in all. If something caused by the way we installed {context} goes wrong during that time, say a gate that starts dragging or a post that shifts, we return and fix it at no cost to you. The panels, posts and hardware themselves carry whatever warranty their maker offers.",
    },
    "hoa_guide": {
        "title": "Getting Your Riverview HOA to Approve a Fence",
        "lead": "The step most first-time fence buyers in Riverview don't see coming, explained.",
        "intro": "Most homes in Riverview's newer subdivisions come with an association and written rules about fences. Skipping approval can mean being told to change or remove a fence after it's paid for. Here's how the review usually works and how to make it go smoothly.",
        "local": {
            "title": "What Riverview Owners Run Into",
            "paragraphs": [
                "Communities built in phases sometimes have rules that differ from one section to the next, and guidelines get updated as builders finish out. Request the current fence standards from your management company rather than relying on the copy from your closing folder.",
                "Lots on a pond, preserve or common area are where reviewers look hardest, since the fence there is visible to everyone. Expect questions about style, color, height and exactly where the line stops. We prepare the drawing, the product sheet and a marked-up survey so your application answers those questions up front.",
            ],
        },
        "cta_title": "Want Help With the Application?",
        "cta_sub": "We'll put the drawing and product details together for you to submit, and book installation once the approval letter arrives.",
        "meta_title": "HOA Fence Approval in Riverview, FL | Riverview Fences",
        "meta": "How Riverview homeowners get association approval for a new fence: current guidelines, pond and preserve lots, and what to submit.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Riverview Fences | Fence Company in Riverview, FL — 76 FENCE Tampa",
        "meta_description": "Fence replacement with tear-out and haul-away, first fences, pool barriers and dog fences for Riverview, Boyette, Gibsonton and Apollo Beach. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Riverview Fences · 76 FENCE Tampa",
            "h1": "Your New Fence, Done in the Right Order",
            "lead": "Replacing a worn-out fence or putting up your first one? We tear down the old fence, haul it away and build the new one, and explain every step along the way, from association approval to the final gate latch.",
            "cta": "Plan My Fence",
            "badges": ["Old Fence Torn Out &amp; Hauled Away", "HOA Drawings Prepared",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Owner-Run Company"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Riverview Calls Us",
            "title": "A Fence Company That Teaches as It Goes",
            "intro": "Riverview Fences is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed and Insured", LICENSED),
                ("Nothing Left Unexplained", "You'll know what we're doing, why, and what comes next. If a question feels basic, ask it anyway; most first-time buyers have the same ones."),
                ("Quotes You Can Compare", "Footage, gates, removal and any extras are listed line by line, so you can hold our quote next to anyone else's."),
                ("76-Week Workmanship Warranty", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers the installation; each manufacturer warrants its own materials."),
                ("Paperwork Made Easier", "You submit the association application and any county permit as the owner. We give you the fence diagram for both and request the utility locate. We look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide."),
                ("Wisetack Financing", "Prefer monthly payments? Ask about <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "South Hillsborough",
            "title": "Communities We Serve Around Riverview",
            "intro": "From the Alafia River down to the canals of Apollo Beach. Pick a community for notes on what fencing there usually involves.",
            "more": "Read the notes &rarr;",
        },
        "process": {
            "eyebrow": "How a First Fence Happens",
            "title": "The Order That Avoids Surprises",
            "intro": "Most fence headaches come from doing things out of sequence. Here's the order we follow on every Riverview project, and why.",
            "steps": [
                ("1. Association Approval", "If you have an HOA, its written approval comes first. We draw the layout and gather product details for your application."),
                ("2. Survey and Layout", "We work from your survey to place the fence, gates and corners, and flag any easement, pond bank or preserve edge."),
                ("3. Permit and Locate", "We check whether the county needs a permit, then request the 811 locate so public utility lines are marked before digging."),
                ("4. Install and Walk-Through", "The crew builds it, and we walk the finished fence with you, testing every gate and latch before we leave."),
            ],
        },
        "services": {
            "eyebrow": "Choosing a Material",
            "title": "What Riverview Yards Usually Need",
            "intro": "Privacy from the house next door, a pool that passes inspection, a dog that stays put. Here's which material does each job best.",
            "more": "Compare &rarr;",
        },
        "styles": {
            "eyebrow": "Styles",
            "title": "Fence Looks for Newer Riverview Homes",
            "intro": "Settle on a look your association allows, then we'll suggest the material that delivers it.",
            "more": "See this style &rarr;",
        },
        "reviews": {
            "eyebrow": "Customer Reviews",
            "title": "What 76 FENCE Tampa Customers Wrote",
            "intro": "A few reviews from our Lutz and Tampa Google profiles, both rated 5.0 stars.",
        },
        "budget": {
            "eyebrow": "Budgeting Your First Fence",
            "title": "Why Two Riverview Quotes Can Differ",
            "intro": "When you compare quotes, look past the total. These are the lines that move it most on a typical Riverview lot.",
            "button": "Open the Pricing Guide",
            "cards": [
                ("Footage and Height", "Total length drives the price, and taller panels cost more per foot. Measure what you actually want enclosed, not the whole lot."),
                ("Gates and Hardware", "Each gate adds posts, framing and latches. Pool-rated gates and wide drive gates cost more than a simple walk gate."),
                ("Taking Out the Old Fence", "Replacing a builder-installed fence means removal and hauling. A good quote lists that separately so you can see it."),
            ],
        },
        "pricing": {
            "eyebrow": "Costs",
            "title": "Ballpark Ranges for Riverview Yards",
            "intro": "The ranges describe a typical subdivision backyard. Your written quote is the real figure, built from your footage, gates and material.",
            "button": "See Full Pricing",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "Fences Riverview Owners Choose Most",
            "intro": "The materials that show up most in Riverview backyards. Tap one to learn what it's good at.",
            "button": "Browse All Fence Types",
            "tiles": [
                ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"),
                ("Wood Privacy", "wood", "wood-fence.html"), ("Picket", "picket", "picket-fence.html"),
                ("Chain Link", "chain-link", "chain-link-fence.html"), ("Composite", "composite", "composite-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Visit",
            "title": "Start With a Conversation",
            "intro": "Tell us about the house and what the fence needs to do. We'll visit, explain your options and send an itemized quote.",
            "points": ["Every step explained", "Association drawing prepared", "811 locate requested for you", "Itemized quote, no pressure"],
        },
        "commercial": {
            "eyebrow": "Communities &amp; Businesses",
            "title": "Fencing for Associations and Local Businesses",
            "intro": "Besides homes, we fence amenity areas, pond edges, storefront service areas and lots across South Hillsborough.",
        },
        "diy": {
            "eyebrow": "DIY Help",
            "title": "Handy and Want to Build It Yourself?",
            "intro": "Some first-time owners want to do part of the job. We can help with the parts that are hardest to get right.",
            "tiles": [
                ("Materials at Our Price", "Order panels, posts and hardware through us and install them on your schedule."),
                ("Holes Dug for You", "We auger the post holes on your marked line, and you take it from there."),
                ("Layout Consultation", "A paid visit where we mark the line, size the gates and write up your parts list."),
            ],
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "Riverview, Gibsonton, Apollo Beach &amp; Nearby",
            "intro": "We work throughout Riverview and the unincorporated communities around it in South Hillsborough County.",
        },
        "faq": {"eyebrow": "FAQ", "title": "What First-Time Buyers Ask Us"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Riverview Fences",
        "lead": "Helping South Hillsborough homeowners buy their first fence with confidence. Run by its owners, Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Our Story",
        "story_title": "We'd Rather Explain Than Upsell",
        "story": [
            f"Riverview Fences is the local name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network. We install and repair fences in {AREA_LIST}.",
            "Riverview has grown quickly, and many of the people who call us have just moved into a new home. They've bought houses before, maybe, but never a fence, and they don't know there's an association to satisfy, a survey to check or utility lines to mark first. We treat that as part of the job: we explain the order things happen in and take care of the parts we can.",
            "What the national 76 FENCE network adds is behind the scenes: training, installation standards that have been tested on a lot of yards, and a reliable supply of materials. What local ownership adds is simpler. When you have a question in a year, you call the same two people who signed your quote.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Before fencing, Tom spent upward of twenty years on technology for banks and financial companies; as a principal engineer, he managed teams on several continents. Projects in that world live or die on checklists and clear handoffs, so he runs a Riverview fence job the same way: written steps, no guesswork, and a customer who always knows which step is next.",
        "kate": "Kate's background is two decades and more of intelligence analysis for the federal government, along with a master's degree. Her job at 76 FENCE Tampa is the part first-time buyers never see: tracking each HOA application and permit, lining up crew dates, and sending updates so nobody is left wondering where their fence stands.",
        "cta_title": "Have Questions Before You Start?",
        "cta_sub": "Book a free visit and ask us anything; there's no obligation.",
        "meta": "Riverview Fences is 76 FENCE Tampa, owned by Tom and Kate Donnelly, helping homeowners in Riverview, Boyette, Gibsonton and Apollo Beach plan and install their fences.",
    },
    "areas": {
        "title": "Riverview Service Area",
        "lead": f"Privacy, pool, dog and gate fencing for homeowners in {AREA_LIST}.",
        "h2": "Where We Install",
        "intro": "Choose a community to see what a fence there typically involves. If your neighborhood is close by and missing from the list, call and we'll tell you whether we cover it.",
    },
    "contact": {
        "title": "Book a Free Fence Visit",
        "lead": "Tell us about your home and what you want the fence to do. We'll find a time to come out and walk the yard with you.",
        "side_html": "<div class=\"divider\"></div><h3>Have These Handy</h3><p>Your survey from closing, the name of your HOA or management company, and any photos of the yard. If you know you have a pool, an irrigation system or an invisible dog fence, mention it.</p><h3>Never Bought a Fence?</h3><p>That's most of our Riverview customers. We'll explain approvals, layout and timing at the visit, so you don't need to research anything first.</p>",
    },
    "faq": {
        "title": "Riverview Fences FAQ",
        "lead": "Approvals, surveys, permits, utility locates, pools, dogs and cost, answered for first-time fence buyers.",
        "cta_title": "Still Wondering About Something?",
        "cta_sub": "Call or book a visit. We're happy to explain, even if you're just starting to think about it.",
    },
    "faqs": [
        ("I've never bought a fence. Where do I start?",
         "With a phone call or a free visit. We look at the yard, ask what the fence needs to do, and explain the order things happen in: association approval, layout from your survey, any permit, the utility locate, then installation. You'll get an itemized written quote to think over."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, with general liability and workers' compensation. We can send a certificate of insurance if your association asks for one."),
        ("Do I need a permit for a fence in Riverview?",
         "Riverview is unincorporated, so Hillsborough County is the permitting authority. Whether a permit applies can depend on the type of fence, its location and whether it encloses a pool. We look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide."),
        ("Does my HOA have to approve the fence first?",
         "In most Riverview subdivisions, yes. Get approval in writing before anything is installed. We prepare the drawing and product details for your application and schedule the work after the approval comes back."),
        ("How do I know where my property line is?",
         "Start with the survey from your closing documents. We lay the fence out from it. If there's no survey, or the corners are in question, a licensed surveyor can stake them before we build."),
        ("Do I have to call 811?",
         "Florida law (Chapter 556) calls for a locate request at least 2 full business days before digging, and the service is free. On our jobs, we file the ticket. Private lines you own, like sprinklers or wiring to a pool pump, aren't marked, so tell us about them."),
        ("Can I replace the fence my builder put in?",
         "Usually, yes. Many owners upgrade a builder-installed fence to a different material or height. Your association will likely want to review the change, and the quote will list removal of the old fence separately."),
        ("What's the best fence for a pool?",
         "Aluminum keeps the pool in view, and vinyl gives you privacy. Either way, Florida's pool barrier law requires gates that close and latch on their own, and we build to it."),
        ("What should I ask any fence company before signing?",
         "Who submits approvals and permits and who supplies the drawings, who requests the utility locate, what the warranty covers, whether removal of an old fence is included, and how gates are built to resist sagging. A clear quote answers most of those in writing."),
        ("Which material needs the least upkeep?",
         "Vinyl and aluminum need very little. Wood costs less up front but needs stain or sealer every few years to hold up in our weather."),
        ("What does the warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers problems caused by our installation. Materials carry their manufacturer's own warranty."),
        ("Can I finance my fence?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> during your visit. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types for Riverview Homes",
        "lead": "Options for new subdivisions, older streets and waterfront lots.",
        "meta": "Vinyl, aluminum, wood, picket, chain link, composite and more: fence types 76 FENCE Tampa installs in Riverview, Gibsonton and Apollo Beach.",
        "label": "{cat} &middot; Riverview",
        "intro_html": "<p class=\"hub-intro\">In Riverview's subdivisions, vinyl privacy and aluminum handle most backyards and pools. Wood remains a budget-friendly choice where associations allow it, and chain link keeps dogs in along side yards. Choose any type for the details.</p>",
        "tiles": [("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "What a Fence Costs in Riverview",
        "lead": "Typical ranges for a subdivision backyard, plus a guide to reading a fence quote for the first time.",
        "intro_html": "<p style=\"max-width:760px\">The table covers a typical Riverview backyard. Your own price depends on footage, height, gates and whether an old fence comes out first, and your written quote lists each of those on its own line so you can compare it with others.</p>",
        "factors": [
            ("How Much Fence You Actually Need", "Many owners fence only the back and sides, tying into the house. Less footage means a smaller bill."),
            ("Gate Count and Type", "Each gate adds hardware and stronger posts. A pool-rated gate or a double drive gate costs more than a single walk gate."),
            ("Removing a Builder Fence", "Tear-out and haul-away of an existing fence are priced as their own line item."),
        ],
        "cta_title": "Get Your Own Number",
        "cta_sub": "We'll measure the yard and send an itemized quote you can compare line by line.",
        "meta": "Typical fence costs in Riverview, FL by material and yard size, and what to look for when comparing quotes for your first fence.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "A first-timer's comparison of what each material costs to own, how it looks and what it's best at.",
        "intro": ["If you're new to fences, the choice usually comes down to three questions: how much privacy you want, how much upkeep you'll tolerate and what your association allows. Here's how each material answers them in Riverview."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Privacy without painting, the most common Riverview backyard choice.",
            "meta": "Vinyl privacy fence installation in Riverview, Boyette and Apollo Beach.",
            "intro": ["Vinyl is the default in many Riverview subdivisions for good reason: it blocks the view of the house next door, never needs paint and cleans up with a hose. It's a smart pick for a first fence you don't want to think about again."],
            "sections": [
                ("Check the approved colors", ["Many associations allow only certain vinyl colors or heights. We confirm yours before quoting so you don't fall for a panel you can't use."]),
                ("Close neighbors", ["On tight lots, a full privacy panel along the side yard is the most common request. We plan the posts around utility marks and the side-yard drainage swale."]),
            ],
            "glance": ["Never needs paint", "Blocks the view", "Washes clean", "HOA colors confirmed"],
        },
        "aluminum-fence": {
            "tagline": "See-through, rust-free fencing for pools, ponds and small dogs.",
            "meta": "Aluminum fence installation in Riverview, Gibsonton and Apollo Beach.",
            "intro": ["Aluminum keeps the view open, which is why it's so common on pond and preserve lots and around pools. It won't rust, and many associations require it where a fence faces water or common areas."],
            "sections": [
                ("Around a pool", ["Our aluminum pool fences use self-closing, self-latching gates built to Florida's pool barrier law."]),
                ("For puppies and little dogs", ["Add <a href=\"puppy-picket-fence.html\">puppy picket</a> panels and the extra pickets at the bottom keep small dogs from slipping between bars."]),
            ],
            "glance": ["Keeps the view", "No rust", "Pool-rated gates", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "Classic privacy at a friendlier price, where your association allows it.",
            "meta": "Wood privacy fence installation in Riverview and Progress Village.",
            "intro": ["Wood usually costs the least up front of the privacy options and looks warm and natural. The trade-off is upkeep: plan on staining or sealing it every few years."],
            "sections": [("A first-timer's note", ["Some Riverview associations limit or exclude wood, so check before you get attached to it. On older lots without an association, it remains a popular budget choice."])],
            "glance": ["Lower starting cost", "Natural look", "Needs stain or sealer"],
        },
        "composite-fence": {
            "tagline": "The look of wood boards with far less upkeep.",
            "meta": "Composite fence installation in Riverview and Apollo Beach.",
            "intro": ["Composite gives you a wood-grain look without staining or rot. It costs more up front than vinyl or wood, so it's usually chosen by owners who plan to stay a long time and want the fence to look good next to a patio."],
            "sections": [
                ("Is it worth it for a first fence?", ["If you'll be in the house for many years and hate maintenance, composite can make sense. If budget matters most right now, vinyl gets you similar privacy for less. We'll show you both side by side."]),
            ],
            "glance": ["Wood-grain look", "No staining", "Higher starting cost"],
        },
        "chain-link-fence": {
            "tagline": "Affordable, durable fencing for dog runs and side yards.",
            "meta": "Chain link fence installation in Riverview, Gibsonton and Progress Village.",
            "intro": ["Chain link is the most economical way to keep a dog in. Black vinyl-coated mesh looks much better than bare galvanized and blends into landscaping."],
            "sections": [("Association limits", ["Some Riverview subdivisions don't allow chain link where it can be seen from the street. On older lots without an association, it's a practical choice for back and side yards."])],
            "glance": ["Lowest cost", "Black coated option", "Check HOA rules first"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for front yards and driveway entrances.",
            "meta": "Ornamental steel fence and gate installation in Riverview and Apollo Beach.",
            "intro": ["Powder-coated ornamental steel is heavier than aluminum and gives a front yard or driveway a more substantial look, often paired with a matching gate."],
            "sections": [
                ("Steel or aluminum?", ["For most backyards and pools, aluminum does the job and won't rust. Steel makes sense where you want extra strength, like a driveway gate or a front entrance. Near salt air in Apollo Beach, we'll talk through finish care."]),
            ],
            "glance": ["Stronger than aluminum", "Powder-coated finish", "Matching gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "Full privacy, partial screening, open pickets or sleek horizontal boards: the looks Riverview owners ask about most, and when each one fits."},
    "styles": {
        "privacy-fence": {"desc": "Gap-free panels that close off the view from neighbors and the street.", "tagline": "Your backyard, to yourself.", "meta": "Privacy fence installation in Riverview and Boyette.", "intro": ["On Riverview's closer-set lots, a privacy fence is the single most common first fence. It gives a patio or pool some seclusion and keeps a dog's attention off the neighbor's yard."],
                          "sections": [("Side yards on close lots", ["Where houses sit near each other, we tie the fence into the house with a gate on one or both sides, and watch the drainage swale so water still flows where the builder intended."])], "glance": ["Vinyl, wood or composite", "Gates tied into the house"]},
        "semi-privacy-fence": {"desc": "Boards with small gaps for screening that still lets air through.", "tagline": "Screened, not sealed.", "meta": "Semi-privacy fence installation in Riverview.", "intro": ["Small gaps between boards soften the view instead of blocking it entirely, so the yard feels private without losing the breeze."],
                               "sections": [("When it's the better choice", ["Some owners prefer it on the back line of a pond lot, where full privacy would hide the water. It also reads as friendlier between close neighbors who get along."])], "glance": ["Airflow and some view", "Wood or vinyl"]},
        "horizontal-fence": {"desc": "Boards running sideways for a modern, linear look.", "tagline": "Modern lines for newer homes.", "meta": "Horizontal fence installation in Riverview.", "intro": ["Horizontal boards suit the contemporary elevations on many newer Riverview homes and look sharp around a patio or pool deck."],
                             "sections": [("Ask your HOA first", ["This is one of the styles associations most often restrict or require samples for. We'll check your guidelines and prepare a drawing for review before you commit."])], "glance": ["Contemporary look", "Approval check first"]},
        "picket-fence": {"desc": "Evenly spaced pickets for a front garden, walkway or small play area.", "tagline": "Friendly and open.", "meta": "Picket fence installation in Riverview and Gibsonton.", "intro": ["A picket fence marks the yard without closing it off. It's a common choice for front gardens, older homes and small play areas, in wood, vinyl or aluminum."], "sections": [], "glance": ["Wood, vinyl or aluminum", "Front-yard friendly"]},
        "split-rail-fence": {"desc": "Simple rails that mark a boundary while leaving the view open.", "tagline": "Outline the yard, keep the view.", "meta": "Split rail fence installation in Riverview, Boyette and Gibsonton.", "intro": ["Split rail outlines a larger lot or a riverfront yard without hiding the trees or water beyond it. It's more about marking a line than keeping anything in."],
                             "sections": [("Adding mesh for a dog", ["Rails on their own won't hold most dogs. Welded wire attached inside the rails turns it into a pet enclosure while it still looks open from the street."])], "glance": ["Open, rustic look", "Wire backing for pets"]},
    },

    "commercial_hub": {
        "title": "Commercial &amp; Community Fencing",
        "lead": "Fencing for associations, businesses and shared spaces across South Hillsborough.",
        "intro": "Beyond homes, we work with associations, property managers and local businesses around Riverview. That includes fencing around amenity pools and playgrounds, pond and common-area edges, perimeter runs along busy roads, storefront service areas and equipment lots. Proposals list each section and gate so a board or manager can review the scope, and we can phase work to fit a budget cycle. As new phases open across South Hillsborough, we also help managers match fence styles to what earlier sections of the community already have, so the neighborhood looks consistent from one end to the other.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Sturdy perimeters and wide gates for yards, lots and storage.", "tagline": "Secure perimeters for working sites.", "meta": "Commercial perimeter fencing in Riverview.", "intro": ["Chain link and steel perimeters with heavy-duty gates for contractor yards, storage lots and commercial sites."],
                               "sections": [("Planned around vehicles", ["Commercial sites near US 301 and the industrial areas toward the bay see trucks all day. We size gates for the largest vehicle on site and set heavier posts at every opening."])], "glance": ["Wide vehicle gates", "Heavier gate posts"]},
        "security-fencing": {"desc": "Taller fencing and controlled gates for restricted sites.", "tagline": "Keep access controlled.", "meta": "Security fencing in Riverview.", "intro": ["Steel and chain link security fencing with strong hardware for sites that need to limit who comes and goes."],
                             "sections": [("Security that still looks right", ["A business on a busy road needs a fence that keeps people out without looking like a prison yard. We balance hardware and height with a style suited to the frontage."])], "glance": ["Controlled entry", "Suited to the frontage"]},
        "hoa-fencing": {"desc": "Fencing for amenity areas, ponds and community boundaries.", "tagline": "Fencing for the whole community.", "meta": "HOA and community fencing in Riverview.", "intro": ["We quote and install fencing for association amenity pools, playgrounds, pond edges and perimeters, with proposals ready for board review."],
                        "sections": [("Growing communities", ["Riverview's master-planned communities keep adding phases, and boards often need fencing that matches what's already there. We break proposals into sections so a board can approve them together or over time."])], "glance": ["Board-ready proposals", "Matches existing phases"]},
        "dumpster-enclosures": {"desc": "Screened, gated enclosures around trash and recycling containers.", "tagline": "Out of sight, easy to service.", "meta": "Dumpster enclosures in Riverview.", "intro": ["We build enclosures that hide containers from customers and the road while giving collection trucks easy access."],
                                "sections": [("Gates that take the abuse", ["Enclosure gates get opened every pickup day. We use heavy hinges, drop rods and a frame that holds its shape, with a finish that matches the building."])], "glance": ["Heavy-duty gates", "Finish to match"]},
    },
    "other": {
        "fence-repair": {"tagline": "Fix what's broken before it gets worse.", "meta": "Fence repair in Riverview.", "intro": ["Leaning posts, sagging gates, broken boards and loose panels can usually be repaired, whoever built the fence."],
                         "sections": [("Common Riverview repairs", ["On builder-installed fences, we often see gates that drag because the posts were set shallow, and panels popped loose after a storm. We reset posts, rehang gates and replace damaged sections so the fence works again."])], "glance": ["Posts, gates, panels", "Any installer's fence"]},
        "fence-staining": {"tagline": "Protect a wood fence from Florida weather.", "meta": "Fence staining in Riverview.", "intro": ["Stain or sealer slows the graying, cracking and rot that sun and rain bring to wood fences."],
                           "sections": [("First stain on a new fence", ["New wood often needs time to dry before the first coat. We'll tell you when your fence is ready and which finish suits it, then how often to plan on recoating."])], "glance": ["Stain or sealer", "Timing advice for new wood"]},
        "artificial-grass": {"tagline": "Green ground where real grass won't grow.", "meta": "Artificial grass installation in Riverview.", "intro": ["Artificial turf solves bare patches in dog runs, shady side yards and high-traffic areas, with no mowing or watering."],
                             "sections": [("Inside a new dog yard", ["Paired with a new dog fence, turf keeps muddy paws out of the house. We plan drainage underneath so it stays clean and dries quickly."])], "glance": ["No mowing", "Built-in drainage"]},
        "diy-fence": {"tagline": "Support for homeowners who'd rather build it themselves.", "meta": "DIY fence help in Riverview.", "intro": ["Contractor-priced materials, augered post holes and paid layout visits for homeowners who want to do some or all of the work."],
                      "sections": [("Doing it right the first time", ["First-time DIYers most often struggle with layout and setting gate posts. We can handle just those parts, and remind you that the 811 locate and any association approval still come first."])], "glance": ["Contractor pricing", "Layout and gate posts"]},
        "retaining-walls": {"tagline": "Hold soil in place and control runoff.", "meta": "Retaining walls in Riverview.", "intro": ["A retaining wall holds soil where a yard changes level and directs water away, giving the fence above it stable ground."],
                            "sections": [("Near ponds and swales", ["On lots that slope toward a pond or drainage swale, erosion can undermine fence posts. A low wall can level the fence line and keep soil from washing away."])], "glance": ["Erosion control", "Stable fence base"]},
    },
    "towns": {
        # Pages with their own wording (build_towns.py): titles, intro, local cards and FAQs
        "pages": {
            "riverview": {
                'meta_title': 'Fence Company in Riverview, FL | Privacy, Dog &amp; Pool Fences',
                'meta_description': 'Riverview, FL fence company for privacy, dog and pool fences, gates and replacements. Clear steps and itemized written quotes. Call 813-669-4555.',
                'title': 'Fence Company in Riverview, FL',
                'lead': 'Privacy, dog and pool fences, gates and replacements for Riverview homes, explained step by step by 76 FENCE Tampa.',
                'photo': 'wood',
                'intro': ["Whether it's your first fence or you're replacing the one the builder put in, we'll walk the yard with you and explain what it takes. Then you get "
                 'an itemized quote to think over.',
                 'Tom &amp; Kate Donnelly own 76 FENCE Tampa, so the people explaining your Riverview quote are the ones accountable for the result.',
                 'Riverview is unincorporated Hillsborough County, with newer master-planned subdivisions as well as older streets and lots along the Alafia River. '
                 'We look up what your address needs, and if a permit applies, you submit it with our fence diagram. <a href="faq.html#fence-rules">See the local '
                 'fence rules</a>.'],
                'local': {'title': 'Common Riverview Fence Projects',
                 'cards': [('Dog Fences',
                            "Tell us your dog's size and whether it digs, jumps or squeezes through gaps. That decides the height, the picket spacing and what "
                            'happens at the bottom of the fence. See <a href="dog-fence.html">dog fences</a>.'),
                           ('Small Backyards',
                            'On a compact lot, gate swing and side-yard access matter as much as the fence. We wrote a guide to <a '
                            'href="fence-guides/small-backyard-fence.html">fencing a small backyard</a>.'),
                           ('Old Builder Fences',
                            "If yours is leaning or the pickets are splitting, we can price the removal and the new fence together. Here's <a "
                            'href="fence-guides/replacing-builder-fence.html">what to expect</a>.'),
                           ('Pond and River Lots',
                            'Open aluminum keeps the view and lets air through. Low ground near the water can affect where posts go, so we look at that on the '
                            'visit.')]},
                'faqs': [('What kind of dog fence works best in Riverview?',
                  "For most dogs, a solid privacy fence they can't see through is the calmest choice. For pond lots or HOAs that want open fencing, aluminum with "
                  'close pickets at the bottom works for many smaller dogs.'),
                 ('Do I need a permit for a fence in Riverview?',
                  'It can depend on the type of fence, where it goes and whether it encloses a pool. Hillsborough County sets the rules and they change, so we check '
                  'what your address needs. You submit any permit with the diagram we provide.'),
                 ('Does my HOA have to approve the fence first?',
                  'In most Riverview subdivisions, yes. Get the approval in writing before anything is installed. We prepare the drawing and product details for '
                  'your application.'),
                 ('Do I have to call 811?',
                  "Florida law calls for a locate request at least 2 full business days before digging, and it's free. On our jobs, we file the ticket. Private "
                  "lines, like sprinklers or pool wiring, aren't marked, so point those out to us.")],
            },
        },
        "title": "Fence Installation in {town}, FL",
        "lead": "Privacy, pool, dog and gate fencing for {town} homeowners, explained step by step by 76 FENCE Tampa.",
        "materials_eyebrow": "Options",
        "materials_title": "Good Fits for {town} Yards",
        "nearby_title": "Nearby Communities We Serve",
        "faq_title": "Questions From {town} Homeowners",
        "cta_title": "Plan Your {town} Fence",
        "cta_sub": "We'll walk the yard, explain each step and send an itemized quote.",
        "meta_title": "{town} Fence Company | Riverview Fences by 76 FENCE Tampa",
        "meta_description": "Fencing in {town}, FL: privacy, pool, dog and gate fences from 76 FENCE Tampa, with drawings for HOA and permit reviews. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", explained for {town} homeowners.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy that never needs paint",
            "wood-fence": "Wood privacy at a lower starting price",
            "aluminum-fence": "Aluminum for pools and pond views",
            "chain-link-fence": "Chain link for dog runs and side yards",
            "composite-fence": "Composite boards with a wood-grain look",
            "steel-wrought-iron-fence": "Ornamental steel for entrances",
        },
        "faq_picks": [0, 2, 3, 5],
        "notes": {
            "riverview": "Riverview is a large unincorporated community in south Hillsborough County, with the Alafia River flowing through its northern part. Much of it is newer master-planned subdivisions with associations, alongside older streets and riverfront lots that often have none.",
            "boyette": "Boyette is a community in the eastern part of Riverview, named for the Boyette family and once counted as its own census area before being folded into Riverview. Many homes here sit in planned subdivisions with association review.",
            "panther-trace": "Panther Trace is a planned community in Riverview with its own community development districts and association rules. Expect guidelines for fence style, color and placement, especially on pond lots.",
            "progress-village": "Progress Village is an unincorporated community just west of Riverview, with I-75 along its eastern edge. It mixes established homes with newer development, so some lots have an association and some don't.",
            "gibsonton": "Gibsonton is an unincorporated community between Riverview and Hillsborough Bay, with the Alafia River running through it and US 41 through its center. Lots range from older homes on larger parcels to newer subdivisions.",
            "apollo-beach": "Apollo Beach is an unincorporated community southwest of Riverview on Tampa Bay, known for its long network of canals. Waterfront lots often call for open aluminum fencing that keeps the view.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Riverview homes, planned around the pool build and the association.",
        intro=["A lot of Riverview families add a pool within a year or two of moving in, and the fence is the piece that lets the pool pass final inspection. If you've never done this before, timing is everything."],
        local=("Coordinating with your pool builder", [
            "Tell us your pool contractor's schedule early. Association approval for the fence can take a while, so send in the application while the pool is being dug. We'll give you the drawing for it, then install so the barrier is ready before final inspection. On pond and preserve lots, aluminum is the usual choice because it keeps the view and is often what associations want there. Riverview is unincorporated Hillsborough County; we look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="How to get a Riverview pool barrier ready for its inspection.",
        intro=["In Riverview, pool inspections fall under Hillsborough County, and the state barrier law sets the baseline. If it's your first pool, run through these checks a few days before the inspector arrives."],
        local=("Common misses in newer subdivisions", [
            "The most frequent problem is the house itself: sliding doors and back doors that open toward the pool need an approved safety feature. Next come gates that don't close and latch every time, and soil washed out under the fence after summer rain on lots that slope toward a pond.",
        ])),
    "fence-gates": dict(
        tagline="Gates for Riverview yards: mower-wide, pool-rated or double for the trailer.",
        intro=["First-time buyers often underestimate gates. Think about everything that has to get through: the mower, the trash cans, a pool service crew, maybe a boat or utility trailer."],
        local=("Planning gates on a subdivision lot", [
            "On close-set Riverview lots, side-yard gates usually tie into the house. We check how wide the side yard is, where the AC unit and pool equipment sit, and which side the trash cans live on, then place gates where you'll actually use them.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for Riverview's larger lots and waterfront homes.",
        intro=["In most subdivisions a driveway gate isn't allowed or practical, but on older lots, riverfront property and larger parcels around Riverview, it adds security and keeps pets off the road."],
        local=("Before you commit", [
            "Check association rules first if you have one. On busier roads like US 301 or Boyette Road, we set the gate back so you can pull fully off the road before it opens. We'll discuss power options for an opener and build the gate ready for one, even if you add it later.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for Riverview yards, from new puppies to big jumpers.",
        intro=["Plenty of Riverview families get a dog right after they get the house, and the fence follows soon after. The right fence depends on the dog, not just the yard."],
        local=("Pond lots and busy roads", [
            "Many Riverview lots back up to a retention pond or preserve, and wildlife on the other side can tempt any dog. Busy roads nearby make escapes dangerous. We size height to your dog, close low gaps with puppy picket or a tighter material, and add a buried wire strip for diggers.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Riverview families with small dogs.",
        intro=["Puppy picket aluminum adds short pickets between the regular ones near the ground, so small dogs and puppies can't squeeze through, while the fence still looks open."],
        local=("A good fit for pond lots", [
            "Because it stays see-through, puppy picket aluminum works well on Riverview lots that face a pond, preserve or common area, where associations often prefer open fencing. We check your guidelines first and make sure the gates get the same lower pickets.",
        ])),
    "fence-replacement": dict(
        tagline="Tearing out a worn-out fence and building the new one in Riverview.",
        intro=["Replacement is one of the most common fence jobs in Riverview. Whether it's an older wood fence that has rotted at the posts or a builder fence that has started to lean, we tear the old one down, haul it away and build the new fence in its place."],
        local=("Upgrading a builder fence", [
            "Replacement is a chance to change materials, add a gate or fix a layout that never worked. Most associations will want to review the change, so we prepare the drawing for your application. Tear-out and haul-away are listed separately on your quote.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm damage repair for Riverview fences.",
        intro=["After a storm, secure what keeps people and pets safe first: the pool barrier, then the dog fence, then everything else."],
        local=("Wind, water and fallen trees", [
            "In Riverview, storm damage often comes from wind against solid privacy panels and from trees or limbs falling across a fence line near ponds and preserves. Photograph everything before cleanup for your insurer, then call us to assess what can be repaired and what needs rebuilding.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Florida's barrier law", "Self-closing, self-latching gates", "Scheduled around the pool build", "HOA review started early", "Aluminum or vinyl"],
        sections=[
            ("What the state requires", [f"Florida's residential pool barrier law calls for a barrier at least 4 feet high measured from the outside, completely around the pool, with no gaps a small child could slip through and nothing to climb, set back from the water's edge ({LAW}). Gates have to open outward, away from the pool, and close and latch on their own, with the release out of a child's reach."]),
            ("Order of operations", ["Association approval comes first, our installation second, and the pool's final inspection last. Getting the fence application in while the pool shell is still being built is the simplest way to avoid waiting on it later."]),
            ("Choosing a material", ["On pond lots, aluminum is the usual pick because the water stays in view. Between close neighbors, vinyl adds screening. In both cases the outside face has to be free of footholds."]),
        ],
        faqs=[("Could the fence my builder installed double as the pool barrier?", "Occasionally. More often its gates have to be swapped for pool-rated ones and gaps closed. We'll look it over."),
              ("When should I call about a pool fence?", "The day your pool builder gives you a timeline."),
              ("Are there alternatives to a fence?", f"For new pools, Florida law lists other options such as covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Every gate shuts and latches", "Height measured outside", "Bottom rail tight to the ground", "Climbable items moved away", "Doors to the pool covered"],
        sections=[
            ("Where these checks come from", [f"Everything below traces back to Florida's pool barrier statute ({LAW}). The inspector also works from the building code, so think of this list as a dress rehearsal rather than a promise."]),
            ("The gate test", ["Push each gate partly open and release it. Then open it fully and release it again. If it doesn't swing back and catch the latch both times, fix that first. Also confirm it opens outward from the pool and the release sits high enough that a toddler can't reach it."]),
            ("Height and ground", ["Stand outside the barrier and measure at its lowest spot; it needs 4 feet. Then walk the bottom edge, especially on the pond side, looking for places rain has carried soil away."]),
            ("What's near the fence, and the house doors", [f"A pool heater, AC condenser, planter or stack of patio chairs against the barrier may be treated as a step. Any house door that leads to the pool also needs an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Will my builder fence pass?", "Not unless the gaps are closed, nothing climbable sits against it and the gates are pool-rated."),
              ("What do inspectors flag most?", "Gates that don't reliably swing shut and latch, and house doors without an approved safety feature."),
              ("Can you look at it before the inspector does?", "Yes. Book a visit and we'll go over the barrier with you.")]),
    "fence-gates": dict(
        glance=["Sized for mower and trash cans", "Metal-framed to resist sagging", "Pool-rated hardware", "Placed where you'll use them", "Single or double"],
        sections=[
            ("How wide?", ["A walk gate suits people and wheelbarrows. Go wider for a riding mower, and double for a trailer or vehicle. We measure what needs to pass through."]),
            ("Preventing sag", ["Wood and vinyl gates get an internal metal frame, and gate posts are heavier and set deeper than line posts."]),
            ("Latches and closers", ["Self-closing hinges and a reliable latch matter for pools and pets. Pool gates must also swing away from the water."]),
        ],
        faqs=[("Can you add a gate to my existing fence?", "Usually, yes."),
              ("Why does my builder gate drag?", "Often a shallow or undersized post, or a gate with no internal frame."),
              ("How many gates do I need?", "Most Riverview yards want one on each side of the house; we'll help you decide.")]),
    "driveway-gates": dict(
        glance=["Swinging or sliding", "Pull-off space on busy roads", "Wired or ready for an opener", "Power plan discussed up front", "Styled to match the fence"],
        sections=[
            ("Which kind fits your drive?", ["Swinging gates are simple but need a flat, unobstructed arc. A sliding gate suits a sloped drive, a short space behind the opening or a very wide span, provided there's room beside the drive for it to travel."]),
            ("Leave room off the pavement", ["Placing the gate a car length or more in from the road means you aren't stopped in traffic while it opens, which matters on Riverview's busier routes."]),
            ("Automating it", ["The opener is its own line on the quote: the operator, the safety sensors and the power supply. Any automated gate has to comply with the UL 325 safety standard."]),
        ],
        faqs=[("Can the opener come later?", "Yes, as long as we build the gate and posts with one in mind."),
              ("Will my HOA allow a driveway gate?", "Many subdivisions don't; we check first."),
              ("What if there's no power at the gate?", "Solar is frequently workable where trenching power isn't.")]),
    "dog-fence": dict(
        glance=["Height matched to the dog", "No squeeze-through gaps", "Buried wire for diggers", "Gates that close themselves", "Pond wildlife planned for"],
        sections=[
            ("How tall is tall enough?", ["Most small and medium dogs never test a standard-height fence. Athletic jumpers are a different story, so describe your dog's habits at the visit and we'll recommend a height."]),
            ("The bottom few inches", ["Small dogs look for gaps near the ground. Puppy picket tightens the bottom of aluminum fencing, and a strip of wire buried along the inside face stops a digger before it starts."]),
            ("The gate is the weak point", ["A fence is only as good as the gate someone forgets to close. Spring hinges pull it shut, and a latch your dog can't paw open keeps it that way."]),
        ],
        faqs=[("What works for a large breed?", "Usually a taller solid or privacy fence, sized to your particular dog."),
              ("Can I fence just part of the yard for the dog?", "Yes. A dedicated dog yard often costs less and works better."),
              ("Can a dig guard go on the fence I already have?", "Usually.")]),
    "puppy-picket-fence": dict(
        glance=["Extra pickets near the ground", "Still see-through", "Good for pond lots", "Gates get puppy pickets too", "Rust-free aluminum"],
        sections=[
            ("How it works", ["Puppy picket adds short pickets between the regular ones along the bottom of each panel. The top keeps standard spacing, and the bottom, where small dogs push through, gets much tighter."]),
            ("Which dogs it's for", ["It's designed for puppies and small breeds. Dogs that jump or climb need more height or a different fence."]),
            ("Gates and the ground", ["Gates need the same lower pickets and spring hinges. We keep the bottom rail close to grade, and a buried wire strip stops diggers."]),
        ],
        faqs=[("Will my HOA allow puppy picket?", "Most associations that allow open aluminum do; from the street it looks like standard aluminum. We confirm before ordering."),
              ("Can it be added to my existing aluminum fence?", "Sometimes. Send a photo and we'll take a look."),
              ("Does it cost more?", "Somewhat, because of the extra pickets. Your quote shows it.")]),
    "fence-replacement": dict(
        glance=["Tear-out included", "Fresh posts, set deeper", "Gates relocated if needed", "A chance to upgrade", "Haul-away on its own line"],
        sections=[
            ("Fix it or start over?", ["A cracked board or a single loose post is a repair. When a whole run leans, or panels keep blowing out every storm season, a new fence is usually the better spend."]),
            ("What happens, in order", ["We visit and quote, you submit our drawing for association review and any permit that applies, and then removal and the new installation usually happen on consecutive days."]),
            ("Upgrading while you're at it", ["Since the old fence is coming out anyway, this is the cheapest moment to go taller, change material or add a gate on the other side of the house, subject to your association's rules."]),
        ],
        faqs=[("Why is my builder fence leaning?", "Often shallow posts, soft soil or rot at ground level."),
              ("Will you keep the existing posts?", "Almost never. Fresh posts are the foundation of a fence that lasts."),
              ("How many days is the crew here?", "For an ordinary backyard, typically a day or two.")]),
    "hurricane-fence-repair": dict(
        glance=["Pictures first, cleanup second", "Pool barrier is the priority", "Stay clear of downed lines", "Section-by-section assessment", "Sturdier posts when rebuilding"],
        sections=[
            ("The first hours", ["If a power line is down anywhere near the fence, keep everyone back and call the utility. Before moving debris, take photos of each damaged run from a distance and up close. Keep the dog inside and the kids away from a pool that's lost its barrier."]),
            ("Mend or rebuild", ["Where posts are still upright and firm, new panels or boards and a rehung gate are often enough. A post that snapped, tipped or pulled out of the ground means rebuilding that stretch."]),
            ("Coming back stronger", ["A rebuild is a chance to go deeper with posts, step up to heavier ones at corners and gates, and consider a semi-privacy or open design along stretches that take the full force of the wind."]),
        ],
        faqs=[("Does homeowners insurance pay for it?", "That's between you and your policy, so ask your agent. We'll provide a written estimate to submit."),
              ("Is a permit needed to rebuild after a storm?", "It can be, depending on the address and the scope. We look up what your address needs, and if a permit applies, you submit it with the fence diagram we provide."),
              ("How quickly should I call?", "Right away, and let us know if a pool or a dog is depending on that fence.")]),
}

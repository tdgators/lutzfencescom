# -*- coding: utf-8 -*-
"""fishhawkfencing.com — its own look and its own words.

Voice: "finished to match the house." FishHawk Ranch is a large master-planned community in Lithia,
unincorporated southeast Hillsborough County, with architectural review, many pools, pond and
preserve lots and higher-end homes; around it, Lithia and Pinecrest still have larger rural
parcels and pasture. The angle is close-up craftsmanship: how a fence looks from three feet away
(post caps, gate hardware, a straight top line along a pond bank, color picked to sit with the
house and the neighbors), with drawings supplied for the association's review. Calm,
particular, a little proud of small details. Not Riverview's first-fence buyer's guide, not Wesley
Chapel's one-visit planner, not North Tampa's refined HOA tone, not Westchase's "designed to pass
review", not Starkey's kids-and-dogs warmth.

Permits: every listed place is unincorporated Hillsborough County. Keep it hedged: "we check the rules for your address and provide the fence diagram if you need to apply for a permit." No code numbers, heights or setbacks beyond the state
pool barrier law (Fla. Stat. 515.29 / 515.27). No FishHawk-specific fence rules are stated: no
official FishHawk fence guideline was found online (Dec 2026), only that associations review
exterior changes. No golf: no course was verified in FishHawk or Lithia. Never name manufacturers,
quote prices, or claim years, job counts or response times. Scheduling wording is the owner's.

Town locations checked Dec 2026:
- FishHawk Ranch: planned community of several villages on 3,000+ acres inside the FishHawk CDP;
  Alafia River on the north, Boyette Road on the south (Wikipedia "FishHawk, Florida").
- FishHawk Ranch West: later section with its own phases plats (Hillsborough County plat listings
  "FishHawk Ranch West Phase 1A ... Phase 6", Lithia 33547) and its own association (FishHawk Ranch
  West Homeowner's Association, Inc., named on the builder's HOA page).
- Starling at FishHawk: Hillsborough County plat listing "Starling at Fishhawk Phase 1B-2 1st
  Partial Replat"; Wikipedia's FishHawk article names Starling as an area of FishHawk Ranch.
- Fish Hawk Trails: named in Wikipedia's Lithia article as a community built by a different
  developer from FishHawk Ranch; listing sites say it is guard-gated (not used: unofficial).
- Lithia: unincorporated community in the eastern part of the FishHawk CDP, on the Alafia River,
  with Lithia Springs and Alderman's Ford regional parks (Wikipedia "Lithia, Florida").
- Pinecrest: unincorporated community at Lithia-Pinecrest Road (CR 640) and SR 39 in southeastern
  Hillsborough (Wikipedia "Pinecrest, Hillsborough County, Florida"; HCFL Pinecrest parks pages)."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Every place here is unincorporated Hillsborough County, so both town_permit lines say so.
TOWNS = [
    ("FishHawk Ranch", "fishhawk-ranch"), ("FishHawk Ranch West", "fishhawk-ranch-west"),
    ("Starling at FishHawk", "starling-at-fishhawk"), ("Fish Hawk Trails", "fish-hawk-trails"),
    ("Lithia", "lithia"), ("Pinecrest", "pinecrest"),
]

AREA_LIST = "FishHawk Ranch, FishHawk Ranch West, Starling at FishHawk, Fish Hawk Trails, Lithia, and Pinecrest"

LOCAL_SECTION = dict(
    eyebrow="Up Close",
    title="The Details You Notice From the Patio",
    intro="From the street, most new fences look fine. Sit on the lanai for a month and you start seeing the small things. These are the ones we sweat before anyone else has to.",
    cards=[
        ("A Top Line That Stays Level", "Yards here roll down toward ponds and swales. We step or rake each panel so the top reads as one clean line instead of a staircase of uneven jumps."),
        ("Caps, Hinges and Latches", "Hardware is what your hands touch every day. We pick hinges, latches and post caps that suit the style of the house, and we set them square and even across every gate."),
        ("Color That Belongs", "A fence sits next to stucco, trim, pavers and the neighbor's fence. We compare finishes against all of them before ordering, and match the color your association has approved."),
        ("Clean Edges at the Water", "On a pond or preserve lot, the back run is what everyone sees. We keep the bottom gap consistent, the posts plumb and the ends finished where the fence stops."),
    ],
)

COPY = dict(
    hero_lead="Fences for FishHawk and Lithia homes that look as finished up close as the house does, with the drawings your association asks for.",
    why_local=("Owners Who Look at the Details", "Tom &amp; Kate Donnelly own 76 FENCE Tampa. On FishHawk jobs they care about the parts most people only notice later: the hinges, the caps, the line along the water."),
    about_lead="FishHawk Fencing is how 76 FENCE Tampa serves FishHawk Ranch and Lithia. Tom &amp; Kate Donnelly own it.",
    about_story=[
        "FishHawk Fencing is the southeast Hillsborough name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
        "Homes here are built and kept with care, so we hold the fence to the same standard as the house it surrounds.",
    ],
    service_areas_meta=f"FishHawk Fencing by 76 FENCE Tampa builds privacy, pool, pond-lot and gate fencing for homes in {AREA_LIST}.",
    faq_lead="Answers for FishHawk and Lithia homeowners about association review, pond lots, pools, finishes and hardware.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "In {town}, a fence becomes part of how the house looks. {brand} plans the color, the caps and the gate hardware so the new fence looks like it was always meant to be there.",
        "{town} homeowners tend to notice workmanship. {brand} sets posts plumb, keeps the top line steady over uneven ground, and hangs gates that close quietly and square.",
        "Pool, pond view or a plain backyard, {brand} builds {town} fences to hold up to a close look, and puts together the association paperwork before work begins.",
        "Replacing a tired builder fence in {town}? {brand} pulls it out, rebuilds on fresh posts and finishes the new one to suit the house instead of the subdivision's first draft.",
    ],
    town_why=[
        "{brand} is owned by Tom &amp; Kate Donnelly, so the people who sign your {town} quote are the ones who check the finished fence.",
        "Each {town} installation is backed by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; the materials keep their own makers' coverage.",
        "{brand} serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and can send your {town} association a certificate of insurance if it asks.",
    ],
    town_permit=[
        "{town} is not inside any city, so Hillsborough County is the government that reviews fence work there, and the association usually reviews it before that. We check the rules for your address and provide the fence diagram if you need to apply for a permit.",
        "{town} lies in unincorporated Hillsborough County. Whether a permit applies can turn on the type of fence and what it surrounds, a pool in particular. We check the rules for your address and provide the fence diagram if you need to apply for a permit.",
    ],
)

THEME = dict(
    body_class="theme-coastal",
    fonts_href="https://fonts.googleapis.com/css2?family=Spectral:wght@600;700&family=Albert+Sans:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Spectral', Georgia, 'Times New Roman', serif",
        "--font-body": "'Albert Sans', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "600",
        "--head-spacing": "-.005em",
        "--accent": "#4d6b5c",
        "--accent-dark": "#1f2e27",
        "--eyebrow": "#9b6a3c",
        "--alt-bg": "#f4f1ea",
        "--hero-eyebrow": "#e3c9a0",
        "--hero-bg": "linear-gradient(135deg, #1f2e27 0%, #34493f 55%, #4d6b5c 100%)",
        "--btn-radius": "2px",
        "--section-pad": "78px",
    },
    hero="split",
    hero_image="hero/westchase-hero.webp",  # reused from westchase (AI scenery)
    hero_video="westchase-hero.mp4",
    home_sections=[
        ("styles", False), ("local", True), ("process", False), ("why", True), ("neighborhoods", False),
        ("warranty", True), ("reviews", False), ("budget", True), ("faq", False), ("areas", True),
    ],
    detail_layout="cards",
    town_sections=["intro", "materials", "nearby", "faq"],
)

LICENSED = "76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured, and we can send a certificate of insurance to your association."

CONTENT = {
    "labels": {"estimate": "Book a Design Visit", "glance": "The Short Version", "or_call": "or call us at", "read_more": "See the details &rarr;",
               "related_materials": "Materials Worth Comparing", "related_styles": "Looks That Pair Well",
               "related_commercial": "Association &amp; Business Fencing", "related_other": "More Ways We Can Help",
               "related_new": "Related Reading", "page_faq": "Questions We Hear in FishHawk",
               "modal_title": "Book a FishHawk Design Visit"},
    "trust": [
        ("Licensed &amp; Insured", "Serving communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties"),
        ("Finished Detail by Detail", "Caps, hinges, latches, top line"),
        ("76-Week Warranty", '<a href="warranty.html">On our installation work</a>'),
        ("Tom &amp; Kate Donnelly", "Owners of 76 FENCE Tampa"),
    ],
    "reviews": {"picks": ['elizabeth_c', 'kelsey', 'michael_g', 'bethany', 'mik', 'miguel'],
                "title": "FishHawk Fencing Reviews",
                "lead": "What customers of 76 FENCE Tampa, the company behind FishHawk Fencing, wrote on Google.",
                "intro": "76 FENCE Tampa keeps two Google Business Profiles, one for the Lutz office and one for Tampa, and both carry a 5.0 rating. Here are a handful; Google has every one.",
                "leave_title": "Did We Build Your Fence?",
                "leave_text": "A short Google review helps your neighbors in FishHawk and Lithia know what to expect from us. We read each one, and we appreciate it.",
                "cta_title": "Thinking About a Fence of Your Own?",
                "cta_sub": "Book a free design visit and we'll follow up with an itemized written quote.",
                "meta_title": "Reviews | FishHawk Fencing by 76 FENCE Tampa",
                "meta": "Read Google reviews of 76 FENCE Tampa, which runs FishHawk Fencing, and leave one about your own fence."},
    "financing": {"title": "Fence Financing in FishHawk &amp; Lithia",
                  "lead": "Spread the cost of a well-built fence with Wisetack monthly payments.",
                  "intro": "A fence often lands in the same year as a pool, a paver patio or new landscaping. If you'd rather pay for it over time, ask about Wisetack financing at your design visit and set the offer beside your itemized quote before deciding anything. Financing is subject to credit approval.",
                  "cta_title": "Ask About Payments at Your Visit",
                  "cta_sub": "Let us know you're interested and the Wisetack details will come with your quote.",
                  "meta_title": "FishHawk Fence Financing with Wisetack | FishHawk Fencing",
                  "meta": "Finance a FishHawk or Lithia fence over time with Wisetack, subject to credit approval. Ask during your free design visit."},
    "care": {"title": "Keeping a FishHawk Fence Looking New",
             "lead": "Small habits that keep the color even, the gates true and the pond-side run tidy.",
             "intro": "A fence that was finished with care deserves a little attention in return. Most of it takes minutes, a few times a year.",
             "local": {"title": "Irrigation, Pond Banks &amp; Pool Decks", "paragraphs": [
                 "Sprinkler spray that lands on the same panels night after night leaves mineral spotting on vinyl and darkens wood unevenly. Turn the heads away from the fence line and wipe off any spots before they set in.",
                 "Along a pond or preserve, check the bottom edge after summer storms for soil that has washed away, and trim back vines before they climb into the pickets. Near the pool, rinse chlorinated splash off aluminum and test that every gate still swings shut and latches."]},
             "cta_title": "Gate Dragging or Post Leaning?",
             "cta_sub": "We repair fences across FishHawk and Lithia, whoever installed them.",
             "meta_title": "Fence Care for FishHawk Homes | FishHawk Fencing",
             "meta": "Simple care for vinyl, wood and aluminum fences in FishHawk and Lithia: sprinkler spotting, pond-bank washouts and pool gates."},
    "footer_about": f"FishHawk Fencing (fishhawkfencing.com) is the FishHawk Ranch and Lithia website of 76 FENCE Tampa, part of the national 76 FENCE network. We design and install fences in {AREA_LIST}.",
    "cta": {"title": "Let's Look at Your Yard Together", "sub": "We'll walk the fence line with you, talk through finishes and hardware, and send an itemized written quote."},
    "warranty_box": {
        "eyebrow": "Behind the Work",
        "title": "Our Installation, Covered for 76 Weeks",
        "text": "Coverage under our {name} from {issuer} begins the day we finish and runs {approx}, a total of {weeks} weeks. If a problem traces back to how we installed {context}, such as a post that shifts or a gate that no longer meets its latch, we come back and make it right at no charge. Panels, posts and hardware keep the separate warranty their manufacturer provides.",
    },
    "hoa_guide": {
        "title": "Association Approval for a FishHawk Fence",
        "lead": "How fence review tends to work in FishHawk Ranch and nearby communities, and how to submit a clean application.",
        "intro": "Most FishHawk homes belong to an association, and its architectural review approves a fence before it goes in. Building first and asking later can mean changing or removing a finished fence. Here's what usually gets looked at and how we prepare the request.",
        "local": {
            "title": "What We See in FishHawk Reviews",
            "paragraphs": [
                "FishHawk Ranch is made up of several villages, and some neighborhoods also have their own association, so more than one set of rules can apply to a single lot. Ask your management company for the current fence standards that cover your address, and we'll work from that copy rather than an old one.",
                "Reviewers pay the closest attention where a fence faces a pond, preserve, trail or street. Our packet includes a marked survey, a drawing showing style, color and height, and product details, so the committee sees exactly what will stand there and where it ends.",
            ],
        },
        "cta_title": "Want Us to Prepare the Drawing?",
        "cta_sub": "We'll give you the drawing and product details for your application and set your install date once the approval is in hand.",
        "meta_title": "FishHawk HOA Fence Approval | FishHawk Fencing",
        "meta": "How FishHawk Ranch and Lithia homeowners get association approval for a fence: current standards, pond lots and a complete application.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "FishHawk Fencing | Fence Company in FishHawk Ranch &amp; Lithia, FL — 76 FENCE Tampa",
        "meta_description": "Privacy, pool, pond-lot aluminum and gate fencing for FishHawk Ranch, Starling and Lithia, finished to suit the house. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "FishHawk Fencing · 76 FENCE Tampa",
            "h1": "A Fence Finished to Match the House",
            "lead": "Clean lines along the pond, hardware that suits the home, color that sits right beside the stucco. We build FishHawk and Lithia fences to look good up close, and give you the drawings for association review.",
            "cta": "Book a Design Visit",
            "badges": ["Detail-Driven Installs", "ARC Packets Handled",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Run by Its Owners"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why FishHawk Hires Us",
            "title": "Careful Work You Can See",
            "intro": "FishHawk Fencing is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed and Insured", LICENSED),
                ("Finish Before Speed", "We'd rather re-set a post than leave it a hair off. Gates are hung to close on their own weight, and every cap and latch sits at the same height."),
                ("Quotes in Plain Lines", "Footage, each gate, hardware upgrades and removal of any old fence appear as separate lines, so nothing is folded into one vague total."),
                ("76-Week Workmanship Warranty", "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> stands behind the installation; each maker warrants its own materials."),
                ("Drawings for Your Review", "We prepare the drawing and product details for your association application, and for a county permit if you need one. We check the rules for your address and provide the fence diagram if you need to apply for a permit."),
                ("Wisetack Financing", "Prefer to pay monthly? Ask about <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "Southeast Hillsborough",
            "title": "Where We Work Around FishHawk",
            "intro": "From the villages of FishHawk Ranch out to the larger parcels of Lithia and Pinecrest. Choose a community to see what fencing there tends to involve.",
            "more": "Community notes &rarr;",
        },
        "process": {
            "eyebrow": "From Sketch to Last Latch",
            "title": "How a FishHawk Fence Comes Together",
            "intro": "Good-looking fences are mostly decided before the first hole is dug. This is the sequence we use.",
            "steps": [
                ("1. Walk and Measure", "We walk the line with you, note grade changes, pond banks and gate traffic, and talk through style, color and hardware."),
                ("2. Drawing and Review", "We prepare a drawing and product details for your association's architectural review, ready for you to submit."),
                ("3. Permit, Locate, Date", "Once approved, we check the county side and request the 811 locate. You get an install date in writing; if weather moves it, we call you and give you as much notice as we can."),
                ("4. Build and Inspect", "The crew builds it, then we go over the fence with you: plumb posts, level tops, gates that swing and latch every time."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "What Works on FishHawk Lots",
            "intro": "Screening from the next yard, a barrier around the pool, an open view over the water. Each one calls for a different material.",
            "more": "Learn more &rarr;",
        },
        "styles": {
            "eyebrow": "Choose the Look",
            "title": "Styles That Suit FishHawk Homes",
            "intro": "Start with how you want the yard to feel from the lanai. We'll match a style to the house and your association's standards.",
            "more": "View this style &rarr;",
        },
        "reviews": {
            "eyebrow": "On Google",
            "title": "Customers of 76 FENCE Tampa Say",
            "intro": "Selected reviews from our Lutz and Tampa Google profiles, each rated 5.0.",
        },
        "budget": {
            "eyebrow": "Cost Drivers",
            "title": "What Changes a FishHawk Quote",
            "intro": "Equal footage doesn't mean equal cost. On FishHawk lots, these three choices move the number most.",
            "button": "Read the Pricing Guide",
            "cards": [
                ("Grade and Footage", "Slopes toward a pond take stepped or raked panels and more careful layout. Length still matters most, and height adds to each foot."),
                ("Gates and Hardware Grade", "Every gate brings heavier posts and hardware. Pool-rated latches, decorative hinges and wide double gates each add their own line."),
                ("What Comes Out First", "Replacing a builder fence means removal and haul-away. We list it separately so you can see what the new fence alone costs."),
            ],
        },
        "pricing": {
            "eyebrow": "Costs",
            "title": "Typical Ranges for FishHawk Yards",
            "intro": "These ranges describe a common backyard here. Your written quote, built from your footage, gates and finish, is the real figure.",
            "button": "Full Pricing Guide",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "What FishHawk Homeowners Pick",
            "intro": "The materials we install most around FishHawk and Lithia. Choose one to see where it fits best.",
            "button": "All Fence Types",
            "tiles": [
                ("Aluminum", "aluminum", "aluminum-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"),
                ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"),
                ("Wood Privacy", "wood", "wood-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Design Visit",
            "title": "Walk the Line With Us",
            "intro": "Tell us about the house and the yard. We'll come out, talk through materials and details, and send an itemized quote.",
            "points": ["Finishes compared on site", "ARC packet prepared", "811 locate requested for you", "Itemized quote, no pressure"],
        },
        "commercial": {
            "eyebrow": "Associations &amp; Businesses",
            "title": "Fencing for Common Areas and Commercial Sites",
            "intro": "Beyond homes, we fence amenity pools, pond edges, trailheads and business properties across southeast Hillsborough.",
        },
        "diy": {
            "eyebrow": "Do It Yourself",
            "title": "Building Part of It Yourself?",
            "intro": "Some owners like to do the work. We can take on the steps that decide how the finished fence looks.",
            "tiles": [
                ("Materials Through Us", "Order panels, posts, caps and hardware at our pricing and install on your own time."),
                ("Post Holes Augered", "We drill the holes on your marked line; you set the posts and hang the panels."),
                ("Layout Visit", "A paid visit where we set the line, plan the grade steps and write your parts list."),
            ],
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "FishHawk Ranch, Lithia, Pinecrest &amp; Nearby",
            "intro": "We work throughout FishHawk Ranch and the unincorporated Lithia area of southeast Hillsborough County.",
        },
        "faq": {"eyebrow": "FAQ", "title": "Questions From FishHawk Homeowners"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About FishHawk Fencing",
        "lead": "Fences built to suit the home around FishHawk Ranch and Lithia. Owned and run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Who We Are",
        "story_title": "We Notice the Small Stuff",
        "story": [
            f"FishHawk Fencing is the local name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network. We design, install and repair fences in {AREA_LIST}.",
            "Homes around FishHawk are looked after with real care: trimmed landscaping, painted trim, pavers that line up. A fence that is a little crooked or a shade off stands out in that setting. So we spend our attention on the parts that decide how a fence looks after the crew drives away, from the height of each cap to the gap under the last panel by the pond.",
            "Belonging to the national 76 FENCE network gives us tested installation methods, training and dependable material supply. Owning the business locally means the two people who quoted your fence are the same two people you call if anything about it ever bothers you.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom came to fencing from finance and banking, where he worked in IT for more than twenty years and rose to principal engineer, leading teams spread across the globe. Systems that move money don't forgive small mistakes, and that habit carried over. On a FishHawk job he's the one checking that the gate gap matches on both sides and the posts sit on a true line before anyone calls it done.",
        "kate": "Kate worked for more than twenty years as an intelligence analyst for the federal government and holds a master's degree. Analysts are trained to spot the detail everyone else walked past, which turns out to be a useful skill in fencing. She reviews each design and association packet before it goes out, keeps track of approvals and permits, and makes sure customers hear from us at every stage.",
        "cta_title": "Want to Talk Through Your Fence?",
        "cta_sub": "Book a free design visit. There's no obligation.",
        "meta": "FishHawk Fencing is 76 FENCE Tampa, owned by Tom and Kate Donnelly, building carefully finished fences in FishHawk Ranch, Starling, Lithia and Pinecrest.",
    },
    "areas": {
        "title": "FishHawk Service Area",
        "lead": f"Privacy, pool, pond-lot and gate fencing for homes in {AREA_LIST}.",
        "h2": "Communities We Cover",
        "intro": "Pick a community for notes on what a fence there usually involves. If yours is close by but not listed, give us a call and we'll tell you if we cover it.",
    },
    "contact": {
        "title": "Book a Free Design Visit",
        "lead": "Tell us about the house and what the fence should do. We'll set a time to walk the yard together.",
        "side_html": "<div class=\"divider\"></div><h3>Helpful to Have</h3><p>Your survey, your association or management company's name, and a few photos of the yard and the house exterior. Mention a pool, a pond behind the lot, or anything buried along the fence line.</p><h3>Thinking About Looks?</h3><p>Bring photos of fences you like, or point out one in the neighborhood. We'll talk color, caps and hardware on site.</p>",
    },
    "faq": {
        "title": "FishHawk Fencing FAQ",
        "lead": "Association review, pond lots, pools, finishes, hardware, permits and cost, answered for FishHawk and Lithia homeowners.",
        "cta_title": "Have a Question We Didn't Cover?",
        "cta_sub": "Call or book a visit. We're glad to talk it through.",
    },
    "faqs": [
        ("Does my FishHawk association have to approve the fence?",
         "Yes. Its architectural review signs off on a fence before installation, and a neighborhood association may add rules of its own. We draw the plan and gather the product sheets, you submit them, and we book the crew once you have the approval letter."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and is licensed and insured. If your association wants a certificate of insurance, we'll send one."),
        ("Do I need a permit for a fence in FishHawk or Lithia?",
         "Neither has a city government; Hillsborough County handles fence permitting for both. It can matter what kind of fence you're building and whether it surrounds a pool. We check the rules for your address and provide the fence diagram if you need to apply for a permit."),
        ("How do you handle a yard that slopes toward a pond?",
         "We either step the panels down the grade or rake them to follow it, depending on the material and the look you want. The aim is a top line that reads cleanly from the house and a bottom gap that stays consistent."),
        ("Can the fence color match my house or my neighbor's fence?",
         "We bring samples and compare them against your trim, stucco and any fence next door. The final choice has to be one your association allows, and we note it in the details you submit."),
        ("Who handles the utility locate?",
         "We do. Under Florida's Chapter 556, a free 811 request has to go in at least 2 full business days ahead of digging, and we submit it for every job. The locators only mark public lines, so show us your sprinkler runs and any wiring to pool equipment."),
        ("When will my fence be installed?",
         "After the association approves it and any permit is in hand. You get an install date in writing; if weather moves it, we call you and give you as much notice as we can."),
        ("What's the right fence around a pool?",
         "If the view matters, aluminum. If the neighbors are close, vinyl. Whichever you pick, state law requires self-closing, self-latching gates on a pool barrier, and ours meet that requirement."),
        ("Can you replace the fence the builder put in?",
         "Yes. Many FishHawk owners trade a builder fence for something taller, sturdier or better finished. Your association will likely review the change, and removal shows on the quote as its own line."),
        ("Do you fence acreage in Lithia and Pinecrest?",
         "Yes. Larger parcels often call for open styles like split rail or wire-backed rail along a long boundary, with a wide gate for equipment. We walk the property and quote by section."),
        ("What does the warranty cover?",
         "If something goes wrong because of our installation, the <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> has you covered. The products themselves carry their makers' warranties."),
        ("Can I finance my fence?",
         "Wisetack offers monthly payment plans; bring it up at the design visit and see <a href=\"financing.html\">our financing page</a>. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types for FishHawk Homes",
        "lead": "Materials for village backyards, pond lots, pools and Lithia acreage.",
        "meta": "Aluminum, vinyl, composite, wood, split rail, steel and more: fence types 76 FENCE Tampa installs in FishHawk Ranch, Lithia and Pinecrest.",
        "label": "{cat} &middot; FishHawk",
        "intro_html": "<p class=\"hub-intro\">Around FishHawk, aluminum dominates pond and pool lots because it keeps the view, while vinyl and composite give privacy between neighbors. Out toward Lithia and Pinecrest, split rail and wire-backed fencing cover longer boundaries. Pick a type for the specifics.</p>",
        "tiles": [("Aluminum", "aluminum", "aluminum-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Wood", "wood", "wood-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "Fence Costs in FishHawk &amp; Lithia",
        "lead": "Typical ranges for a FishHawk backyard, and the finish choices that move a quote up or down.",
        "intro_html": "<p style=\"max-width:760px\">The table reflects a common FishHawk backyard. What you'll pay depends on footage, height, grade, gate count, hardware and whether an old fence has to come out, and each of those gets its own line on your written quote.</p>",
        "factors": [
            ("Grade Along the Line", "A yard that drops toward a pond needs stepped or raked panels and more layout time than a flat one."),
            ("Gate Count and Hardware", "Each gate adds posts and hardware. Pool-rated latches, decorative hinges and double gates each cost more than a basic walk gate."),
            ("Removing the Old Fence", "Taking out and hauling away a builder fence is priced as a separate line."),
        ],
        "cta_title": "See Your Own Figure",
        "cta_sub": "We'll measure the line and send an itemized quote that shows every choice.",
        "meta": "Typical fence costs in FishHawk Ranch and Lithia, FL by material, plus how grade, gates and hardware affect a quote.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "How each material looks up close, what it asks of you over time, and where it fits in FishHawk.",
        "intro": ["Choosing a material here usually comes down to three things: what your association allows, how much of the view you want to keep, and how the finish will sit next to the house. Here's how each option measures up."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Clean, even privacy that holds its color without paint.",
            "meta": "Vinyl privacy fence installation in FishHawk Ranch, Starling and Lithia.",
            "intro": ["Vinyl gives a smooth, uniform face that suits stucco homes and never needs painting. The difference between a good vinyl fence and a plain one is in the details: matched post caps, tight rail joints and a top line that doesn't wander."],
            "sections": [
                ("Choosing the shade", ["White, tan and other tones can look very different against your trim in full sun. We compare samples on site and confirm the color your association permits before ordering."]),
                ("Finishing touches", ["Decorative caps, a lattice or picket topper, and gates framed in metal so they hang straight for years. Small choices, but they decide how the fence looks from the patio."]),
            ],
            "glance": ["No painting ever", "Caps matched to the style", "Color checked against the house", "Metal-framed gates"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-free fencing for pools, ponds and preserve views.",
            "meta": "Aluminum fence installation in FishHawk Ranch, FishHawk Ranch West and Starling.",
            "intro": ["Aluminum is the usual answer behind FishHawk pond and preserve lots and around pools, because it marks the line without hiding the view. A powder-coated finish holds up to sun and sprinklers without rusting."],
            "sections": [
                ("Along the water", ["A pond bank is rarely flat. We rack or step the sections so the top rail runs cleanly, keep the gap at the bottom steady and finish the ends neatly where the fence stops."]),
                ("Pools and small dogs", ["For a pool barrier we use self-closing, self-latching gates built to Florida's pool law. Add <a href=\"puppy-picket-fence.html\">puppy picket</a> sections if a small dog needs to stay in."]),
            ],
            "glance": ["Keeps the pond view", "Won't rust", "Pool-rated gates", "Follows sloped banks"],
        },
        "wood-fence": {
            "tagline": "Warm, natural privacy, where your association allows it.",
            "meta": "Wood privacy fence installation in Lithia and Pinecrest.",
            "intro": ["Wood has a warmth no other material quite matches, and it usually costs less up front. In return it asks for stain or sealer every few years to stay even in color."],
            "sections": [("Where it fits best", ["Some associations limit wood, so check your standards first. On Lithia and Pinecrest properties without an association, a well-built board fence on sturdy posts remains a handsome, practical choice."])],
            "glance": ["Natural warmth", "Lower starting cost", "Needs periodic stain"],
        },
        "composite-fence": {
            "tagline": "A wood-grain look with far less upkeep.",
            "meta": "Composite fence installation in FishHawk Ranch and Starling.",
            "intro": ["Composite gives you the texture of boards with no staining and no rot. It costs more at the start than vinyl or wood, and it's often picked by owners who want the fence to look at home beside a paver patio or outdoor kitchen."],
            "sections": [
                ("Matching the hardscape", ["Composite comes in several grain tones. We hold samples up against your pavers, trim and doors so the fence reads as part of the yard's design rather than an add-on."]),
            ],
            "glance": ["Real wood-grain texture", "No staining", "Higher starting cost"],
        },
        "chain-link-fence": {
            "tagline": "Practical fencing for back runs, dog areas and acreage.",
            "meta": "Chain link fence installation in Lithia and Pinecrest.",
            "intro": ["Chain link is the economical way to enclose a working part of a property. Black vinyl-coated mesh and posts disappear into landscaping far better than bare galvanized."],
            "sections": [("Where it's allowed", ["Inside FishHawk's villages, associations often restrict chain link where it can be seen. On larger Lithia and Pinecrest parcels, it's a sensible choice for dog runs, garden areas and back boundaries."])],
            "glance": ["Lowest cost per foot", "Black coating blends in", "Confirm HOA rules"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for entries and driveway gates.",
            "meta": "Ornamental steel fence and gate installation in FishHawk and Lithia.",
            "intro": ["Powder-coated ornamental steel is heavier and more substantial than aluminum, which makes it a strong choice for a front entry or a driveway gate that should feel solid."],
            "sections": [
                ("Steel or aluminum?", ["Around pools and in most backyards, aluminum does the work without any chance of rust. Steel earns its place where strength and presence matter, like a wide drive gate on a Lithia property."]),
            ],
            "glance": ["Heavier than aluminum", "Powder-coated", "Matching gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "Full screening, filtered views, open pickets, modern horizontals and simple rails: the looks FishHawk homeowners ask about, and where each one works."},
    "styles": {
        "privacy-fence": {"desc": "Full-height, gap-free screening between you and the next lot.", "tagline": "Quiet, screened outdoor space.", "meta": "Privacy fence installation in FishHawk Ranch and Lithia.", "intro": ["Between neighbors, a privacy fence turns a backyard into an outdoor room. It's the common choice for side yards and for pool areas that face another house."],
                          "sections": [("Where privacy meets the view", ["On pond lots, many owners run privacy along the sides and switch to open aluminum across the back. We plan the transition post so the change in style looks intentional."])], "glance": ["Vinyl, wood or composite", "Clean transitions to open styles"]},
        "semi-privacy-fence": {"desc": "Narrow gaps that soften the view and let air move.", "tagline": "Filtered, not closed off.", "meta": "Semi-privacy fence installation in FishHawk Ranch.", "intro": ["Narrow gaps between boards soften what's beyond the fence without walling it out, so the yard feels private and still gets air."],
                               "sections": [("A softer edge", ["It suits a lanai that faces a neighbor at an angle, or a run where full privacy would feel heavy. Gap spacing is a design choice, and we keep it uniform from end to end."])], "glance": ["Light and airflow", "Even gap spacing"]},
        "horizontal-fence": {"desc": "Long horizontal boards for a contemporary backyard.", "tagline": "A modern edge for the backyard.", "meta": "Horizontal fence installation in FishHawk Ranch and Starling.", "intro": ["Horizontal boards bring a clean, contemporary look that pairs well with updated exteriors, pool decks and outdoor kitchens."],
                             "sections": [("Precision matters here", ["Horizontal lines show every flaw, so board spacing and level have to be exact. Associations often want a drawing or sample for this style, and we prepare both."])], "glance": ["Contemporary look", "Drawing for review"]},
        "picket-fence": {"desc": "Traditional pickets for a front garden or walkway.", "tagline": "Welcoming, open and tidy.", "meta": "Picket fence installation in FishHawk Ranch and Lithia.", "intro": ["A picket fence outlines a garden or walkway without closing it off, and comes in wood, vinyl or aluminum to suit the home."], "sections": [], "glance": ["Wood, vinyl or aluminum", "Front-garden friendly"]},
        "split-rail-fence": {"desc": "Two or three rails for long, open property lines.", "tagline": "Frame the property, keep the view.", "meta": "Split rail fence installation in Lithia and Pinecrest.", "intro": ["Split rail outlines a larger property without hiding the trees and pasture beyond it, which is why it shows up on Lithia and Pinecrest acreage."],
                             "sections": [("Holding animals in", ["Rails alone won't stop most dogs. Welded wire mounted on the inside face turns the fence into a pet or garden enclosure while it still looks open from the road."])], "glance": ["Open, rustic look", "Wire backing available"]},
    },

    "commercial_hub": {
        "title": "Commercial &amp; Community Fencing",
        "lead": "Fencing for associations, common areas and businesses around FishHawk and Lithia.",
        "intro": "Not every job is a backyard. Boards, community managers and shop owners in southeast Hillsborough call on us for fencing around clubhouse pools and tot lots, along pond and preserve edges, at trail crossings, beside main roads and behind retail buildings. Every proposal is split into numbered sections and gates, so whoever signs off can approve the whole thing or stage it across budget years. Because FishHawk's look depends on consistency, we pay close attention to matching new runs to the color, style and hardware already in place nearby.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Heavy perimeter fencing and truck-width gates for working properties.", "tagline": "Strong perimeters for working properties.", "meta": "Commercial perimeter fencing in Lithia.", "intro": ["Chain link and steel perimeters with heavy gates for contractor yards, storage areas and working properties."],
                               "sections": [("Sized for the traffic", ["We measure the largest truck or trailer that has to pass, set the gate width from that and put heavier posts at every opening."])], "glance": ["Wide vehicle gates", "Heavy gate posts"]},
        "security-fencing": {"desc": "Tall fencing with locking gates where access has to be limited.", "tagline": "Control who comes in.", "meta": "Security fencing in FishHawk and Lithia.", "intro": ["Steel and chain link security fencing with solid hardware for properties that need to limit access."],
                             "sections": [("Secure without looking harsh", ["Near homes and shops, a security fence still has to look presentable. We choose height, hardware and finish so it protects the site and fits the surroundings."])], "glance": ["Controlled entry", "Presentable finish"]},
        "hoa-fencing": {"desc": "Matched fencing for pools, pond banks and shared community land.", "tagline": "Consistent fencing across a community.", "meta": "HOA and community fencing in FishHawk Ranch.", "intro": ["We quote and build fencing for association pools, playgrounds, pond edges and perimeters, with proposals laid out for board review."],
                        "sections": [("Keeping it consistent", ["In a community with several villages, new fencing should look like it belongs with what's already there. We match color, style and hardware, and divide proposals into sections a board can approve together or one at a time."])], "glance": ["Board-ready proposals", "Matches existing runs"]},
        "dumpster-enclosures": {"desc": "Gated screens that hide dumpsters and recycling bins from view.", "tagline": "Hidden from view, easy to service.", "meta": "Dumpster enclosures in FishHawk and Lithia.", "intro": ["We build enclosures that keep containers out of sight of customers and the street while leaving easy access for collection trucks."],
                                "sections": [("Gates built for pickup day", ["Enclosure gates are opened hard and often. We use heavy hinges, drop rods and a rigid frame, finished to match the building."])], "glance": ["Heavy-duty gates", "Finished to match"]},
    },
    "other": {
        "fence-repair": {"tagline": "Put it right before small problems spread.", "meta": "Fence repair in FishHawk and Lithia.", "intro": ["Leaning posts, sagging gates, cracked boards and loose panels can usually be repaired, no matter who installed the fence."],
                         "sections": [("Typical FishHawk fixes", ["We often see builder gates that have dropped out of line, posts loosened by soft ground near a pond, and panels pushed out by storms. We reset, rehang and replace so the fence works and looks right again."])], "glance": ["Posts, gates and panels", "Any installer's fence"]},
        "fence-staining": {"tagline": "Even color and protection for wood fences.", "meta": "Fence staining in FishHawk and Lithia.", "intro": ["Stain or sealer slows the graying, checking and rot that Florida sun and rain bring to wood."],
                           "sections": [("An even finish", ["Blotchy stain draws the eye as much as a crooked post. We prep the boards so the color goes on evenly, and tell you when new wood is dry enough for its first coat."])], "glance": ["Stain or sealer", "Even, consistent color"]},
        "artificial-grass": {"tagline": "Tidy green ground where grass struggles.", "meta": "Artificial grass installation in FishHawk.", "intro": ["Artificial turf fixes worn dog paths, shaded side yards and busy play areas, with no mowing or watering."],
                             "sections": [("Next to the fence line", ["Turf looks its best when the edge along the fence is clean. We plan drainage beneath it and finish the border neatly against the bottom rail."])], "glance": ["No mowing", "Drains underneath"]},
        "diy-fence": {"tagline": "Help for homeowners building their own fence.", "meta": "DIY fence help in FishHawk and Lithia.", "intro": ["If you enjoy building things, you can take on as much of the fence as you like. We sell materials at our cost structure, drill post holes, or come out for a paid visit to lay out the line."],
                      "sections": [("Where DIY fences go wrong", ["A wavy top line and a gate that drags almost always start with the layout and the gate posts. Hire us for only those steps if you like. Before any digging, the 811 ticket and your association's sign-off still have to be in place."])], "glance": ["Materials at our pricing", "Help with the tricky parts"]},
        "retaining-walls": {"tagline": "Hold soil and manage runoff.", "meta": "Retaining walls in FishHawk and Lithia.", "intro": ["A retaining wall holds soil where the yard changes level and steers water away, giving the fence above it firm footing."],
                            "sections": [("On lots that fall toward water", ["Where a yard drops toward a pond or swale, erosion can undercut fence posts. A low wall can level the line and keep the bank from washing out."])], "glance": ["Erosion control", "Firm footing for posts"]},
    },
    "towns": {
        "title": "Fence Installation in {town}, FL",
        "lead": "Privacy, pool, pond-lot and gate fencing for {town} homes, finished with care by 76 FENCE Tampa.",
        "materials_eyebrow": "Materials",
        "materials_title": "What Suits {town} Homes",
        "nearby_title": "Other Communities Near {town}",
        "faq_title": "{town} Fence Questions",
        "cta_title": "Plan a Fence for Your {town} Home",
        "cta_sub": "We'll walk the line, talk through finishes and send an itemized quote.",
        "meta_title": "{town} Fence Company | FishHawk Fencing by 76 FENCE Tampa",
        "meta_description": "Fencing in {town}, FL: privacy, pool, pond-lot and gate fences from 76 FENCE Tampa, with drawings for association and permit reviews. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", finished for {town} homes.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy with matched caps",
            "wood-fence": "Wood privacy with natural warmth",
            "aluminum-fence": "Aluminum for pools and pond banks",
            "chain-link-fence": "Chain link for runs and acreage",
            "composite-fence": "Composite with a wood-grain face",
            "steel-wrought-iron-fence": "Ornamental steel for entries",
        },
        "faq_picks": [0, 2, 3, 6],
        "notes": {
            "fishhawk-ranch": "FishHawk Ranch is a large planned community of several villages in Lithia, bordered by the Alafia River to the north and Boyette Road to the south. Its homes sit under association architectural review, and many lots back onto ponds, preserves or trails.",
            "fishhawk-ranch-west": "FishHawk Ranch West is a later section of the FishHawk master plan, built in phases with its own homeowners association. Fence plans here go through that association's review.",
            "starling-at-fishhawk": "Starling at FishHawk is one of the FishHawk Ranch neighborhoods, platted with Hillsborough County in phases. Expect architectural review and plenty of pond and conservation edges where open aluminum is the usual fit.",
            "fish-hawk-trails": "Fish Hawk Trails is a separate Lithia neighborhood, developed apart from the FishHawk Ranch master plan and governed by its own association. Check its standards before choosing a style.",
            "lithia": "Lithia is the older unincorporated community along the Alafia River in the eastern part of the FishHawk area, near Lithia Springs and Alderman's Ford regional parks. Properties range from subdivisions to larger rural parcels.",
            "pinecrest": "Pinecrest is an unincorporated community in southeastern Hillsborough County, where Lithia-Pinecrest Road meets State Road 39. Larger parcels here often call for long boundary runs and wide gates.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers in FishHawk that pass inspection and look like part of the design.",
        intro=["Around FishHawk a pool is usually the centerpiece of the backyard, so its fence should look deliberate rather than tacked on. It also has to satisfy the inspector before the pool is finished."],
        local=("Fitting the barrier into the yard", [
            "We talk with you about the pool builder's timeline early, since the association has to approve the fence before it goes in. On pond and preserve lots, aluminum keeps the water in view; along a side yard, vinyl can screen the pool from the neighbors. We line up posts with the deck and landscaping so the barrier looks planned. FishHawk is unincorporated Hillsborough County, and we check the rules for your address and provide the fence diagram if you need to apply for a permit.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="Getting a FishHawk pool barrier ready for its inspection.",
        intro=["Pool inspections in FishHawk and Lithia fall under Hillsborough County, with the state barrier law as the baseline. A short walk-around a few days before the visit catches most problems."],
        local=("What trips up FishHawk barriers", [
            "Doors from the house to the pool area are the most common miss, since each needs an approved safety feature. After that come gates that don't fully close and latch, and soil washed out under the fence on lots that slope toward a pond. Landscaping boulders or planters placed against the barrier can also count as something to climb.",
        ])),
    "fence-gates": dict(
        tagline="Gates for FishHawk homes: pool-rated, mower-wide, or a matched double.",
        intro=["A gate is the part of a fence people touch every day, so it's where craftsmanship shows first. It has to swing freely, close softly and line up with the panels beside it."],
        local=("Gates that look and work right", [
            "On FishHawk lots we often place gates beside the house, by the pool equipment, and at the back toward a pond or trail. We size each one for what passes through, use hinges and latches that suit the home, and frame wood and vinyl gates in metal so they stay square.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for Lithia and Pinecrest properties.",
        intro=["Inside FishHawk's villages a driveway gate is rarely allowed, but on Lithia and Pinecrest acreage it adds security, keeps animals in and gives the entrance a finished look."],
        local=("Planning the entrance", [
            "If an association covers the property, we check its rules first. On rural roads we set the gate back far enough that you can pull completely off the pavement while it opens. We'll talk through powering an opener and build the posts and frame for one even if it comes later.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for FishHawk yards that look as good as they work.",
        intro=["A dog fence doesn't have to look like a kennel. The right height and a tight bottom edge can be built into a fence that still suits the house."],
        local=("Ponds, preserves and wildlife", [
            "Many FishHawk lots face a pond or preserve, and the wildlife beyond is a constant temptation for a dog. We match height to your dog, close low gaps with puppy picket or a tighter style, and add buried wire for diggers, keeping the finish consistent with the rest of the fence.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for FishHawk homes with small dogs.",
        intro=["A small dog can slip through ordinary aluminum spacing. Puppy picket panels fill the lower part of each section with extra half-height pickets, so the fence stays open to the eye but closed to a determined terrier."],
        local=("Ideal for water views", [
            "On a FishHawk lot with water or preserve behind it, puppy picket keeps the view you paid for. We confirm your association's standards before ordering, and we order the gates with the same dense lower section so the pattern doesn't break at the opening.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing a builder or worn fence in FishHawk.",
        intro=["Plenty of FishHawk homes still have the fence the builder installed. Over time owners want something better finished, sturdier or taller, or the old one starts to lean and fade."],
        local=("Upgrading the original", [
            "A replacement is the time to fix what always bothered you: a gate in the wrong place, a color that never matched, a line that wandered along the pond. Your association will likely review the change, so we prepare the drawing for your application. Removal and haul-away appear separately on your quote.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm damage repair for FishHawk and Lithia fences.",
        intro=["When the wind dies down, fix things in order of risk. A pool with no barrier comes first, a yard that can't hold the dog comes second, and appearance can wait a few days."],
        local=("Wind, soft ground and fallen limbs", [
            "Around FishHawk, storm damage usually comes from wind loading solid panels, soggy ground near ponds loosening posts, and limbs dropping from preserve trees. Take pictures for your insurance company before anything gets moved, then have us look at each section and tell you which parts are worth saving.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Meets Florida's barrier law", "Self-closing, self-latching gates", "Timed with the pool build", "ARC review started early", "Aluminum or vinyl"],
        sections=[
            ("The state's requirements", [f"Florida's residential pool barrier law calls for a barrier at least 4 feet tall measured on the outside, running all the way around the pool, without openings a young child could pass through or footholds to climb, and set back from the water ({LAW}). Gates must swing outward, away from the pool, close and latch by themselves, and keep the release beyond a child's reach."]),
            ("Sequence", ["The association approves the fence, we install it, and then the pool gets its final inspection. Submitting the fence application while the pool is still under construction keeps the fence from holding up the finish."]),
            ("Looks and material", ["Aluminum keeps a pond or preserve in view. Vinyl screens the pool from a neighbor. We line the posts up with the deck edge and landscaping, and keep the outside face free of anything climbable."]),
        ],
        faqs=[("Can my builder fence serve as the pool barrier?", "Sometimes, but usually its gates need replacing with pool-rated ones and gaps need closing. We'll check it."),
              ("When should I call about a pool fence?", "As soon as your pool builder gives you a schedule."),
              ("Are there options besides a fence?", f"For new pools, Florida law also lists covers, alarms and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gates shut and latch", "Height taken from outside", "No gap under the bottom rail", "Nothing climbable nearby", "House doors addressed"],
        sections=[
            ("Where the checklist comes from", [f"These checks are based on Florida's pool barrier statute ({LAW}). The inspector also applies the building code, so treat this as a practice run rather than a guarantee."]),
            ("Test each gate", ["Open it partway and let go, then open it all the way and let go. It should swing shut and latch both times. Make sure it opens outward from the pool and the release is high enough to stay out of a toddler's reach."]),
            ("Height and grade", ["Measure from the outside at the lowest point; it needs 4 feet. Then walk the bottom of the fence, paying attention to the pond side, where rain can carry soil away."]),
            ("Nearby objects and doors", [f"Pool equipment, an AC unit, planters or stacked chairs close to the barrier can be treated as climbable. Any house door leading to the pool also needs an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Will a builder fence pass?", "Only if the gaps are closed, nothing climbable sits beside it and the gates are pool-rated."),
              ("What gets flagged most often?", "Gates that don't reliably close and latch, and house doors without an approved safety feature."),
              ("Can you check it before the inspection?", "Yes. Book a visit and we'll go over the barrier with you.")]),
    "fence-gates": dict(
        glance=["Sized for what passes through", "Metal frames against sag", "Hardware that suits the home", "Pool-rated where needed", "Lined up with the panels"],
        sections=[
            ("Width", ["A walk gate handles people and wheelbarrows. A riding mower needs more, and a trailer or vehicle needs a double gate. We measure what actually has to fit."]),
            ("Staying square", ["Wood and vinyl gates get an internal metal frame, and gate posts are heavier and set deeper than line posts, so the gate doesn't drop out of line."]),
            ("Hinges, latches and closers", ["Self-closing hinges and a dependable latch matter around pools and pets. We choose hardware that matches the style of the house and set it at a consistent height."]),
        ],
        faqs=[("Can you add a gate to my current fence?", "In most cases, yes."),
              ("Why has my gate started to sag?", "Usually an undersized or shallow post, or no internal frame."),
              ("Can the hardware match my house?", "Yes. We'll show you finishes at the visit.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Set back from the road", "Ready for an opener", "Power options discussed", "Matched to the fence"],
        sections=[
            ("Swing or slide?", ["A swing gate is simple but needs a clear, fairly level arc to open. A sliding gate fits a sloped drive or a wide opening, as long as there's space beside the drive for it to roll."]),
            ("Room off the road", ["Setting the gate back a car length or more lets you pull completely off the pavement before it opens, which matters on rural roads with fast traffic."]),
            ("Automation", ["An opener is quoted on its own line: the operator, safety sensors and the power supply. Automated gates must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can I add the opener later?", "Yes, if the gate and posts are built for one from the start."),
              ("Will my association allow it?", "Most FishHawk villages don't; we check before quoting."),
              ("No power at the gate?", "Solar is often a workable option.")]),
    "dog-fence": dict(
        glance=["Height suited to the dog", "Tight bottom edge", "Buried wire for diggers", "Gates that close themselves", "Finish matched to the house"],
        sections=[
            ("Choosing a height", ["Most small and medium dogs won't challenge a standard-height fence. Jumpers and climbers are another matter, so tell us how your dog behaves and we'll suggest a height."]),
            ("Closing the bottom", ["Small dogs look for gaps at ground level. Puppy picket closes the lower spacing on aluminum, and a strip of wire buried on the inside face stops digging before it starts."]),
            ("Gates are the weak spot", ["Most escapes happen through a gate left open. Spring hinges pull it shut, and a latch a dog can't nose open keeps it closed."]),
        ],
        faqs=[("What about a big dog?", "Usually a taller solid or privacy fence, sized to the dog."),
              ("Can I fence just part of the yard?", "Yes. A dedicated dog area often costs less and works better."),
              ("Can you add dig protection to an existing fence?", "Usually, yes.")]),
    "puppy-picket-fence": dict(
        glance=["Denser lower pickets", "Open view preserved", "Made for water-view lots", "Gates ordered to match", "Powder-coated, won't rust"],
        sections=[
            ("What makes it different", ["Each panel carries a second set of shorter pickets in its lower portion. Up top, the spacing is the same as any aluminum fence; down low, where a little dog pushes its head, the openings are roughly halved."]),
            ("The right dog for it", ["It's meant for puppies and compact breeds that squeeze rather than leap. A dog that clears fences or scales them needs more height or a solid style instead."]),
            ("Gates and the ground line", ["Spring hinges keep each gate from being left ajar, and we hold the bottom rail tight to the soil. If your dog digs, a wire apron below grade finishes the job."]),
        ],
        faqs=[("Does the association usually allow it?", "Where open aluminum is permitted, it's generally accepted, because from the street the lower pickets are hard to spot. We check your standards before ordering."),
              ("Could my current aluminum fence be converted?", "Depends on the panels you have. A couple of photos let us give you an answer."),
              ("Does it change the price?", "Slightly, because there is more material in each panel. It's shown on its own line.")]),
    "fence-replacement": dict(
        glance=["Old fence removed", "New posts, set deeper", "Gates moved if needed", "Better finish and hardware", "Haul-away listed separately"],
        sections=[
            ("Repair or replace?", ["A cracked board or one loose post is a repair. When a whole section leans, or the color and style never suited the house, replacing it is usually the better investment."]),
            ("What happens, step by step", ["We visit and quote, you submit our drawing for association review and any permit that applies, and then removal and installation usually happen on back-to-back days. You get an install date in writing; if weather moves it, we call you and give you as much notice as we can."]),
            ("Upgrading at the same time", ["With the old fence coming out anyway, it's the ideal moment to change material, go taller, add a gate or pick better hardware, within your association's rules."]),
        ],
        faqs=[("Why does my builder fence lean?", "Often shallow posts, soft soil or rot at the ground line."),
              ("Will you reuse the old posts?", "Almost never. New posts are what make a fence last."),
              ("How long is the crew on site?", "For a typical backyard, usually a day or two.")]),
    "hurricane-fence-repair": dict(
        glance=["Document the damage first", "Restore the pool barrier", "Avoid any downed wire", "Each run judged on its own", "Heavier posts when rebuilt"],
        sections=[
            ("The first day", ["Stay well back from any downed wire tangled in the fence and report it to the power company. Shoot wide and close-up photos of every broken stretch before the cleanup starts. Until the barrier is back, keep the dog indoors and the kids off the pool deck."]),
            ("Fix it or start the section over", ["If the posts are still firm in the ground, swapping damaged panels and re-hanging the gate usually does it. Once a post has cracked, tipped or lifted out, that run gets rebuilt from new posts."]),
            ("Stronger the second time", ["When we rebuild, we can sink the posts further, upsize the corner and gate posts, and suggest a more open style for the exposed side of the yard where solid panels act like a sail."]),
        ],
        faqs=[("Will insurance pay for the damage?", "Only your policy and agent can answer that. We provide an itemized written estimate you can send in."),
              ("Does rebuilding need a permit?", "Sometimes, depending on the property and how much is rebuilt. We check the rules for your address and provide the fence diagram if you need to apply for a permit."),
              ("When should I call you?", "As soon as it's safe to look, and sooner still if the pool is open or the dog has no secure yard.")]),
}

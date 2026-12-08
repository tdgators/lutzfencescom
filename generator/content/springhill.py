# -*- coding: utf-8 -*-
"""springhillfences.com — its own look and its own words.

Voice: warm, neighborly, plain-spoken. Audience: Spring Hill homeowners on established single-family
streets (many retirees), Timber Pines (gated 55+ with its own association), deed-restricted
neighborhoods, sandy soil, pools and pets. Mostly replacing older wood and chain link.
Permits: unincorporated Hernando County (Spring Hill and its neighborhoods); Hudson is Pasco County.
Keep every claim factual; licensing/insurance wording must match sites.py. Territory FL42.

Town locations checked Dec 2026: Spring Hill and Timber Pines are Hernando County CDPs (Wikipedia /
Census); Timber Pines Community Association publishes Rules and Regulations with an Architectural
Review section (timberpines.com); Sterling Hill, Pristine Place and Seven Hills are Spring Hill
subdivisions off Mariner Blvd (county property/listing records); Hudson is a Pasco County CDP.
Hernando County's fence permit rules changed in 2024 (Ord. 2024-07, per third-party summary) and the
county's own pages disagree, so permit wording stays hedged: "we check for your address"."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

TOWNS = [
    ("Spring Hill", "spring-hill"), ("Timber Pines", "timber-pines"), ("Sterling Hill", "sterling-hill"),
    ("Pristine Place", "pristine-place"), ("Seven Hills", "seven-hills"), ("Hudson", "hudson"),
]

LOCAL_SECTION = dict(
    eyebrow="Spring Hill, Up Close",
    title="What We Run Into on Spring Hill Lots",
    intro="Most homes here sit on established streets with a fence that's been up a long time. A few things come up again and again.",
    cards=[
        ("The Old Fence Comes Out First", "Weathered wood and rusty chain link get taken down and hauled off as part of the job, so you aren't left with a pile in the side yard."),
        ("Sandy Ground", "Loose, sandy soil lets shallow posts lean. We set posts deep and firm so the new fence stays plumb through the rainy season."),
        ("Pools &amp; Screen Cages", "Plenty of backyards here have a pool. We build barriers with gates that close and latch on their own, and fit the fence neatly around the cage."),
        ("Neighborhood Rules", "Deed restrictions are more common here than active HOAs, and Timber Pines has its own review. We help you check what applies before you pick a style."),
    ],
)

COPY = dict(
    hero_lead="Fence replacement and new fencing for Spring Hill homeowners — a fair written price, a careful crew, and the old fence hauled away.",
    why_local=("Owner-Run, Neighborly Service", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly, and Spring Hill homeowners deal with them directly."),
    about_lead="Spring Hill Fences is the Spring Hill team of 76 FENCE Tampa, owned and run by Tom &amp; Kate Donnelly.",
    about_story=[
        "Spring Hill Fences is part of 76 FENCE Tampa, the locally owned 76 FENCE location run by Tom &amp; Kate Donnelly.",
        "We build and replace fences for Spring Hill homeowners and the neighborhoods around them.",
    ],
    service_areas_meta="Spring Hill Fences by 76 FENCE Tampa serves Spring Hill, Timber Pines, Sterling Hill, Pristine Place, Seven Hills, and Hudson.",
    faq_lead="Straight answers for Spring Hill homeowners about replacing a fence, pools, pets, and neighborhood rules.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "If the fence around your {town} home has seen better days, {brand} can take it down, haul it away, and put up one that's built to last — with a written price before any work starts.",
        "{brand} builds fences for {town} neighbors who want a straight answer and a tidy job: we measure, quote it in writing, show up on the day we said, and leave the yard clean.",
        "Whether it's a backyard for the dog, a barrier around the pool, or a privacy fence along a busy side street, {brand} helps {town} homeowners pick something that suits the house and the budget.",
        "Lots of {town} homes still have the fence that went up with the house. When it's time for a new one, {brand} makes the switch simple, from the first visit to the final walk-around.",
    ],
    town_why=[
        "{brand} is run by its owners, Tom &amp; Kate Donnelly, so {town} homeowners always know who is responsible for the work and who to call.",
        "Each {town} fence comes with our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>, and the materials keep their own manufacturer's warranty.",
        "We're licensed in Hillsborough, Pasco, and Hernando counties and fully insured, and we look into the permit and neighborhood rules for your {town} address before we write the quote.",
    ],
    town_permit=[
        "{town} is in unincorporated Hernando County, so any permit or zoning review for a fence goes through the county. What's required can depend on the height, the zoning, and whether there's a pool, so we check your address and take care of it.",
        "Many {town} homes have deed restrictions or an association with its own fence rules, and a pool means the gate has to close and latch on its own. We go over both with you before anything is ordered.",
        "The Hernando–Pasco county line runs just south of Spring Hill, and each county handles fence rules its own way. We confirm which one covers your {town} address and follow its process.",
    ],
)

THEME = dict(
    body_class="theme-coastal",
    fonts_href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Karla:wght@400;500;700&display=swap",
    vars={
        "--font-head": "'Fraunces', Georgia, 'Times New Roman', serif",
        "--font-body": "'Karla', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "700",
        "--accent": "#b4532a",
        "--accent-dark": "#3e2a20",
        "--eyebrow": "#b4532a",
        "--alt-bg": "#fbf5ee",
        "--hero-eyebrow": "#ffd2b8",
        "--hero-bg": "linear-gradient(125deg, #3e2a20 0%, #8a3f22 100%)",
        "--btn-radius": "8px",
        "--section-pad": "80px",
    },
    hero="split",
    hero_image="hero/carrollwood-hero.webp",  # reused from carrollwood (AI scenery)
    hero_video="carrollwood-hero.mp4",
    home_sections=[
        ("why", False), ("local", True), ("process", False), ("services", True), ("neighborhoods", False),
        ("reviews", True), ("budget", False), ("warranty", True), ("faq", False), ("areas", True),
    ],
    detail_layout="longform",
    town_sections=["intro", "materials", "nearby", "faq"],
)

LICENSED = "Licensed in Hillsborough, Pasco, and Hernando counties and fully insured with general liability and workers' compensation coverage."

CONTENT = {
    "labels": {"estimate": "Ask for a Free Quote", "glance": "The Short Version", "or_call": "or give us a call at", "read_more": "Read on &rarr;",
               "related_materials": "Other Materials Worth a Look", "related_styles": "Other Styles Neighbors Pick",
               "related_commercial": "Other Business Fencing", "related_other": "Other Things We Help With",
               "related_new": "You May Also Want to Read", "page_faq": "Questions We Hear",
               "modal_title": "Tell Us About Your Fence"},
    "trust": [
        ("Licensed &amp; Insured", "Hillsborough, Pasco &amp; Hernando counties"),
        ("76-Week Warranty", '<a href="warranty.html">On our workmanship</a>'),
        ("Written Quotes", "Free, with no pressure"),
        ("Run by the Owners", "Tom &amp; Kate Donnelly"),
    ],
    "hoa_guide": {
        "title": "Deed Restrictions, HOAs &amp; Your Spring Hill Fence",
        "lead": "How to find out which rules cover your Spring Hill lot, and what to gather before a fence goes up.",
        "intro": "Before you choose a fence, it helps to know who, if anyone, has a say in it. In Spring Hill that could be an active association, a set of recorded deed restrictions, the county, or some mix of the three. Here's how to sort it out.",
        "local": {
            "title": "How It Usually Works in Spring Hill",
            "paragraphs": [
                "A lot of Spring Hill subdivisions don't have a busy HOA, but they do have deed restrictions recorded with the original plat. Those can still say something about fence height, material, or how close to the street a fence can sit, so dig out your closing paperwork or ask your title company for a copy.",
                "Gated neighborhoods are different. Timber Pines has its own community association, and its published rules include an architectural review section, so fence plans go to the association before work starts. Sterling Hill and Pristine Place have their own community standards too. We'll put together the drawing and product details a review usually asks for.",
            ],
        },
        "cta_title": "Not Sure Which Rules Apply to You?",
        "cta_sub": "Ask for a free quote, and we'll help you check your neighborhood's rules before you choose a design.",
        "meta_title": "Fence Rules, Deed Restrictions &amp; HOA Approval in Spring Hill | Spring Hill Fences",
        "meta": "How Spring Hill homeowners can check deed restrictions, HOA or association review, and county rules before installing a fence. From 76 FENCE Tampa.",
    },
    "reviews": {"picks": ['mike_w', 'delores', 'elizabeth_c', 'mark_i', 'margarita', 'mik'],
                "title": "What Our Customers Say",
                "lead": "Real 5-star Google reviews from homeowners who hired 76 FENCE Tampa.",
                "intro": "We'd rather you hear it from our customers than from us. These come straight from Google, where both our Lutz and Tampa offices hold a 5.0-star rating.",
                "leave_title": "Did We Build Your Fence?",
                "leave_text": "A quick Google review helps your Spring Hill neighbors find a fence company they can count on. We read every one.",
                "cta_title": "Ready for a Fence You Won't Have to Think About?",
                "cta_sub": "Ask for a free written quote — no pressure, no obligation.",
                "meta_title": "Customer Reviews | Spring Hill Fences by 76 FENCE Tampa",
                "meta": "Read 5-star Google reviews of 76 FENCE Tampa, the team behind Spring Hill Fences, and leave a review of your own."},
    "financing": {"title": "Paying for Your New Fence Over Time", "lead": "Monthly payment options for Spring Hill homeowners.",
                  "intro": "Replacing a whole backyard fence is a real expense, and it doesn't have to come out of savings all at once. Ask about Wisetack financing when we come out to measure, and you can see your options before you decide. Financing is subject to credit approval.",
                  "cta_title": "Ask About Financing With Your Free Quote",
                  "cta_sub": "Mention that you'd like to pay over time, and we'll include the details.",
                  "meta_title": "Fence Financing in Spring Hill with Wisetack | Spring Hill Fences",
                  "meta": "Spread the cost of a new fence in Spring Hill with Wisetack financing, subject to credit approval. Ask when you request your free quote."},
    "care": {"title": "Keeping Your Spring Hill Fence in Good Shape",
             "lead": "Simple upkeep that keeps a fence straight, clean, and working.",
             "intro": "A good fence doesn't ask for much, but a few minutes a season goes a long way in Florida weather. Here's what we suggest to our own customers.",
             "local": {"title": "Sand, Sprinklers &amp; Pool Gates", "paragraphs": [
                 "Sandy soil can wash out around post bases after heavy summer storms. Walk the fence line after a big rain and fill any low spots before they let a post start to lean.",
                 "Sprinklers that hit a wood fence every day keep it wet and wear it out early. Turn the heads away from the fence if you can, and test that your pool gate still swings shut and latches by itself each month."]},
             "cta_title": "Fence Leaning or Gate Dragging?",
             "cta_sub": "We repair posts, panels, and gates on most fence types, even ones we didn't build.",
             "meta_title": "Fence Care Tips for Spring Hill Homes | Spring Hill Fences",
             "meta": "Easy upkeep for vinyl, aluminum, wood, and chain link fences in Spring Hill: cleaning, sandy-soil post checks, pool gate tests, and when to call for a repair."},
    "footer_about": "Spring Hill Fences (springhillfences.com) is the Spring Hill website of 76 FENCE Tampa, part of the national 76 FENCE network. We replace and install fences for homeowners in Spring Hill, Timber Pines, Sterling Hill, Pristine Place, Seven Hills, and Hudson.",
    "cta": {"title": "Ready When You Are, Neighbor", "sub": "Ask for a free, written quote for your Spring Hill home. We'll stop by, take measurements, and talk it over with you."},
    "warranty_box": {
        "eyebrow": "We Stand Behind It",
        "title": "76 Weeks of Workmanship Coverage",
        "text": "Our {issuer} {name} covers the work we did on {context}. If a post we set shifts, a gate we hung starts to drag, or something else we installed isn't right within {weeks} weeks ({approx}) of your installation date, call us and we'll come back and fix it free. The materials carry their own manufacturer's warranty.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Spring Hill Fences | Fence Replacement &amp; Installation in Spring Hill, FL — 76 FENCE Tampa",
        "meta_description": "Fence replacement and new fences for Spring Hill, Timber Pines, Sterling Hill, and nearby neighborhoods. Old fence removal, pool and pet fencing. Licensed and insured. Free quotes — 813-669-4555.",
        "hero": {
            "eyebrow": "Spring Hill Fences · 76 FENCE Tampa",
            "h1": "A Good Fence, an Honest Price, and a Tidy Job",
            "lead": "We replace worn-out fences and build new ones for Spring Hill homeowners — with a written quote up front and a clean yard when we leave.",
            "cta": "Ask for a Free Quote",
            "badges": ["Old Fence Removal", "Pool &amp; Pet Fencing",
                       '<a href="warranty.html" style="color:inherit">76-Week Warranty</a>', "Run by the Owners"],
        },
        "local": LOCAL_SECTION,
        "services": {
            "eyebrow": "Fence Materials",
            "title": "Which Fence Is Right for Your Home?",
            "intro": "Each material has its strengths. Here's the plain version of what each one is good at around Spring Hill.",
            "more": "Read about it &rarr;",
        },
        "process": {
            "eyebrow": "What to Expect",
            "title": "Four Simple Steps",
            "intro": "No sales pitch, no surprises. Here's how a fence job goes with us.",
            "steps": [
                ("We Come Out", "We visit your home, look at the old fence, measure, and listen to what you want the new one to do."),
                ("You Get It in Writing", "A clear written quote that lists the material, height, gates, and removal of the old fence."),
                ("We Handle the Rules", "We check county requirements and any deed restrictions or association review, and take care of the paperwork."),
                ("Install &amp; Clean Up", "Our crew puts up the fence, hauls away the old one and the debris, and walks the finished job with you."),
            ],
        },
        "why": {
            "eyebrow": "Why Neighbors Call Us",
            "title": "The Kind of Fence Company You'd Recommend",
            "intro": "Spring Hill Fences is part of 76 FENCE Tampa, owned and run by Tom &amp; Kate Donnelly. We keep things simple: fair prices, good work, and doing what we said we'd do.",
            "items": [
                ("Licensed &amp; Insured", LICENSED),
                ("A Price You Can Read", "Your quote is written out line by line, so you know what you're paying for before you agree to anything."),
                ("76-Week Workmanship Warranty", "Every install is covered by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>, plus the manufacturer's warranty on materials."),
                ("Old Fence Hauled Away", "Taking down and removing your old fence can be part of the same job, so the switch happens in one visit."),
                ("Rules Checked for You", "Hernando County, Pasco County, deed restrictions, or association review — we find out what applies to your address."),
                ("Financing Available", "Pay over time with <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "styles": {
            "eyebrow": "Fence Styles",
            "title": "Styles You'll See Around Spring Hill",
            "intro": "Start with the look you like; we'll suggest the material that fits your yard and your budget.",
            "more": "About this style &rarr;",
        },
        "neighborhoods": {
            "eyebrow": "Where We Work",
            "title": "Spring Hill and the Neighborhoods Around It",
            "intro": "Every neighborhood has its own habits and rules. Pick yours to see what we keep in mind there.",
            "more": "Local details &rarr;",
        },
        "reviews": {
            "eyebrow": "Customer Reviews",
            "title": "In Our Customers' Own Words",
            "intro": "A few of the 5-star Google reviews left for our Lutz and Tampa offices.",
        },
        "budget": {
            "eyebrow": "Planning the Cost",
            "title": "What Shapes the Price of a Fence",
            "intro": "Three things account for most of the cost. Knowing them makes the quote easy to understand.",
            "button": "See Typical Prices",
            "cards": [
                ("The Material", "Chain link and wood cost the least to put in. Vinyl and aluminum cost more at first, but they skip the painting and staining later."),
                ("How Much Fence", "Total length is the biggest factor. A side-yard section costs far less than fencing the whole backyard."),
                ("Gates &amp; Removal", "Each gate adds to the price, and so does taking out and hauling off the old fence."),
            ],
        },
        "pricing": {
            "eyebrow": "Typical Costs",
            "title": "A Rough Idea Before We Visit",
            "intro": "These ranges give you a starting point for a Spring Hill backyard. Your written quote will reflect the actual length, material, gates, and old-fence removal on your property.",
            "button": "See the Full Price Guide",
        },
        "gallery": {
            "eyebrow": "Fence Ideas",
            "title": "The Fences Spring Hill Homeowners Ask About",
            "intro": "A look at the fence types we put in most. Tap one to read more about it.",
            "button": "See Every Fence Type",
            "tiles": [
                ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum Around the Pool", "aluminum", "aluminum-fence.html"),
                ("Wood Privacy", "wood", "wood-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"),
                ("Picket", "picket", "picket-fence.html"), ("Semi-Privacy", "vinyl", "semi-privacy-fence.html"),
                ("Composite", "composite", "composite-fence.html"), ("Fence Repair", "wood", "fence-repair.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Quote",
            "title": "Let's Take a Look at Your Yard",
            "intro": "Tell us a little about the fence you have now and what you'd like instead. We'll come by, measure, and send a written quote.",
            "points": ["Old fence looked at and measured", "Gate spots and pool needs noted", "Neighborhood rules checked", "Written quote, no obligation"],
        },
        "commercial": {
            "eyebrow": "For Businesses",
            "title": "Fencing for Spring Hill Businesses &amp; Communities",
            "intro": "Shops, offices, churches, and community associations call us for perimeter fencing, gates, and dumpster screening.",
        },
        "diy": {
            "eyebrow": "Doing It Yourself",
            "title": "Handy and Want to Build It Yourself?",
            "intro": "If you'd rather do part of the work, we can still help with materials, holes, or a plan.",
            "tiles": [
                ("Materials Only", "Pick up fence materials at contractor pricing and build at your own pace."),
                ("Post Holes Dug", "We dig the holes in that sandy ground; you take it from there."),
                ("A Planning Visit", "A paid visit to lay out the fence line, materials list, and rules before you start."),
            ],
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "Spring Hill, Timber Pines, Hudson &amp; Nearby",
            "intro": "We work across west Hernando County and just over the line into Pasco County.",
        },
        "faq": {"eyebrow": "Questions", "title": "Things Spring Hill Homeowners Ask Us"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Spring Hill Fences",
        "lead": "The Spring Hill team of 76 FENCE Tampa — owned and run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Who We Are",
        "story_title": "A Neighborly Way to Buy a Fence",
        "story": [
            "Spring Hill Fences is part of 76 FENCE Tampa, a locally owned member of the national 76 FENCE network, run by Tom &amp; Kate Donnelly. We replace and build fences for homeowners in Spring Hill, Timber Pines, Sterling Hill, Pristine Place, Seven Hills, and Hudson.",
            "Much of our work here is replacing a fence that has simply worn out: wood that's gone gray and loose, or chain link that has rusted and sagged. We take the old one down, haul it away, and put up something that will stay straight in sandy soil and look good from the street.",
            "We try to make it easy. You get a written price, a clear plan, and a crew that treats your yard, your plants, and your neighbors with respect. The 76 FENCE network gives us training and supplier relationships, and being owner-run means you always know who's responsible.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom worked in information technology for more than 20 years, serving the finance and banking industries as a principal engineer and as a leader of global teams. He now brings that same careful planning to every fence layout and quote.",
        "kate": "Kate served for more than 20 years as a federal intelligence analyst and holds a master's degree. She keeps the details in order — scheduling, permits, and any neighborhood paperwork — so homeowners aren't left chasing anything.",
        "cta_title": "Come Say Hello",
        "cta_sub": "Ask for a free quote and meet the people behind your new fence.",
        "meta": "Meet Tom and Kate Donnelly, owners of 76 FENCE Tampa and Spring Hill Fences, replacing and installing fences in Spring Hill, Timber Pines, and nearby neighborhoods.",
    },
    "areas": {
        "title": "Neighborhoods We Serve",
        "lead": "Fence replacement and installation across Spring Hill, Timber Pines, Sterling Hill, Pristine Place, Seven Hills, and Hudson.",
        "h2": "Find Your Neighborhood",
        "intro": "Click your neighborhood for local notes. Live nearby but don't see it listed? Call us and ask.",
    },
    "contact": {
        "title": "Ask for Your Free Quote",
        "lead": "Tell us about your yard and the fence you have now, and we'll set up a time to come by.",
        "side_html": "<div class=\"divider\"></div><h3>Replacing an Old Fence?</h3><p>Let us know what's there now and roughly how long it is. We can include taking it down and hauling it away. If you have a pool, a dog, or a neighborhood association, mention that too so we come prepared.</p><h3>Prefer to Talk It Over?</h3><p>Some folks would rather just pick up the phone, and that's fine with us. Call, tell us what you've got in mind, and we'll find a time to come by that suits your schedule. If a family member is helping with the decision, they're welcome to join the visit.</p>",
    },
    "faq": {
        "title": "Fence Questions from Spring Hill Homeowners",
        "lead": "Replacing an old fence, pools, pets, sandy soil, and neighborhood rules.",
        "cta_title": "Have a Question We Didn't Cover?",
        "cta_sub": "Call us. We're glad to talk it through, even if you're just starting to think about it.",
    },
    "faqs": [
        ("Can you take out my old fence when you put in the new one?",
         "Yes. Removing and hauling away the old fence can be part of the same job. We'll list it on your written quote so there's no question about it."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, with general liability and workers' compensation coverage. We're happy to provide a certificate of insurance."),
        ("Do I need a permit for a fence in Spring Hill?",
         "It depends. Spring Hill is unincorporated Hernando County, and whether a fence needs a county permit or zoning review can depend on its height, your zoning, and whether it's part of a pool barrier. We check the current rules for your address and handle what's needed."),
        ("I live in Timber Pines. Can you still build my fence?",
         "Yes. Timber Pines has its own community association with architectural review, so your plans need its approval before we build. We'll give you the drawing and product details to submit, then schedule once you're approved."),
        ("My neighborhood doesn't have an HOA. Are there still rules?",
         "Possibly. Many Spring Hill subdivisions have recorded deed restrictions even without an active association, and those can cover fence height or placement. Check your closing documents, and we'll help you read them."),
        ("What fence works best around a pool?",
         "Aluminum is the most common choice because it stays open and you can see the water from the house. Vinyl works when you want privacy. Either way, gates must close and latch on their own to meet Florida's pool barrier rules."),
        ("What fence is best for a small dog?",
         "Puppy picket aluminum, which adds extra pickets along the bottom, or a privacy fence with no gaps. We'll also keep the fence close to the ground and make sure the gates latch firmly."),
        ("Which fence needs the least upkeep?",
         "Vinyl and aluminum. They don't need painting or staining, and an occasional rinse with the hose keeps them clean."),
        ("Will posts stay straight in sandy soil?",
         "They will if they're set properly. We dig deep enough for the ground we're working in and set posts firmly, which is the main reason many older fences around here lean and ours shouldn't."),
        ("How long does it take to replace a fence?",
         "Taking out the old fence and putting up the new one usually takes a day or two on site. Any association approval or county review sets the overall timeline."),
        ("What does your warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers defects in how we installed and assembled your fence. The materials carry the manufacturer's warranty."),
        ("Do you offer financing?",
         "Yes. Ask about Wisetack financing when you request your quote. It's subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Ideas for Spring Hill Homes",
        "lead": "The fence types Spring Hill homeowners choose most often, from privacy vinyl to open aluminum.",
        "meta": "Vinyl, aluminum, wood, chain link, and composite fence ideas for Spring Hill homes from 76 FENCE Tampa.",
        "label": "{cat}",
        "intro_html": "<p class=\"hub-intro\">Thinking about replacing your fence but not sure what you want? These are the types we install most around Spring Hill. Tap any one to read what it's good at and what it costs to keep up.</p>",
        "tiles": [("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum Pool Fence", "aluminum", "aluminum-fence.html"), ("Wood Privacy", "wood", "wood-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Semi-Privacy", "vinyl", "semi-privacy-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Horizontal", "horizontal", "horizontal-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Ornamental Steel", "steel", "steel-wrought-iron-fence.html")],
    },
    "pricing": {
        "title": "What a Fence Costs in Spring Hill",
        "lead": "Typical ranges by material and yard size, so you can plan before we visit.",
        "intro_html": "<p style=\"max-width:760px\">Most Spring Hill jobs are a single-family backyard, often replacing a fence that's already there. Use the table below as a starting point; your written quote will account for the actual length, gates, and taking out the old fence.</p><p style=\"max-width:760px\">A few honest tips from our side of the tape measure: a corner lot or a yard that wraps around a screened pool cage usually means more fence than people expect, and switching from chain link to vinyl or aluminum costs more today but saves on painting and patching later. If you only need privacy on one side, fencing that side first and the rest later is a perfectly sensible plan.</p>",
        "factors": [
            ("Length of Fence", "The total run matters most. Fencing a whole backyard costs more than one side."),
            ("Old Fence Removal", "Tearing out and hauling away an existing fence adds some labor and disposal."),
            ("Gates &amp; Pool Hardware", "Every gate adds a bit. A gate that's part of a pool barrier also needs hardware that pulls it shut and latches it on its own."),
        ],
        "cta_title": "Want a Real Number for Your Yard?",
        "cta_sub": "We'll measure and send you a written quote, with no obligation.",
        "meta": "Typical fence prices for Spring Hill homes by material and yard size, including what affects the cost of replacing an old fence.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "Choose a material that suits your home, your yard, and how much upkeep you want.",
        "intro": ["When Spring Hill homeowners replace an old wood or chain link fence, most move to vinyl or aluminum so they can stop painting and patching. Wood and chain link are still good choices when cost comes first. Here's how each one compares."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Privacy without the painting.",
            "meta": "Vinyl privacy fence installation and replacement in Spring Hill, FL.",
            "intro": ["Vinyl is the fence most people choose when they're done re-staining an old wood fence. It doesn't rot or need paint, and the color is part of the material, so it keeps looking the same year after year."],
            "sections": [
                ("Swapping wood for vinyl", ["Taking out a tired wood fence and putting vinyl in its place is one of the most common jobs we do in Spring Hill. Most of the time the new fence follows the old line, and we haul the old boards away."]),
                ("Colors and neighborhood rules", ["White, tan, and clay are the usual colors. If your neighborhood has deed restrictions or association rules, check which colors are allowed first, and we'll match them."]),
            ],
            "glance": ["No paint or stain needed", "Full privacy", "Several colors", "Works for pool barriers"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-free, and right at home around a pool.",
            "meta": "Aluminum fence and pool fence installation in Spring Hill and Timber Pines.",
            "intro": ["Aluminum gives you a secure yard without closing it in. It won't rust, it shrugs off rain and sun, and it's the most common fence we build around pools."],
            "sections": [
                ("Around the pool", ["Gates swing out from the pool and close and latch on their own, built to Florida's pool barrier rules."]),
                ("For small dogs", ["Puppy picket panels add extra pickets along the bottom, so small dogs can't slip through."]),
            ],
            "glance": ["Won't rust", "Keeps the view open", "Pool-code gates", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "A classic look at a friendly price.",
            "meta": "Wood privacy fence installation and replacement in Spring Hill.",
            "intro": ["Wood is still a good choice when budget comes first. A new wood fence, set on solid posts, gives you privacy and a warm look."],
            "sections": [("Making it last", ["Seal or stain the fence within its first year and every few years after, and keep sprinklers from soaking it every day."])],
            "glance": ["Pine or cedar", "Lower up-front cost", "Can be stained"],
        },
        "composite-fence": {
            "tagline": "Looks like wood, skips the chores.",
            "meta": "Composite fence installation in Spring Hill.",
            "intro": ["Composite has the look of wood boards but won't rot, splinter, or need staining. It's a good fit if you want a wood look without the weekend work."],
            "sections": [],
            "glance": ["Very low upkeep", "Wood-style look"],
        },
        "chain-link-fence": {
            "tagline": "Practical and affordable.",
            "meta": "Chain link fence installation and replacement in Spring Hill and Hudson.",
            "intro": ["Chain link is the most affordable way to fence a yard or a dog run. If your old chain link has rusted, a new black-coated fence looks much neater and lasts longer."],
            "sections": [],
            "glance": ["Lowest cost", "Black-coated option"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental fencing and gates.",
            "meta": "Ornamental steel fence and gate installation in Spring Hill.",
            "intro": ["Ornamental steel gives a front yard or driveway a finished, formal look. Powder coating protects it from Florida weather."],
            "sections": [],
            "glance": ["Powder-coated", "Driveway gates"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "The fence styles we build most for Spring Hill homes."},
    "styles": {
        "privacy-fence": {"desc": "Full-height, gap-free panels that keep the street and the neighbors out of view and the dog safely in the backyard.", "tagline": "Your backyard, to yourself.", "meta": "Privacy fence installation in Spring Hill.", "intro": ["A privacy fence blocks the view from the street and the neighbors and keeps pets in. Six feet is the usual height for a backyard."], "sections": [], "glance": ["Usually 6'", "Keeps pets in", "Vinyl, wood or composite"]},
        "semi-privacy-fence": {"desc": "Boards or pickets with narrow spaces, so you get most of the screening while a breeze still moves across the patio.", "tagline": "Privacy that still breathes.", "meta": "Semi-privacy fence installation in Spring Hill.", "intro": ["Semi-privacy fencing screens most of the view while letting air move through the yard, which helps on hot afternoons."], "sections": [], "glance": ["Lets air through", "Lighter look"]},
        "horizontal-fence": {"desc": "Boards laid side to side for a cleaner, newer look that dresses up an older ranch-style home.", "tagline": "A fresh, modern line.", "meta": "Horizontal fence installation in Spring Hill.", "intro": ["Horizontal boards give a newer, cleaner look. If you have deed restrictions or an association, make sure the style is allowed first."], "sections": [], "glance": ["Modern look"]},
        "picket-fence": {"desc": "A short, friendly fence that frames the front walk or a flower bed and keeps a little dog close by.", "tagline": "A welcoming front yard.", "meta": "Picket fence installation in Spring Hill.", "intro": ["A short picket fence frames a front yard or garden bed and keeps a small dog close without hiding the house."], "sections": [], "glance": ["Usually 3' to 4'"]},
        "split-rail-fence": {"desc": "Two or three rails on rustic posts to mark a boundary or edge a garden, with wire mesh added if a pet needs holding in.", "tagline": "Simple and rustic.", "meta": "Split rail fence installation in Spring Hill.", "intro": ["Split rail marks a property line or edges a garden with a relaxed, rustic look. Add wire mesh if you need it to hold a dog."], "sections": [], "glance": ["Mesh can be added"]},
    },

    "commercial_hub": {
        "title": "Fencing for Businesses &amp; Communities",
        "lead": "Fences and gates for Spring Hill businesses, churches, and community associations.",
        "intro": "Spring Hill's main roads are lined with shops, offices, medical practices, and churches, and many of them need a fence or gate at some point. We build perimeter fencing, gates, pool and amenity fencing for associations, and dumpster enclosures. You get a written proposal, a schedule that works around your hours, and one person to call from the first visit to the final walk-through.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Chain link or steel around the edges of a business lot, with gates that hold up to daily traffic.", "tagline": "A secure business perimeter.", "meta": "Commercial perimeter fencing in Spring Hill.", "intro": ["Chain link and steel perimeter fencing with gates built for daily commercial use."], "sections": [], "glance": ["Commercial-grade gates"]},
        "security-fencing": {"desc": "Taller fencing and controlled gates for storage yards, utility areas, and anywhere after-hours access matters.", "tagline": "Keep the property secure.", "meta": "Security fencing in Spring Hill and Hudson.", "intro": ["Taller chain link and ornamental security fencing with commercial hardware for storage yards, offices, and facilities."], "sections": [], "glance": ["Commercial hardware"]},
        "hoa-fencing": {"desc": "Replacement and new fencing around association pools, clubhouses, entrances, and shared green space.", "tagline": "Fencing for the whole community.", "meta": "Community association fencing in Spring Hill.", "intro": ["We help associations plan and replace fencing around pools, clubhouses, entries, and common areas, with proposals the board can review."], "sections": [], "glance": ["Board-ready proposals"]},
        "dumpster-enclosures": {"desc": "Solid-sided enclosures that hide the trash bins behind a shop, office, or church, with gates trucks can get through.", "tagline": "Neat, screened service areas.", "meta": "Dumpster enclosures in Spring Hill.", "intro": ["Enclosures with gates wide enough for service trucks, built to match the property."], "sections": [], "glance": ["Service-width gates"]},
    },
    "other": {
        "fence-repair": {"tagline": "Straighten it, fix it, and make the gate latch again.", "meta": "Fence repair in Spring Hill, FL.", "intro": ["Not every old fence needs replacing. We fix leaning posts, broken boards and panels, and gates that drag or won't latch, on most fence types."], "sections": [], "glance": ["Posts, panels &amp; gates"]},
        "fence-staining": {"tagline": "Give a wood fence a few more good years.", "meta": "Fence staining and sealing in Spring Hill.", "intro": ["Staining or sealing a wood fence protects it from sun and moisture and brings back some of its color."], "sections": [], "glance": ["Stain or sealer"]},
        "artificial-grass": {"tagline": "Green all year, no mowing.", "meta": "Artificial grass installation in Spring Hill.", "intro": ["Artificial turf keeps a dog run or small yard green without watering or mowing, and it won't turn to mud."], "sections": [], "glance": ["Pet-friendly"]},
        "diy-fence": {"tagline": "Building it yourself? We can help.", "meta": "DIY fence help in Spring Hill.", "intro": ["Contractor-priced materials, post-hole digging, and planning visits for homeowners who want to do some of the work."], "sections": [], "glance": ["Contractor pricing"]},
        "deck-railing": {"tagline": "Railing that matches your fence.", "meta": "Deck and porch railing installation in Spring Hill.", "intro": ["Aluminum, composite, and wood railing for decks, porches, and steps."], "sections": [], "glance": ["Matches your fence"]},
        "retaining-walls": {"tagline": "Hold the ground in place.", "meta": "Retaining walls in Spring Hill.", "intro": ["A retaining wall holds back soil on a slope and helps control runoff, giving your fence firm ground to stand on."], "sections": [], "glance": ["Slope and runoff control"]},
    },

    "towns": {
        "title": "Fence Replacement &amp; Installation in {town}",
        "lead": "New fences and replacements for {town} homes, with the old fence hauled away — from 76 FENCE Tampa.",
        "materials_eyebrow": "What Neighbors Choose",
        "materials_title": "Fence Types We Install in {town}",
        "nearby_title": "We Also Work Nearby",
        "faq_title": "Questions from {town} Homeowners",
        "cta_title": "Ask for a Free Quote in {town}",
        "cta_sub": "We'll come by, measure, and give you a written price.",
        "meta_title": "{town} Fence Company | Spring Hill Fences by 76 FENCE Tampa",
        "meta_description": "Fence replacement and installation in {town}, FL: old fence removal, vinyl, aluminum, wood, and pool fencing from 76 FENCE Tampa. Licensed and insured. Free quotes — 813-669-4555.",
        "snippet_suffix": " for {town} homes.",
        "snippets": {
            "vinyl-fence": "Paint-free vinyl privacy",
            "wood-fence": "Budget-friendly wood privacy",
            "aluminum-fence": "Rust-free aluminum for pools and pets",
            "chain-link-fence": "Black-coated chain link",
            "composite-fence": "Low-upkeep, wood-look composite",
            "steel-wrought-iron-fence": "Ornamental steel fencing and gates",
        },
        "faq_picks": [0, 2, 5, 8],
        "notes": {
            "spring-hill": "Spring Hill is a large unincorporated community in Hernando County, mostly established single-family streets. Many lots still have their first wood or chain link fence, and many subdivisions have recorded deed restrictions.",
            "timber-pines": "Timber Pines is a gated 55-and-over community with its own community association. Fence plans go through the association's architectural review before work begins, and we prepare the details for you.",
            "sterling-hill": "Sterling Hill is a planned, deed-restricted community off Mariner Boulevard in northern Spring Hill. Check the community's fence standards before choosing a style; we'll help you read them.",
            "pristine-place": "Pristine Place is a gated Spring Hill neighborhood of single-family homes and townhomes, with association rules that cover fences. We design within those rules from the first visit.",
            "seven-hills": "Seven Hills sits in south Spring Hill along Mariner Boulevard, near the Pasco County line, with a mix of single-family homes and villas.",
            "hudson": "Hudson is just across the line in Pasco County, so fence permits and rules there go through Pasco County rather than Hernando. We confirm what your address needs.",
        },
    },
}


# ---------------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool fences for Spring Hill homes, with gates that close and latch on their own.",
        intro=["Pools are common in Spring Hill backyards, and so are pool fences that were put up years ago and have started to fail. Whether you're replacing an old barrier or fencing a new pool, we build one that keeps little visitors safe and still lets you enjoy the view of the water."],
        local=("When the grandkids visit", [
            "Plenty of Spring Hill homeowners don't have young children at home anymore, but grandchildren and neighbors' kids come to visit. A pool barrier with a gate that shuts and latches by itself every time is the simplest protection there is. We'll also look at doors that open onto the pool area, since those count too.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="A simple pre-inspection checklist for Spring Hill pool barriers.",
        intro=["Spring Hill is unincorporated Hernando County, and Hudson is in Pasco County, but Florida's pool barrier law is the same in both. Walk through this list a few days before your inspection so there are no surprises."],
        local=("What trips people up in Spring Hill", [
            "On older properties, the common problems are a gate spring that has weakened over the years, a latch that no longer catches, and sand washed out from under the fence leaving a gap at the bottom. All three are quick to fix if you find them first.",
        ])),
    "fence-gates": dict(
        tagline="Gates for Spring Hill homes that swing easily and latch every time.",
        intro=["A gate gets used more than any other part of the fence, so it's usually the first thing to go. We build gates that open easily, close square, and latch without a fight."],
        local=("Gates that are easy on the hands", [
            "If a gate is heavy or the latch is stiff, it gets left open. We fit hinges and latches that work smoothly, set the latch where it's comfortable to reach, and make walk gates wide enough for a wheelbarrow, a mower, or a walker.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for Spring Hill and Hudson properties.",
        intro=["A driveway gate closes off the yard, keeps pets off the street, and gives the front of the house a finished look. We build swing and slide gates sized to your drive."],
        local=("Fitting the gate to the drive", [
            "On a short driveway there may not be much room for a gate to swing. A slide gate or a gate set back a few feet from the road can help. We look at the slope and the space before recommending a style.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for Spring Hill homes, sized for your dog.",
        intro=["A good dog fence lets you open the back door and let the dog out without worrying. We build it to the right height for your dog, keep the bottom tight to the ground, and make sure the gate latches."],
        local=("Sandy soil and diggers", [
            "Spring Hill's sandy ground is easy for a dog to dig in. If yours likes to tunnel, we can add a buried wire dig guard along the bottom of the fence. For small dogs, puppy picket aluminum closes the gaps they'd otherwise squeeze through.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing old wood and chain link fences across Spring Hill.",
        intro=["Many Spring Hill fences have stood since the house was built, and wood and chain link don't last forever. We take down the old fence, haul it away, and put up a new one, usually in a day or two."],
        local=("From old wood or chain link to something easier", [
            "Most of the replacements we do here start with weathered wood or rusted chain link. Many homeowners switch to vinyl or aluminum so they don't have to paint, stain, or patch again. If you like your current material, we can replace it like for like on new, properly set posts.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm fence repair for Spring Hill, Hudson and west Hernando.",
        intro=["Spring Hill sits close to the Gulf, and strong storms can knock down an older fence quickly. After a storm, we help close the yard back up, starting with pool barriers and pet areas."],
        local=("Older fences take the most damage", [
            "Fences with rotted posts or rusted chain link are usually the first to fall. If yours was already near the end of its life, a storm can be the push to replace it with something sturdier rather than patching it again.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum for Spring Hill homes with small dogs.",
        intro=["Lots of Spring Hill homeowners share the house with a small dog. Puppy picket aluminum gives that dog a safe yard behind an open fence, with extra pickets low down where small dogs try to slip out."],
        local=("Small dogs, open yards", [
            "A standard aluminum fence is fine for bigger dogs, but a small terrier or toy breed can get through the gaps. Puppy picket panels fix that without closing in the yard, so you can still see the garden and the pool. If you're in Timber Pines or another neighborhood with review, we'll check the style is allowed first.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Built to Florida's pool barrier law", "Gates that shut and latch themselves", "Old barriers replaced", "Aluminum or vinyl", "Doors to the pool checked"],
        sections=[
            ("What the law asks for", [f"Florida's barrier rules set the minimum: at least 4 feet tall measured from outside, all the way around the pool, with no gaps or handholds a young child could use to get under, through, or over, and set back from the water's edge ({LAW}). Gates open away from the pool and close and latch on their own, with the release out of a small child's reach."]),
            ("Replacing a worn-out barrier", ["Older pool fences tend to fail at the gate first: springs weaken, hinges sag, and latches stop catching. We replace the whole barrier or just the gate, depending on what's worn."]),
            ("Choosing a material", ["Aluminum keeps the pool in view from the house and won't rust. Vinyl gives privacy when the neighbors are close. We keep the outside of either one free of anything a child could climb."]),
        ],
        faqs=[("Can my backyard fence serve as the pool barrier?", "It can, if it fully surrounds the pool and meets every barrier requirement, including the gates."),
              ("My pool gate doesn't close on its own anymore. Can you fix it?", "Yes. Often a new hinge or latch does it; if the gate itself has sagged, we replace it."),
              ("Are there other pool safety options?", f"For new pools, Florida also accepts approved covers, alarms, and door devices ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Same state law in Hernando and Pasco", "Test the gate from every position", "Look for sand washouts", "Check doors to the pool", "4' minimum from outside"],
        sections=[
            ("Start with the law", [f"This checklist follows Florida's pool barrier statute ({LAW}). Your inspector will also apply building code details, so use it as a pre-check, not a guarantee."]),
            ("Gate check", ["Open the gate partway, then all the way, and let go each time. It should swing shut and latch by itself, and it should open away from the pool."]),
            ("Along the bottom", ["Walk the fence line and look for spots where sand has washed out and left a gap under the fence. Fill and pack them before inspection."]),
            ("Doors, windows and climbing aids", [f"Doors that open onto the pool need an approved safety feature ({FEAT}). Move chairs, planters, and grills away from the outside of the fence."]),
        ],
        faqs=[("Who inspects pools in Spring Hill?", "Hernando County handles unincorporated Spring Hill; Hudson is Pasco County. We'll tell you which applies."),
              ("What fails most often?", "Gates that don't close and latch by themselves every time."),
              ("Can you look over my barrier before inspection?", "Yes. Ask when you call.")]),
    "fence-gates": dict(
        glance=["Smooth, easy latches", "Wide enough for a mower", "Framed so they don't sag", "Pool-safe options", "Matched to your fence"],
        sections=[
            ("The right width", ["A 4' walk gate suits everyday use. A 5' gate fits a riding mower or a wheelbarrow comfortably, and a double gate opens up the side yard for a trailer or a boat."]),
            ("Why gates sag", ["Most sagging gates were hung on a post that wasn't set deep enough, or built without a sturdy frame. We use deeper gate posts and framed gates so they stay square."]),
            ("Latches you can live with", ["We fit latches that are easy to work with one hand, and self-closing hinges where a pool or pet calls for them."]),
        ],
        faqs=[("Can you replace just my gate?", "Yes, on most fence types."),
              ("Can you widen an existing gate opening?", "Usually, by resetting a post and building a new gate."),
              ("Does my gate need to self-close?", "If it's part of a pool barrier, yes.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Sized to your drive", "Keeps pets in", "Ready for an opener", "Aluminum, steel, vinyl or wood"],
        sections=[
            ("Swing or slide?", ["Swing gates work on flat drives with room to open. Slide gates suit short drives, slopes, or wide openings."]),
            ("Space at the road", ["Setting the gate back from the street gives you room to pull off the road while it opens."]),
            ("Adding an opener", ["We build gates ready for automation. Openers are quoted separately with the operator, safety sensors, and power, and must meet the UL 325 safety standard."]),
        ],
        faqs=[("Can a driveway gate match my fence?", "Yes, we can match most materials and styles."),
              ("Do I need approval?", "If you have deed restrictions or an association, check with them first."),
              ("Can an opener be added later?", "Yes, if the gate is built for one.")]),
    "dog-fence": dict(
        glance=["Height matched to your dog", "Bottom kept close to the ground", "Dig guards for sandy soil", "Puppy picket for small dogs", "Gates that latch firmly"],
        sections=[
            ("How tall?", ["Four feet suits most small and medium dogs. Larger or more athletic dogs usually need 5' or 6'."]),
            ("Stopping diggers", ["In sandy soil, a buried wire dig guard along the fence line keeps a determined digger from tunneling out."]),
            ("Small dogs and gates", ["Puppy picket aluminum or a solid privacy fence keeps small dogs from slipping through, and a self-closing gate keeps visitors from letting them out."]),
        ],
        faqs=[("My dog escapes under the old fence. Can you stop that?", "Yes. A new fence set close to the ground, plus a dig guard if needed, usually does it."),
              ("What's best for a small dog?", "Puppy picket aluminum or a privacy fence with no gaps."),
              ("Can you fence just part of the yard?", "Yes. A smaller dog area off the back door is common.")]),
    "fence-replacement": dict(
        glance=["Old fence taken down and hauled away", "New posts set solid", "Same line or a new one", "Material upgrades welcome", "Usually a day or two on site"],
        sections=[
            ("Repair or replace?", ["A broken board or a single loose post can be repaired. When posts are rotting or leaning along the whole line, or chain link has rusted through, replacement is the better value."]),
            ("How it goes", ["We measure and quote in writing, check any county or neighborhood rules, then remove the old fence and install the new one back to back so the yard isn't open for long."]),
            ("Picking the new material", ["Vinyl and aluminum save you from painting and patching later. Wood and chain link cost less up front. We'll lay out the trade-offs honestly."]),
        ],
        faqs=[("Is removing the old fence extra?", "It's listed on your quote, so you'll see it up front."),
              ("Can the new fence go on the same line?", "Usually, yes, once we confirm it's on your property."),
              ("How long will I be without a fence?", "Removal and installation are usually done back to back.")]),
    "hurricane-fence-repair": dict(
        glance=["Pool and pet areas first", "Photos for your insurer", "Straight talk on repair vs. replace", "Stronger rebuilds", "Written estimates"],
        sections=[
            ("After the storm", ["Stay clear of downed power lines, take photos of the damage before cleanup, and keep pets and kids away from any open pool area."]),
            ("Fix or replace", ["Panels down on solid posts can often be repaired. If posts are snapped, rotted, or leaning along the run, replacing that section or the whole fence makes more sense."]),
            ("Building it back stronger", ["Deeper, well-set posts and sturdier panels stand up to wind better than the older fences that tend to fall first."]),
        ],
        faqs=[("Will insurance pay for my fence?", "Many policies cover wind damage. We'll give you a written estimate to submit."),
              ("Do I need approval to rebuild?", "Matching repairs often don't; a new style may need neighborhood approval."),
              ("What should I tell you when I call?", "Whether the fence is a pool barrier or keeps pets in, so we can prioritize.")]),
    "puppy-picket-fence": dict(
        glance=["Extra pickets low down", "Gaps roughly halved at the bottom", "Open view of yard and pool", "Matching self-closing gates", "Won't rust or need paint"],
        sections=[
            ("How it's built", ["A puppy picket panel is an aluminum panel with short extra pickets added between the regular ones near the ground, usually across the bottom foot or so. That roughly halves the gap where small dogs try to squeeze through. Higher up, it's the same open fence."]),
            ("Who it suits", ["It's meant for toy breeds, small terriers, and puppies. If you also have a big dog, pick the height for the big one. It won't keep a cat in, since cats can climb aluminum."]),
            ("Don't forget the gate", ["Most escapes happen at the gate, so make it puppy picket too, with hinges that pull it shut and a latch that catches every time. Add a dig guard if your dog likes to tunnel in the sand."]),
        ],
        faqs=[("Can it double as a pool fence?", "Aluminum is a common pool barrier material. We build pool barriers to Florida's rules and will tell you if a design works."),
              ("Is it more expensive than regular aluminum?", "A little, because of the extra pickets. We'll price both so you can compare."),
              ("Can you add it to part of my yard?", "Yes. Some homeowners fence just a small area off the back door for the dog.")]),
}

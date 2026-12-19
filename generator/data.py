# -*- coding: utf-8 -*-
from pathlib import Path

# The site being built. build_all.py fills these from sites.py via use_site() before building,
# so every template/builder that imported SITE, TOWNS, or COPY sees the current site's values.
SITE = {}
TOWNS = []  # (Display Name, slug)
COPY = {}   # site-specific wording (see sites.py)
CURRENT = {}  # out_dir, domain
CONTENT = {}  # the site's own wording for every page (content/<name>.py); missing keys use the default text
THEME = {}    # the site's look: fonts, colors, hero style, homepage section order (content/<name>.py)


def use_site(domain):
    import importlib
    from sites import SITES, COMMON
    cfg = SITES[domain]
    SITE.clear(); SITE.update(COMMON); SITE.update(cfg["site"])
    TOWNS[:] = cfg["towns"]
    COPY.clear(); COPY.update(cfg["copy"])
    CURRENT.clear(); CURRENT.update(out_dir=Path(cfg["out_dir"]), domain=domain, content=cfg.get("content"))
    CONTENT.clear(); THEME.clear()
    if cfg.get("content"):
        mod = importlib.import_module(f"content.{cfg['content']}")
        CONTENT.update(mod.CONTENT); THEME.update(mod.THEME)


def T(path, default=None):
    """This site's wording at a dotted path (e.g. "home.hero.h1"), or `default` if it doesn't define one."""
    node = CONTENT
    for key in path.split("."):
        if not isinstance(node, dict) or key not in node:
            return default
        node = node[key]
    return node


MATERIALS = [
    dict(slug="vinyl-fence", name="Vinyl Fence", short="Vinyl",
         tagline="Vinyl fencing that never needs painting, staining, or sealing.",
         img="vinyl",
         body=[
            "Vinyl is one of the most popular fence materials we install across the Tampa Bay area, and for good reason: it never needs to be painted, stained, or sealed, it won't rot, splinter, or rust, and Florida's heat and humidity barely touch it. We install vinyl in solid-board privacy panels, semi-privacy (spaced-picket) panels, and classic picket, lattice-top, and scalloped styles, in heights from 4' to 6'.",
            "Every vinyl fence we install uses reinforced rails and posts engineered to resist sagging and warping in our heat, with color that's built into the material rather than painted on, so it won't chalk, fade, or peel in the Florida sun the way painted wood can. Popular color options include white, almond/tan, and clay.",
            "If you have a pool, vinyl is also a great fit for a code-compliant pool safety barrier — we build the gate hardware (self-closing, self-latching) to meet Florida's residential pool barrier requirements.",
         ],
         features=["No painting, staining, or sealing — ever", "Won't rot, splinter, rust, or attract termites",
                    "Reinforced rails resist sagging in Florida heat", "Privacy, semi-privacy, picket, and lattice styles",
                    "4', 5', and 6' heights available", "Pool-code-compliant gate hardware available"]),
    dict(slug="wood-fence", name="Wood Fence", short="Wood",
         tagline="Classic cedar and pressure-treated pine, built the right way.",
         img="wood",
         body=[
            "There's nothing like a wood fence for warmth and classic curb appeal, and we install both cedar and pressure-treated pine across {city} and the surrounding communities. Pressure-treated pine is our most budget-friendly option and holds up well to Florida's climate when properly sealed; cedar offers a richer grain and natural insect resistance at a step up in price.",
            "We build wood fences in stockade (tight board-to-board), board-on-board, shadowbox, picket, horizontal, and split-rail styles, so whether you want full privacy or a more open, decorative look, we can build it. Because Florida's humidity is tough on any wood fence, we recommend staining or sealing within the first year and re-staining every 2–3 years. We offer that service for fences we installed.",
            "All wood fences are set with concrete footings for stability in our sandy soil and are built to meet local wind-load expectations.",
         ],
         features=["Cedar or pressure-treated pine", "Stockade, board-on-board, shadowbox, picket, horizontal, split-rail styles",
                    "Concrete-set posts for stability", "Staining & sealing for fences we install", "Budget-friendly option available"]),
    dict(slug="aluminum-fence", name="Aluminum Fence", short="Aluminum",
         tagline="Decorative, rust-proof, and the go-to choice for pool enclosures.",
         img="aluminum",
         body=[
            "Aluminum is a Florida favorite — it's decorative, virtually maintenance-free, and because it's rust-proof, it holds up beautifully to our humidity and coastal air without ever needing to be repainted. It's also the material most homeowners choose for pool enclosures, since open-style aluminum panels meet Florida's pool safety code while still giving you a clear view of the water.",
            "We install powder-coated aluminum in black, bronze, and white, in flat-top, spear-top, and puppy-picket (extra bottom rail for pets) styles, at 4', 5', and 6' heights. Aluminum won't warp, crack, or fade, and every panel we install carries a manufacturer warranty.",
         ],
         features=["Rust-proof, powder-coated finish", "Ideal for Florida pool safety enclosures", "Black, bronze, and white",
                    "Flat-top, spear-top, and puppy-picket styles", "Manufacturer warranty included"]),
    dict(slug="chain-link-fence", name="Chain Link Fence", short="Chain Link",
         tagline="The most budget-friendly way to secure a large property.",
         img="chain-link",
         body=[
            "Chain link is the most cost-effective fencing material we install, and it's still one of the best options when you need to enclose a large yard, dog run, or commercial lot quickly and affordably. We install galvanized chain link as well as black and green vinyl-coated chain link, which blends in far better against landscaping than bare galvanized steel.",
            "Heights typically run 4' for residential and 6'–10' for commercial and security applications, with options for privacy slats, barbed wire, and commercial-grade gate hardware including cantilever slide gates.",
         ],
         features=["Most affordable fencing material", "Galvanized or vinyl-coated (black/green)", "4' residential, 6'-10' commercial",
                    "Privacy slat inserts available", "Fast installation"]),
    dict(slug="composite-fence", name="Composite Fence", short="Composite",
         tagline="Premium, nearly maintenance-free, built to outlast wood.",
         img="composite",
         body=[
            "Composite fencing is the highest-end material we offer — a blend of wood fiber and recycled plastic that gives you the look of a rich wood fence without the rot, splintering, insect damage, or repeated staining. It's an especially good match for Florida's heat and humidity, since composite won't warp, crack, or fade the way natural wood can over time.",
            "Composite carries the longest manufacturer warranties of any material we install, and it's available in a range of wood-tone colors and privacy, semi-privacy, and horizontal styles.",
         ],
         features=["Won't rot, warp, or attract insects", "Handles Florida heat & humidity with ease", "Long manufacturer warranties",
                    "Multiple wood-tone colors", "Privacy, semi-privacy & horizontal styles"]),
    dict(slug="steel-wrought-iron-fence", name="Steel & Wrought Iron Fence", short="Steel & Wrought Iron",
         tagline="Ornamental strength for estates, pools, and commercial security.",
         img="steel",
         body=[
            "For homeowners and businesses who want a fence that makes a statement while adding real security, we install ornamental steel and wrought-iron-style fencing. It's a common choice for estate entrances, pool enclosures that need a more upscale look than standard aluminum, and commercial properties that need a serious security perimeter.",
            "All steel fencing we install is powder-coated to resist rust and corrosion in Florida's humid, salt-air climate, and can be custom-fabricated with finials, scrollwork, and matching gates.",
         ],
         features=["Powder-coated to resist rust & corrosion", "Custom fabrication & matching gates", "Estate, pool, and commercial security use",
                    "Heavy-duty for high-security applications"]),
]

STYLES = [
    dict(slug="privacy-fence", name="Privacy Fence",
         desc="Solid, tightly-fitted panels — usually vinyl, wood, or composite — built to fully block sightlines into your yard. Our most requested residential style for backyards, pools, and properties that back up to neighbors or busy roads."),
    dict(slug="semi-privacy-fence", name="Semi-Privacy Fence",
         desc="The same solid-panel look as a full privacy fence, but with small gaps (typically 1/2\" to 4\") between boards, so light and airflow get through while still screening most of the view. A popular middle ground for homeowners who want privacy without a fully closed-in feel."),
    dict(slug="horizontal-fence", name="Horizontal Fence",
         desc="A modern, high-end look built from horizontal boards or slats instead of vertical pickets. We build horizontal fences in wood, composite, and vinyl for homeowners who want a contemporary style that stands out from the typical privacy fence."),
    dict(slug="picket-fence", name="Picket Fence",
         desc="The classic front-yard fence — evenly spaced vertical pickets, usually 3'-4' tall, in wood, vinyl, or aluminum. Decorative rather than for privacy, and a great way to add curb appeal without blocking your yard from view."),
    dict(slug="split-rail-fence", name="Split Rail Fence",
         desc="An open, rustic style built from horizontal wood rails set between posts, with no pickets at all. Common for marking large property lines, farm and ranch use, or a natural look along a driveway, and often paired with wire mesh if you need to actually contain pets or livestock."),
]

COMMERCIAL = [
    dict(slug="industrial-fencing", name="Industrial Fencing",
         desc="Heavy-duty chain link and steel security fencing built for warehouses, distribution centers, utility sites, and industrial yards that need a serious perimeter — including tall heights, barbed wire top guards, and cantilever slide gates."),
    dict(slug="security-fencing", name="Security Fencing",
         desc="High fences (6'-10'+) in chain link, steel, or ornamental aluminum, designed to control access and deter intrusion at commercial properties, schools, and athletic facilities, with commercial-grade gates and access hardware."),
    dict(slug="hoa-fencing", name="HOA & Community Fencing",
         desc="Fencing for HOAs, condo associations, townhome communities, and apartment complexes — matching, code-compliant perimeter and amenity fencing installed and maintained to keep your community's board and residents happy."),
    dict(slug="dumpster-enclosures", name="Dumpster Enclosures",
         desc="Code-required screening enclosures for dumpsters and waste areas at commercial and multifamily properties, built in wood, vinyl, or chain link with privacy slats to match your property's look."),
]

OTHER_SERVICES = [
    dict(slug="fence-repair", name="Fence Repair", tagline="Leaning posts, storm damage, broken gates — we fix it.",
         body=["Fences take a beating in Florida — wind, rain, and humidity all add up. We repair leaning or rotted posts, storm-damaged panels, broken gates and hardware, and sagging rails on wood, vinyl, aluminum, and chain link fences, whether or not we installed the original fence."]),
    dict(slug="fence-staining", name="Fence Staining & Sealing", tagline="Protect your wood fence investment from Florida's climate.",
         body=["Wood fences need to be stained or sealed within the first year and re-treated every 2-3 years to hold up against Florida's sun and humidity. For cedar and pressure-treated wood fences that we installed, we pressure wash, prep, and stain or seal them to keep them looking new and protected against rot."]),
    dict(slug="artificial-grass", name="Artificial Grass Installation", tagline="A green yard year-round, with zero irrigation or mowing.",
         body=["We install synthetic turf for backyards, pet areas, and pool decks — a great pairing with a new fence if you want a clean, low-maintenance yard without watering restrictions, brown patches, or weekly mowing."]),
    dict(slug="diy-fence", name="DIY Fence Help", tagline="Materials only, post-hole digging, or a paid consultation — your call.",
         body=["Building your own fence? We offer three ways to help without taking the whole project off your hands: material-only purchases at contractor pricing, post-hole digging as a standalone service, and a paid on-site consultation where we help you plan layout, materials, and permitting before you start."]),
    dict(slug="retaining-walls", name="Retaining Wall Installation", tagline="Manage grade changes and drainage before we fence the yard.",
         body=["For yards with slope or drainage issues, we build retaining walls in block or timber to manage grade changes, often as a first step before fence installation so posts are set on stable, properly graded ground."]),
]

FAQS = [
    ("What type of fences do you install?",
     "We install just about every residential and commercial fence type — vinyl, wood, aluminum, chain link, composite, and steel/wrought iron — in privacy, semi-privacy, picket, horizontal, and split-rail styles."),
    ("What materials do you use for fence installation?",
     "We install vinyl, wood (cedar and pressure-treated pine), aluminum, chain link, composite, and steel/wrought iron, all from established manufacturers with real warranty backing."),
    ("How long does it take to install a fence?",
     "Most residential yards take 1-2 days once we're on site. Larger properties, commercial jobs, or weather delays can push that out to about a week."),
    ("Can you provide a written estimate for fence installation?",
     "Yes — we start with a free phone or on-site consultation, and once you're ready to move forward we confirm the scope, materials, and price in writing before any work begins."),
    ("Do you have any customer references or reviews?",
     "We do — check out our latest reviews on Google and Facebook, linked in the footer of every page."),
    ("Is your company licensed and insured?",
     "Yes. 76 FENCE Tampa serves communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties, is licensed, and carries general liability insurance and workers' compensation coverage for our crews. We're happy to provide a certificate of insurance on request."),
    ("What is your experience with fence installation?",
     "Our team brings decades of combined fence installation experience, backed by the training, purchasing power, and manufacturer relationships of the 76 FENCE network."),
    ("Do you obtain the necessary permits for fence installation?",
     "Permit applications have to be submitted by you, the property owner. We help by checking what your address needs and giving you a fence diagram. You'll need a copy of your property survey, since most applications want the fence line drawn on it. We can't order a survey for you, so check your closing papers or ask your title company."),
    ("How do you handle repairs or maintenance after installation?",
     "Workmanship issues on your installation are covered by our <a href=\"warranty.html\">76-week workmanship warranty</a>. Beyond that, we handle fence repair, re-staining of fences we installed, and general maintenance long after your original installation — you don't have to go find a different contractor later."),
    ("What is your warranty or guarantee for fence installation?",
     "Every fence we install is backed by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>. If there's a defect in our installation or assembly within 76 weeks of your installation date, we'll inspect it and make it right at no charge. Materials are covered separately by the manufacturer's warranty."),
    ("Do you offer financing or payment options?",
     "Yes. We offer <a href=\"financing.html\">financing through Wisetack</a> on projects from $500 to $25,000, with plans up to 24 months and 0% APR options for qualified customers (subject to credit approval)."),
    ("How do you handle issues or disputes after installation?",
     "If anything comes up, we address it directly with a site visit — we'd rather fix it than argue about it."),
    ("Can you provide a timeline for fence installation?",
     "Installation itself typically runs 1-2 days weather permitting; total time from signed estimate to installation is usually a few weeks, depending on permitting and material lead times."),
    ("Do you offer customization options?",
     "Absolutely — send us a photo of what you have in mind and we'll help make it happen."),
    ("How do you ensure the fence is compliant with local codes?",
     "If your project needs a permit, you submit it with the fence diagram we provide. We build to code, including Florida's pool safety barrier requirements when a pool is involved."),
    ("Do you do free estimates?",
     "Yes, every estimate is free with no obligation."),
    ("What is the cheapest fence to install?",
     "Galvanized chain link and pressure-treated pine are typically the most affordable options."),
    ("How much does it cost to fence a property?",
     "It depends on linear footage, material, height, gates, and site conditions — get a free quote for an exact number specific to your property."),
    ("Is wood or vinyl fence better?",
     "It depends on your priorities. Wood gives you a classic, dense, natural look; vinyl wins on low maintenance and long-term durability, especially in Florida's climate."),
    ("What does PVC/vinyl fencing look like?",
     "Vinyl fencing has a smooth, painted look without visible grain — it's available in solid colors like white, almond/tan, and clay."),
    ("What time of year is cheapest to install a fence?",
     "Early spring and fall tend to offer the best pricing and scheduling availability, ahead of and after the busiest summer season."),
    ("What type of fence adds the most value?",
     "A high-quality vinyl, composite, or well-maintained stained cedar fence tends to add the most resale value."),
    ("Do I need a permit to build a fence around my house in Florida?",
     "It depends on your address, the height and material, and where the fence goes, because each county and city sets its own rules. If you have a pool, your fence or gate also has to meet Florida's pool safety barrier law. The property owner submits any permit, and we give you a fence diagram to go with it."),
    ("Will my fence hold up to Florida storms and wind?",
     "We set posts in concrete to the depth needed for the material and height, and can talk through wind-rated material and design choices for storm-prone properties."),
    ("Do I need HOA approval before installing a fence?",
     "Many communities in our service area require HOA approval before installation. You submit the application as the owner, and we give you a fence diagram and product details to send with it. See our <a href=\"hoa-fence-approval-guide.html\">HOA fence approval guide</a> for the steps."),
]

PRICING_TABLE = {
    "Average Yard (150–250 linear ft)": {
        "Chain Link": "$6,000 – $10,000",
        "Aluminum": "$8,000 – $14,000",
        "Wood": "$9,000 – $14,000",
        "Vinyl": "$10,000 – $17,000",
    },
    "Larger Yard (250–400 linear ft)": {
        "Chain Link": "$10,000 – $16,000",
        "Aluminum": "$14,000 – $20,000",
        "Wood": "$14,000 – $22,000",
        "Vinyl": "$17,000 – $26,000",
    },
    "Very Large Yard (400+ linear ft)": {
        "Chain Link": "$22,000+",
        "Aluminum": "$20,000+",
        "Wood": "$22,000+",
        "Vinyl": "$26,000+",
    },
}

# 76-Week Limited Workmanship Warranty — the single source for every warranty
# mention on the site. Edit here and re-run build_all.py.
WARRANTY = dict(
    issuer="76 FENCE Tampa",  # the company that issues and honors the warranty
    weeks=76,
    name="76-Week Limited Workmanship Warranty",
    short="76-Week Workmanship Warranty",
    approx="about 17&frac12; months",
    tagline="We stand behind our work.",
    covered=[
        "Posts that were improperly set, aligned, or installed",
        "Panels, rails, pickets, and fence fabric that were improperly assembled or attached",
        "Gates that were improperly hung, including hinges and latches we installed",
        "Fasteners and other components installed by 76 FENCE Tampa",
    ],
    not_covered=[
        "Normal wear and tear",
        "Storms, hurricanes, high winds, flooding, lightning, or other weather events",
        "Soil settlement, erosion, ground movement, or drainage conditions",
        "Trees, roots, vegetation, animals, insects, vehicles, lawn equipment, or accidents",
        "Improper maintenance or misuse",
        "Alterations, repairs, adjustments, or modifications by anyone other than 76 FENCE Tampa",
        "Material conditions such as fading, rust, warping, cracking, or splitting (see manufacturer warranty)",
    ],
    terms=[
        ("Coverage Period",
         "76 FENCE Tampa warrants the workmanship and assembly of your fence installation for 76 weeks from the installation completion date, as recorded in 76 FENCE Tampa's records."),
        ("Eligibility",
         "This warranty is conditioned on payment in full of the contract price for the installation. 76 FENCE Tampa is not obligated to perform warranty service on any project with an outstanding balance. The warranty period begins on the installation completion date regardless of when payment is received, and is not extended by any delay in payment."),
        ("What Is Covered",
         "This warranty covers defects resulting directly from the workmanship or installation performed by 76 FENCE Tampa. Covered workmanship may include improper installation or assembly of posts, panels, rails, pickets, fence fabric, gates, hinges, latches, fasteners, and other components installed by 76 FENCE Tampa."),
        ("Our Remedy",
         "If a covered workmanship defect is identified during the warranty period, 76 FENCE Tampa will inspect the affected area and, if determined to be covered by this warranty, repair or correct the workmanship at no charge to the customer."),
        ("Material &amp; Product Warranties",
         "This warranty applies only to workmanship and installation performed by 76 FENCE Tampa. Product defects, deterioration, fading, discoloration, corrosion, rust, warping, cracking, splitting, shrinking, expansion, or other material-related conditions are not covered by the 76 FENCE Tampa workmanship warranty. Such issues may be covered separately by the product manufacturer's warranty, where applicable."),
        ("Exclusions",
         "This warranty does not cover damage or changes resulting from normal wear and tear; storms, hurricanes, high winds, flooding, lightning, or other weather events; soil settlement, erosion, ground movement, or drainage conditions; trees, roots, vegetation, animals, insects, vehicles, lawn equipment, or accidents; improper maintenance or misuse; or alterations, repairs, adjustments, or modifications performed by anyone other than 76 FENCE Tampa."),
        ("Scope",
         "This warranty applies to the original installation performed by 76 FENCE Tampa at the original installation property and is limited to correcting covered workmanship defects."),
        ("Requesting Warranty Service",
         "To request warranty service, contact 76 FENCE Tampa and provide the installation address and a description or photographs of the issue. 76 FENCE Tampa will evaluate the condition to determine whether it is covered under this workmanship warranty."),
    ],
)

# HOA fence-approval guide (/hoa-fence-approval-guide/). Shared steps; each site adds its own intro and
# local notes via content/<site>.py "hoa_guide". Florida points verified against the statute 2026-10-02
# (platform repo docs/HOA_SUBMISSION_GUIDE_FOR_WEBSITE.md). General information, not legal advice.
HOA_GUIDE = dict(
    title="Getting HOA Approval for Your New Fence",
    lead="A plain-English guide to the HOA architectural review process — what to gather, how to submit, and what happens next.",
    intro="If you live in a community with a homeowners association (HOA), you'll almost always need written approval before a fence goes up — even when the county doesn't require a permit for it. The good news: it's a routine process, and a complete application is the fastest way through it.",
    steps=[
        ("Find out what your HOA requires", [
            "Your HOA's rules live in its <strong>declaration of covenants</strong> and its <strong>architectural guidelines</strong>. Look for the sections on fences: allowed heights, materials, colors, styles, and where a fence may sit on the lot.",
            "Many HOAs publish these on their website or through their management company. If you can't find them, email your HOA manager and ask for the <em>architectural review application</em> and the <em>fence guidelines</em>.",
            "<strong>Does your yard back up to a lake, pond or park?</strong> Some HOAs don't allow a fence that blocks the view there, and some require a picket-style fence instead of a privacy fence. Check before you choose a style.",
            "Some neighborhoods also have a <strong>CDD</strong> (community development district), which usually manages shared infrastructure and may have its own rules about easements and drainage.",
        ]),
        ("Gather what the application will ask for", [
            "Most HOAs want some combination of:",
            "<ul class=\"check-list\"><li>The HOA's application form, signed by the property owner</li><li>A <strong>site plan or survey</strong> showing the property lines and where the fence will run</li><li>Fence details: height, material, color, style, and gate locations</li><li>A photo or sample of the fence material</li><li>Contractor information (license and insurance), if required</li><li>Neighbor acknowledgment or signatures, if your HOA asks for them</li></ul>",
            "<strong>You'll need your property survey.</strong> We use it to confirm your property lines, and most HOA and permit applications want the fence line drawn right on a copy of it. We can't order a survey for you. Check your closing documents first. If you can't find it, it's often on file with your title company, the original surveyor, or your HOA's architectural files, and the recorded subdivision plat is available free from your county Clerk of Court.",
        ]),
        ("Let us help with your application", [
            "Once you've chosen your fence, we can prepare an <strong>HOA submission document</strong> for your property: your parcel details, a satellite view with the proposed fence line marked, a map view, photos of the fence material, and — when it's available — the recorded plat. We can also look up your HOA's published submission steps and fence rules so nothing is missed. You submit the application yourself, because it has to come from the property owner.",
        ]),
        ("Submit and keep a record", [
            "<ul class=\"check-list\"><li>Send the complete package the way your HOA asks — online portal, email, or management company.</li><li>Keep a copy of everything you submit and note the date.</li><li>Ask for the decision <strong>in writing</strong> and keep it.</li></ul>",
        ]),
        ("How long does approval take?", [
            "It depends on your HOA's own documents — commonly <strong>30 to 60 days</strong> from a complete application. Florida law doesn't set one statewide deadline for HOA architectural decisions, so check your declaration for the timeframe and for what happens if the HOA doesn't respond. Incomplete applications restart the clock, so it pays to submit everything at once.",
        ]),
        ("If you're approved", [
            "Read the approval for <strong>conditions</strong> — a specific color, setback, or gate location — and build to them.",
            "Fence permits, where the city or county requires them, are separate from HOA approval. Since July 1, 2026, Florida law says an HOA can't make a building permit a precondition for <em>reviewing</em> your application, but it may make its approval conditional on you getting any required permit.",
            "Before digging, Florida requires a free <strong>811</strong> utility locate (call 811 or submit a ticket with Sunshine 811). When we install your fence, we take care of the locate request.",
        ]),
        ("If you're denied", [
            "Under Florida law, an HOA that denies an application must tell you in writing which rule or covenant it relied on. Use that to adjust your request — a different color, height, or placement is often enough — and resubmit. We're glad to help you revise the fence design to fit.",
        ]),
    ],
    checklist=[
        "Got the HOA's fence guidelines and application form",
        "Have a survey, site plan, or property diagram",
        "Picked height, material, color, and gate locations that fit the guidelines",
        "Submitted the complete package and saved a copy",
        "Received written approval before ordering or building",
        "811 locate requested before digging",
    ],
    disclaimer="This page is general information, not legal advice. Your HOA's governing documents control.",
)

# Fence Care & Easy Fixes guide (/fence-care/). Shared tips; each site adds its own intro + local tips
# via content/<site>.py "care". General homeowner guidance only — no manufacturer names (suppliers vary).
FENCE_CARE = dict(
    title="Fence Care &amp; Easy Fixes",
    lead="Simple maintenance and quick fixes that keep your fence looking good and working right — plus how to tell when it's time to call us.",
    intro="Most fences need very little attention, but a few minutes a season goes a long way in Florida's sun, rain, and humidity. Here's what to do for each material, and the small fixes you can safely handle yourself.",
    materials=[
        ("Vinyl", [
            "Rinse with a garden hose a few times a year. For mildew or green film, use mild soap and water with a soft brush, then rinse.",
            "Avoid pressure washers set too high and harsh solvents — they can scuff or dull the surface.",
            "Keep sprinklers from spraying the same spot constantly; mineral-rich water can leave stains.",
        ]),
        ("Aluminum", [
            "Wash with mild soap and water to remove dirt and salt; rinse well, especially near the coast.",
            "Touch up any scratches in the powder coat with a matching touch-up paint to keep the finish looking new.",
            "Check that gate hinges and latches open and close smoothly — pool gates must self-close and self-latch.",
        ]),
        ("Wood", [
            "Seal or stain within the first year, then every few years depending on sun exposure.",
            "Keep soil, mulch, and plants from piling up against boards and posts — trapped moisture causes rot.",
            "Replace a cracked or broken picket as soon as you notice it so the damage doesn't spread.",
        ]),
        ("Chain Link", [
            "Pull vines and weeds out of the mesh before they tighten around it.",
            "Check tension wires and ties once a year and retighten any that have loosened.",
        ]),
    ],
    fixes=[
        ("Gate sags or drags on the ground", "Check the hinge screws and tighten any that have backed out. Many gates have an adjustable hinge or anti-sag kit — a few turns can lift the latch side. If the post itself is leaning, that's a job for us."),
        ("Latch won't catch", "Open and close the gate slowly and watch where the latch meets the striker. Loosen the striker screws, slide it to line up, and retighten. A drop of lubricant on moving parts helps too."),
        ("Pool gate doesn't close on its own", "Clean the hinges, then adjust the spring tension per the hinge's instructions. Because pool gates are a safety barrier, call us if it still won't self-close and self-latch every time."),
        ("Mildew or green film", "Mix mild dish soap in warm water, scrub with a soft brush, and rinse. For stubborn spots on vinyl, a diluted vinegar solution usually works."),
        ("Loose screws or fasteners", "Tighten them with a hand screwdriver rather than a drill to avoid stripping. Replace any rusted fasteners with stainless or coated ones."),
    ],
    call_us=[
        "A post is leaning, wobbling, or cracked at the base",
        "Storm damage to panels, rails, or posts",
        "A pool gate won't reliably self-close and self-latch",
        "Several boards or panels are loose or broken",
        "The fence line is shifting or sinking",
    ],
)

# Financing page (/financing/): Wisetack, terms as published on 76fence.com/tampa/about/financing.
FINANCING = dict(
    title="Fence Financing with Wisetack",
    lead="Pay for your new fence over time, with plans from 3 to 24 months through our financing partner Wisetack.",
    intro="A quality fence is an investment in your home. If you'd rather not pay all at once, ask for Wisetack financing with your estimate. The application takes about a minute, and you choose the monthly payment that fits your budget.",
    facts=[
        ("$500 to $25,000", "Finance a fence, gate, or repair project in this range."),
        ("Up to 24 months", "Choose the plan length and monthly payment that work for you."),
        ("0% to 35.9% APR", "Your rate depends on creditworthiness, and 0% APR plans are available to qualified customers."),
        ("No hidden fees", "No prepayment penalties, participation fees, or compounding interest."),
    ],
    example="For example, a $1,200 purchase could cost $104.89 a month for 12 months at 8.9% APR, or $400 a month for 3 months at 0% APR.",
    how=[
        ("Get your estimate", "We measure your property and give you a written price for the fence you want."),
        ("Ask for financing", "Tell us you'd like to pay over time, and we'll send you a Wisetack application link."),
        ("Apply in about a minute", "Fill out the short application and see the plans you qualify for."),
        ("Pick a plan and schedule", "Choose your monthly payment, sign your project, and we put your install on the calendar."),
    ],
    notes=[
        "All financing is subject to credit approval. Your terms may vary.",
        "Payment options through Wisetack are provided by our lending partners. Rates range from 0% to 35.9% APR based on creditworthiness. State interest rate caps may apply.",
        "No other financing charges or participation fees, and applying doesn't obligate you to buy.",
    ],
    links=[("How Wisetack works", "https://www.wisetack.com/consumers"), ("Wisetack FAQs", "https://www.wisetack.com/faqs")],
)


# Customer reviews from our Google Business Profiles (Lutz and Tampa offices), lightly trimmed (… marks a cut).
# Excludes reviews from people who say they know the owners personally, and reviews with no text.
GOOGLE_REVIEWS = {
    "jacqueline": ("76 Fence installed a vinyl privacy fence in just one day. There were a couple of challenging issues and 76 Fence remedied those on their initial visit… I now have the privacy I wanted and a beautiful fence.", "Jacqueline D.", "Vinyl privacy fence &amp; gates", "Lutz"),
    "craig": ("I just had a new vinyl fence gate installed by 76 Fence and it looks great!! The installation was done professionally and I'm very happy with the quality of the work and the finished result.", "Craig W.", "Vinyl gate", "Lutz"),
    "michael_c": ("Prior to this project, I got a quote from several fence companies. I could not be happier with the fact that I went with 76 fence. They truly take care of your project as if it were their own.", "Michael C.", "Vinyl privacy fence", "Lutz"),
    "elizabeth_c": ("The team was professional, showed up on time, and did a fantastic job installing our fence. They're also just great people to work with—friendly, honest, and easy to communicate with.", "Elizabeth C.", "Vinyl fence", "Lutz"),
    "margarita": ("76 Fence did an amazing job with our fence! Will totally recommend them to my friends and family!", "Margarita F.", "Vinyl fence", "Lutz"),
    "kelsey": ("Tom and the team at 76 Fence Tampa provide an exceptional experience from the moment of first contact to the finished product… I wouldn't choose anyone else for my fencing needs.", "Kelsey P.", "Fence installation", "Lutz"),
    "janet": ("Great work, fast dependable. If I could give them more than five stars, I would.", "Janet M.", "Fence installation", "Lutz"),
    "mike_w": ("Tom, the owner, is truly the heart and soul of this outstanding business… With great work and excellent value, they are the only way to go in my opinion.", "Mike W.", "Fence installation", "Lutz"),
    "angel": ("After receiving quotes from three different fence companies, I chose 76 Fence, and I'm glad I did… The finished fence looks amazing, and I highly recommend 76 Fence to anyone considering a new fence installation.", "Angel B.", "Chain link fence", "Lutz"),
    "delores": ("There was one oversized gate that had to be fabricated and the gate was perfect. I would definitely recommend 76Fence for your fencing needs.", "Delores T.", "Aluminum fence &amp; custom gate", "Lutz"),
    "gooch": ("I hired 76 FENCE to re-design my vinyl fence due to an overgrown oak tree bowing out the fence… Tom and his staff took great care to analyze the problem and gave me 3 solution options… The fence looks better and is stronger than the original version.", "G. Gutierrez", "Vinyl fence redesign", "Lutz"),
    "elizabeth_h": ("My parents added an additional fence gate to our existing fence… this addition was a God send for my service dog and myself… [The owner] promised the fence would be completed that day—despite the rain, he kept his promise.", "Elizabeth H.", "New gate", "Lutz"),
    "michael_g": ("My wife and I were very pleased with the work and the price that 76 Fence provided. They were on time and did great work.", "Michael G.", "Wood privacy fence", "Lutz"),
    "daniel": ("Called 76 Fence Tampa for a wood privacy fence and got the full red carpet treatment. 6-foot in the back, 4-foot up front, solid craftsmanship… Highly recommend for anyone needing fence installation in the area.", "Daniel H.", "Wood privacy fence", "Tampa"),
    "bethany": ("We had a 6 ft tan vinyl privacy fence… installed by 76 Fence Tampa, and we couldn't be happier. True white glove service from the free estimate to the final walkthrough, every detail was handled with care.", "Bethany", "Tan vinyl privacy fence &amp; gates", "Tampa"),
    "mark_i": ("Working with their team seems like we have been neighbors for years. True professionals, highly recommend.", "Mark I.", "Vinyl fence", "Tampa"),
    "mik": ("Excellent communication and great to work with.", "Mik M.", "Fence project", "Tampa"),
    "mark_l": ("The communication through the whole process was excellent. They were professional through the job and took the time to handle the tiny details… If you are in need of a fence this is who you should call.", "Mark L.", "Vinyl privacy fence", "Tampa"),
    "miguel": ("Awesome work, has done multiple work for me and will continue to do business… Can't complain with excellent service.", "Miguel M.", "Vinyl fence &amp; gate repair", "Tampa"),
}

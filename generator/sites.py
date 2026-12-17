# -*- coding: utf-8 -*-
"""Per-site settings. Every site shares the templates, design, warranty, and forms in
data.py / templates.py; only what's listed here differs.

Add a site: copy an entry, change the values, give it its own local wording (so the
sites aren't near-duplicates), and run: python3 build_all.py --site <domain>

Town-page wording can use {town}, {state}, {state_full}, {brand}, {region} placeholders."""
from pathlib import Path

from content import wesleychapel, springhill, brandon, valrico, zephyrhills, dadecity, plantcity, riverview, fishhawk, templeterrace  # newer sites keep towns + copy beside their wording

REPOS = Path(__file__).resolve().parent.parent.parent  # ~/Repos

# Shared by every site: 76 FENCE Tampa is the registered DBA; Lutz and Tampa are its two lines.
COMMON = dict(
    brand="76 FENCE",
    parent="76 FENCE Tampa",
    tampa_phone="813-669-4555",
    tampa_phone_tel="+18136694555",
    lutz_phone="813-669-4511",
    lutz_phone_tel="+18136694511",
    email="tampa@76fence.com",
    licensed_in="Hillsborough, Pasco, Hernando, Pinellas, and Polk counties",  # counties served (wording: "Serving ...", never "licensed in" a county list)
    licensed_short="Hillsborough, Pasco, Hernando, Pinellas &amp; Polk",
    state="FL",
    state_full="Florida",
    fb="https://www.facebook.com/76FenceLutz",
    ig="https://www.instagram.com/76fencelutz",
    google="https://g.page/r/CYR3FNx_NQIDEAI",  # the site's "home" Google Business Profile (Lutz office by default)
    google_review="https://g.page/r/CYR3FNx_NQIDEAI/review",
    google_office="Lutz",
    google_profiles=[  # both offices' profiles, shown on every reviews page
        ("Lutz", "2831 Allegra Way, Lutz", "https://g.page/r/CYR3FNx_NQIDEAI"),
        ("Tampa", "8270 Woodland Center Blvd, Tampa", "https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw"),
    ],
    year="2026",
    formspree="https://formspree.io/f/xaenwbav",
)

SITES = {
    # ------------------------------------------------------------------ lutzfences.com
    "lutzfences.com": dict(
        out_dir=REPOS / "lutzfencescom",
        content="lutz",  # default look/wording; page-specific additions in content/lutz.py
        site=dict(
            name="Lutz Fences",
            full_brand="76 FENCE Lutz",
            brand_sub="Lutz, FL",
            phone="813-669-4511",
            phone_tel="+18136694511",
            city="Lutz",
            region="Tampa Bay",
            domain="lutzfences.com",
            map_embed="https://www.google.com/maps?q=76+Fence+Tampa,+Lutz,+FL&output=embed",
        ),
        towns=[
            ("Lutz", "lutz"), ("Land O' Lakes", "land-o-lakes"), ("Land O' Lakes North", "land-o-lakes-north"),
            ("Odessa", "odessa"), ("Wesley Chapel", "wesley-chapel"), ("New Port Richey", "new-port-richey"),
            ("New Port Richey East", "new-port-richey-east"), ("Port Richey", "port-richey"),
            ("Zephyrhills", "zephyrhills"), ("Dade City", "dade-city"), ("San Antonio", "san-antonio"),
            ("Saint Leo", "saint-leo"), ("Spring Hill", "spring-hill"), ("Spring Hill South", "spring-hill-south"),
            ("Brooksville", "brooksville"), ("Brooksville East", "brooksville-east"), ("Ridge Manor", "ridge-manor"),
            ("Nobleton", "nobleton"), ("Masaryktown", "masaryktown"), ("Shady Hills", "shady-hills"),
            ("Hudson", "hudson"), ("Hudson South", "hudson-south"), ("Gulf Harbors", "gulf-harbors"),
            ("Angeline", "angeline"), ("Beacon Woods", "beacon-woods"), ("Bexley", "bexley"),
            ("Chapel Crossings", "chapel-crossings"), ("Connerton", "connerton"), ("Epperson Lagoon", "epperson-lagoon"),
            ("Estancia", "estancia"), ("Lake Bernadette", "lake-bernadette"), ("Lake Jovita", "lake-jovita"),
            ("Lake Padgett Estates", "lake-padgett-estates"), ("Lexington Oaks", "lexington-oaks"),
            ("Meadow Pointe", "meadow-pointe"), ("Oakstead", "oakstead"), ("Richland", "richland"),
            ("Saddlebrook", "saddlebrook"), ("Saint Joseph", "saint-joseph"), ("Seven Hills", "seven-hills"),
            ("Seven Oaks", "seven-oaks"), ("Southern Hills", "southern-hills"), ("Southport Springs", "southport-springs"),
            ("Sterling Hill", "sterling-hill"), ("Union Park", "union-park"), ("WaterGrass", "watergrass"),
            ("Wilderness Lake Preserve", "wilderness-lake-preserve"), ("Wiregrass Ranch", "wiregrass-ranch"),
        ],
        copy=dict(
            hero_lead="Residential &amp; commercial fence installation built on quality, trust, and proven results. Vinyl, wood, aluminum, chain link, composite &amp; steel — installed, repaired, and maintained by a locally owned Tampa Bay team.",
            why_local=("Family Owned &amp; Locally Operated", "76 FENCE Lutz is owned and run by Tom &amp; Kate Donnelly, right here in the Tampa Bay area."),
            about_lead="76 FENCE Lutz is a locally owned and operated fence company, proudly part of the national 76 FENCE network.",
            about_story=[
                "76 FENCE Lutz brings the training, purchasing power, and manufacturer relationships of the national 76 FENCE network to a business that's owned and run right here in the Tampa Bay area. The 76 FENCE name is a nod to 1776 — American craftsmanship, straightforward dealing, and standing behind the work.",
                "We install and repair fencing for homeowners, HOAs, and businesses across Lutz and the surrounding communities, and we help with permit diagrams, the installation, and anything that needs fixing down the road.",
                "Much of that work is replacement. When a fence has leaned, rotted or faded past saving, we take the old one down, cart it away and put up the new one, so you're not hiring one crew to tear out and another to build.",
            ],
            service_areas_meta="See every city and community 76 FENCE Lutz serves near Lutz, FL, including Land O' Lakes, Wesley Chapel, Odessa, New Port Richey, and more.",
            faq_lead="Answers to the questions we hear most from Lutz-area homeowners and businesses.",
            local_section=None,
            local_faqs=[
                ("Can you take out my old fence before you put in the new one?",
                 "Yes. Taking down the existing fence and getting rid of it is part of most of our jobs, and it's spelled out on your written estimate so you know exactly what's covered."),
            ],
            town_intros=[
                "When you're ready to add a fence in {town}, you want a contractor who shows up, knows the local rules, and builds something that holds up to Florida weather for years to come. That's what {brand} does for homeowners and businesses across {town} every week.",
                "Looking for a fence company near {town}, {state}? {brand} installs and repairs residential and commercial fencing throughout {town} and the surrounding {region} area, with free estimates and no pressure.",
                "{brand} is proud to serve {town} with professional fence installation, repair, and maintenance — from a simple backyard privacy fence to a full commercial security perimeter.",
                "Homeowners and businesses in {town} trust {brand} for fence installation because we help with the permit drawings, do the install, and come back for anything that needs fixing down the road.",
            ],
            town_why=[
                "We're locally owned and operated, backed by the training and manufacturer relationships of the national {brand} network — so you get big-company buying power with small-business accountability.",
                "Every {town} estimate is free, and every installation is backed by the manufacturer's warranty plus our own <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we give you a fence diagram to submit if your {town} project needs a permit.",
            ],
            town_permit=[
                "Whether your fence needs a local permit depends on your address, the height and material, and where it goes. If your property has a pool, your fence or gate also needs to meet Florida's residential pool safety barrier law. {town} homeowners submit the permit themselves, and we give you a fence diagram to go with it.",
                "If you're part of an HOA in {town}, your community likely requires board approval before installation — we're happy to help put together what your HOA needs to review your project.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ brooksvillefence.com
    "brooksvillefence.com": dict(
        out_dir=REPOS / "brooksvillefencecom",
        content="brooksville",  # own wording + theme: content/brooksville.py
        site=dict(
            name="Brooksville Fence",
            full_brand="76 FENCE Tampa",
            brand_sub="Brooksville &amp; Hernando County",
            phone="813-669-4555",
            phone_tel="+18136694555",
            city="Brooksville",
            region="Hernando County",
            domain="brooksvillefence.com",
            map_embed="https://www.google.com/maps?q=Brooksville,+FL&output=embed",
        ),
        towns=[
            ("Brooksville", "brooksville"), ("Weeki Wachee", "weeki-wachee"),  # Spring Hill -> springhillfences.com
            ("Ridge Manor", "ridge-manor"), ("Nobleton", "nobleton"), ("Masaryktown", "masaryktown"),
            ("Hernando Beach", "hernando-beach"), ("Shady Hills", "shady-hills"),
            # Dade City, San Antonio -> dadecityfencing.com
        ],
        copy=dict(
            hero_lead="Fence installation for Brooksville's acreage, hills, and neighborhoods — privacy, farm, pool, and security fencing in vinyl, wood, aluminum, chain link, and steel, installed and backed by the 76 FENCE Tampa team.",
            why_local=("Owner-Operated, Hernando County Crews", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly, and our crews work Brooksville, Spring Hill, and the rest of Hernando County every week."),
            about_lead="Brooksville Fence is the Hernando County home of 76 FENCE Tampa — the same owner-operated team, focused on Brooksville and its neighbors.",
            about_story=[
                "Brooksville Fence is part of 76 FENCE Tampa, the locally owned 76 FENCE location run by Tom &amp; Kate Donnelly. We started in the Tampa Bay suburbs and now build fences across Brooksville, Spring Hill, and the rest of Hernando County — with the training, purchasing power, and manufacturer relationships of the national 76 FENCE network behind every job.",
                "Brooksville properties aren't typical suburban lots. Rolling terrain, larger acreage, and rock close to the surface all change how a fence goes in, so we plan post depth, grade changes, and gate placement on site instead of quoting from a template.",
            ],
            service_areas_meta="76 FENCE Tampa builds fences across Brooksville and Hernando County, including Spring Hill, Weeki Wachee, Ridge Manor, Nobleton, and Masaryktown.",
            faq_lead="Answers to the questions we hear most from Brooksville and Hernando County property owners.",
            local_section=dict(
                eyebrow="Built for Brooksville",
                title="Fencing for Hernando County Properties",
                intro="From downtown Brooksville to acreage along the Brooksville Ridge, local properties ask more of a fence than a standard backyard does.",
                cards=[
                    ("Acreage &amp; Farm Fencing", "Split rail, ranch-style wood, and wire-mesh combinations to mark property lines, keep animals in, and cover long runs without breaking the budget."),
                    ("Hills &amp; Grade Changes", "On sloped lots we step or rack panels to follow the ground, so there are no big gaps under the fence and no crooked lines on top."),
                    ("Rock &amp; Soil", "Where rock sits close to the surface, we plan post depth and footings on site so posts are set solid the first time."),
                    ("Pools &amp; Code", "Aluminum and vinyl pool enclosures with self-closing, self-latching gates built to Florida's pool barrier requirements."),
                ],
            ),
            local_faqs=[
                ("Do you install fencing on acreage and farm properties around Brooksville?",
                 "Yes. We build split rail, ranch-style wood, and wire-mesh fencing for larger Hernando County properties, and we'll walk the property line with you to plan corners, gates, and access for equipment."),
                ("Do I need a permit for a fence in Brooksville or Hernando County?",
                 "It depends on your address. The City of Brooksville has its own fence rules. In unincorporated Hernando County, a permit is required for fences 7 feet or taller, and shorter ones still have to follow the county's height and placement rules. A fence that's part of a pool barrier has to meet Florida's pool law. We check the requirements for your address. If a permit is needed, the owner submits it, and we provide the fence diagram."),
                ("Can you build a fence on a sloped or hilly lot?",
                 "Yes. Depending on the material, we step the panels down the slope or rack them to follow the grade, and we set posts to match the terrain so the fence stays straight and secure."),
            ],
            town_intros=[
                "Planning a fence in {town}? {brand} builds privacy, pool, farm, and security fencing across {town} and the rest of {region}, and we quote every job on site — not from a price sheet.",
                "{town} homeowners call {brand} when they want the fence done right the first time: permit rules checked, posts set for the ground they're going into, and a crew that cleans up before it leaves.",
                "From small backyards to multi-acre lots, {brand} installs and repairs fencing throughout {town}. Tell us what you need to keep in, keep out, or keep private, and we'll recommend the material that fits.",
            ],
            town_why=[
                "{brand} is owner-operated by Tom &amp; Kate Donnelly and backed by the national {brand} network, so {town} customers get a local point of contact with national buying power.",
                "Every {town} estimate is free, and every installation comes with the manufacturer's warranty plus our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
                "We serve communities in Hernando, Pasco, Hillsborough, Pinellas, and Polk counties and are licensed and insured, and we check the permit requirements for your {town} address before we quote — no surprises on install day.",
            ],
            town_permit=[
                "Fence rules in {region} depend on whether your property is inside city limits, in a deed-restricted neighborhood, or on rural land. We check which rules apply to your {town} project and give you the fence diagram to submit for a permit or HOA review.",
                "If you have a pool, your fence or gate may be part of the required pool barrier under Florida code. We build {town} pool enclosures with self-closing, self-latching gates that meet it.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ northtampafencing.com
    "northtampafencing.com": dict(
        out_dir=REPOS / "northtampafencingcom",
        content="northtampa",  # own wording + theme: content/northtampa.py
        site=dict(
            name="North Tampa Fencing",
            full_brand="76 FENCE Tampa",
            brand_sub="New Tampa &amp; North Tampa",
            phone="813-669-4555",
            phone_tel="+18136694555",
            city="North Tampa",
            region="Tampa Bay",
            domain="northtampafencing.com",
            map_embed="https://www.google.com/maps?q=New+Tampa,+Tampa,+FL&output=embed",
        ),
        towns=[
            ("New Tampa", "new-tampa"), ("Tampa Palms", "tampa-palms"), ("Hunter's Green", "hunters-green"),
            ("Cross Creek", "cross-creek"), ("K-Bar Ranch", "k-bar-ranch"),  # Temple Terrace -> templeterracefence.com
            ("Lutz", "lutz"),  # Carrollwood moved to carrollwoodfence.com (one site per town)
        ],
        copy=dict(
            hero_lead="Fence installation for New Tampa, Tampa Palms, Temple Terrace, and North Tampa neighborhoods — HOA-ready privacy, pool, and decorative fencing from the owner-operated 76 FENCE Tampa team.",
            why_local=("Owner-Operated, North Tampa Based", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly, and North Tampa is our home turf — New Tampa, Tampa Palms, and the neighborhoods around them."),
            about_lead="North Tampa Fencing is 76 FENCE Tampa's team for New Tampa and North Tampa — owner-operated, and backed by the national 76 FENCE network.",
            about_story=[
                "North Tampa Fencing is part of 76 FENCE Tampa, the locally owned 76 FENCE location run by Tom &amp; Kate Donnelly. We install and repair fencing across New Tampa, Tampa Palms, Hunter's Green, Temple Terrace, and the rest of North Tampa, with the training and manufacturer relationships of the national 76 FENCE network behind every job.",
                "Most North Tampa neighborhoods are planned communities with architectural review, and many homes back up to preserves, ponds, or golf courses. We help you pick a style your HOA will approve, prepare the drawing you submit, and build to the lot you actually have.",
            ],
            service_areas_meta="76 FENCE Tampa installs fences across New Tampa and North Tampa, including Tampa Palms, Hunter's Green, Cross Creek, K-Bar Ranch, and Temple Terrace.",
            faq_lead="Answers to the questions we hear most from New Tampa and North Tampa homeowners.",
            local_section=dict(
                eyebrow="Built for North Tampa",
                title="Fencing for New Tampa &amp; North Tampa Homes",
                intro="Planned communities, conservation lots, and pools are the norm here, and each one changes what the right fence looks like.",
                cards=[
                    ("HOA &amp; ARC Approval", "We help you choose a style, height, and color your association allows, and prepare the drawings and product sheets your architectural review committee asks for."),
                    ("Preserve &amp; Pond Lots", "Aluminum and other open styles keep the view on lots that back up to preserves, ponds, and golf courses, while still securing the yard."),
                    ("Pool Enclosures", "Pool barriers with self-closing, self-latching gates built to Florida's pool code, in aluminum, vinyl, or steel."),
                    ("Privacy Where You Need It", "Vinyl and wood privacy fencing for side yards and homes close to the street or the neighbors."),
                ],
            ),
            local_faqs=[
                ("Do I need HOA approval for a fence in New Tampa?",
                 "Almost always. Most New Tampa and North Tampa neighborhoods — including Tampa Palms, Hunter's Green, Cross Creek, and K-Bar Ranch — have architectural review. We'll help you pick an approvable design and prepare what your committee needs."),
                ("Do I need a permit for a fence in Tampa?",
                 "It depends on your address. Tampa, Temple Terrace and unincorporated Hillsborough County each set their own rules. Temple Terrace requires a permit, and the county exempts wood, PVC and chain link fences. We confirm the rules for your address and give you a fence diagram to submit if a permit is needed."),
                ("What fence works best for a home that backs up to a preserve or pond?",
                 "Aluminum is the most popular choice, because it secures the yard without blocking the view, and it's often what HOAs require on water and preserve lots. We'll also check for easements and setbacks before we lay out the line."),
            ],
            town_intros=[
                "Getting a fence in {town} usually starts with your HOA. {brand} helps {town} homeowners pick an approvable design, provides the drawings for your HOA and permit, and builds it right.",
                "{brand} installs privacy, pool, and decorative fencing across {town} and the rest of North Tampa, with free on-site estimates from the owners' own team.",
                "Whether your {town} home backs up to a preserve, a pond, or the neighbors, {brand} will recommend a fence that fits the lot, the HOA rules, and your budget.",
            ],
            town_why=[
                "{brand} is owner-operated by Tom &amp; Kate Donnelly and backed by the national {brand} network — a local team you can reach, with national buying power.",
                "Every {town} estimate is free, and every installation comes with the manufacturer's warranty plus our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we confirm {town} permit and HOA requirements before install day.",
            ],
            town_permit=[
                "Fence permits around {town} depend on whether you're in the City of Tampa, Temple Terrace, or unincorporated Hillsborough County. We check your address and give you the fence diagram if you need to submit a permit.",
                "If you have a pool, your fence or gate may count as the required pool barrier under Florida code. We build {town} pool enclosures with self-closing, self-latching gates that meet it.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ carrollwoodfence.com (FL46)
    "carrollwoodfence.com": dict(
        out_dir=REPOS / "carrollwoodfencecom",
        content="carrollwood",
        site=dict(
            name="Carrollwood Fence", full_brand="76 FENCE Tampa", brand_sub="Carrollwood &amp; Northdale",
            phone="813-669-4555", phone_tel="+18136694555", city="Carrollwood", region="Northwest Hillsborough",
            domain="carrollwoodfence.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Carrollwood,+Tampa,+FL&output=embed",
        ),
        towns=[("Carrollwood", "carrollwood"), ("Carrollwood Village", "carrollwood-village"),
               ("Northdale", "northdale"), ("Lake Magdalene", "lake-magdalene")],
        copy=dict(
            hero_lead="Replacement and new fencing for Carrollwood's established neighborhoods.",
            why_local=("Owner-Operated", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly."),
            about_lead="Carrollwood Fence is part of 76 FENCE Tampa.",
            about_story=["Carrollwood Fence is part of 76 FENCE Tampa."],
            service_areas_meta="Fence installation in Carrollwood, Carrollwood Village, Northdale, and Lake Magdalene from 76 FENCE Tampa.",
            faq_lead="Answers for Carrollwood and Northdale homeowners.",
            local_section=None, local_faqs=[],
            town_intros=[
                "Many {town} homes have had the same fence since the house was built, and plenty of them are due. {brand} replaces tired wood fences and builds new ones across {town}, with the old fence hauled away as part of the job.",
                "{brand} works in {town} every week — swapping out leaning wood for vinyl, enclosing pools, and adding gates where families need them.",
                "From lakefront lots to cul-de-sac backyards, {brand} builds fences that suit {town}'s established streets and mature trees.",
                "If you live in {town}, you're likely dealing with an older fence, big oaks, and a backyard pool. {brand} plans around all three.",
            ],
            town_why=[
                "{brand} is owner-run by Tom &amp; Kate Donnelly, so {town} customers deal directly with the people responsible for the work.",
                "Every {town} installation carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> on top of the manufacturer's material warranty.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we provide the fence diagram when a {town} project needs a Hillsborough County permit.",
            ],
            town_permit=[
                "{town} is in unincorporated Hillsborough County, where wood, PVC and chain link fences are on the county's permit-exempt list. Zoning rules still apply, so we check the requirements for your address.",
                "Deed-restricted sections of {town} can have their own rules on fence height and style. We'll help you check before you choose a design.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ westchasefence.com (FL46)
    "westchasefence.com": dict(
        out_dir=REPOS / "westchasefencecom",
        content="westchase",
        site=dict(
            name="Westchase Fence", full_brand="76 FENCE Tampa", brand_sub="Westchase &amp; Citrus Park",
            phone="813-669-4555", phone_tel="+18136694555", city="Westchase", region="Northwest Tampa",
            domain="westchasefence.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Westchase,+Tampa,+FL&output=embed",
        ),
        towns=[("Westchase", "westchase"), ("Citrus Park", "citrus-park"),
               ("Town 'n' Country", "town-n-country"), ("Egypt Lake-Leto", "egypt-lake-leto")],
        copy=dict(
            hero_lead="Fences designed to pass architectural review in Westchase and northwest Tampa.",
            why_local=("Owner-Operated", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly."),
            about_lead="Westchase Fence is part of 76 FENCE Tampa.",
            about_story=["Westchase Fence is part of 76 FENCE Tampa."],
            service_areas_meta="Fence installation in Westchase, Citrus Park, Town 'n' Country, and Egypt Lake-Leto from 76 FENCE Tampa.",
            faq_lead="Answers for Westchase and northwest Tampa homeowners.",
            local_section=None, local_faqs=[],
            town_intros=[
                "In {town}, a fence usually has to look right to the neighbors and to the association before it ever goes in. {brand} designs with those rules in mind from the first visit.",
                "{brand} installs vinyl, aluminum, and wood fencing throughout {town}, with clear written proposals and a crew that respects your landscaping.",
                "Whether it's a pool enclosure, a privacy run along the back line, or a new gate, {brand} handles {town} fence projects from design to cleanup.",
                "{town} homeowners choose {brand} for straightforward pricing, approval help, and a workmanship warranty that runs well beyond the install.",
            ],
            town_why=[
                "{brand} is owner-operated by Tom &amp; Kate Donnelly — {town} customers have a direct line to the owners.",
                "Every {town} project includes our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> and the manufacturer's material warranty.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we give you the diagram to submit when a {town} fence needs a permit.",
            ],
            town_permit=[
                "Most of {town} sits in unincorporated Hillsborough County, so permits go through the county; parts of the area fall inside Tampa city limits. We confirm which applies to your address.",
                "If your {town} neighborhood has an association, we'll help assemble what its review committee needs — style, height, color, and a site plan.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ southtampafence.com (FL43)
    "southtampafence.com": dict(
        out_dir=REPOS / "southtampafencecom",
        content="southtampa",
        site=dict(
            name="South Tampa Fence", full_brand="76 FENCE Tampa", brand_sub="South Tampa",
            phone="813-669-4555", phone_tel="+18136694555", city="South Tampa", region="Tampa",
            domain="southtampafence.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=South+Tampa,+Tampa,+FL&output=embed",
        ),
        towns=[("Hyde Park", "hyde-park"), ("Palma Ceia", "palma-ceia"), ("Davis Islands", "davis-islands"),
               ("Bayshore Beautiful", "bayshore-beautiful"), ("Ballast Point", "ballast-point"),
               ("Westshore", "westshore"), ("Port Tampa", "port-tampa")],
        copy=dict(
            hero_lead="Fencing for South Tampa's bungalows, courtyards, and bayside homes.",
            why_local=("Owner-Operated", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly."),
            about_lead="South Tampa Fence is part of 76 FENCE Tampa.",
            about_story=["South Tampa Fence is part of 76 FENCE Tampa."],
            service_areas_meta="Fence installation across South Tampa: Hyde Park, Palma Ceia, Davis Islands, Bayshore Beautiful, Ballast Point, Westshore, and Port Tampa.",
            faq_lead="Answers for South Tampa homeowners.",
            local_section=None, local_faqs=[],
            town_intros=[
                "{town} lots are compact and close together, so every foot of fence matters. {brand} designs fencing that adds privacy without overwhelming the house.",
                "{brand} builds courtyard, pool, and privacy fencing in {town}, matched to the character of the home and the street.",
                "In {town}, a fence is often the first thing people see from the sidewalk. {brand} helps you choose a style that suits the architecture.",
                "From alley-side privacy to decorative front-yard fencing, {brand} handles {town} projects with care for older homes and established landscaping.",
            ],
            town_why=[
                "{brand} is owner-operated by Tom &amp; Kate Donnelly, so your {town} project has a direct line to the owners.",
                "Every {town} fence carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> plus the manufacturer's material warranty.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we draw the fence diagram you submit for a City of Tampa permit on {town} projects.",
            ],
            town_permit=[
                "{town} is inside Tampa city limits, so the city's fence rules apply, and homes in local historic districts can need historic preservation review as well. We check your address before we quote.",
                "Near the bay, salt air is hard on bare steel, so we usually recommend aluminum or vinyl for {town} homes close to the water.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ starkeyfence.com (FL44)
    "starkeyfence.com": dict(
        out_dir=REPOS / "starkeyfencecom",
        content="starkey",
        site=dict(
            name="Starkey Fence", full_brand="76 FENCE Tampa", brand_sub="Starkey Ranch &amp; Odessa",
            phone="813-669-4555", phone_tel="+18136694555", city="Starkey Ranch", region="Odessa and Trinity",
            domain="starkeyfence.com",
            map_embed="https://www.google.com/maps?q=Starkey+Ranch,+Odessa,+FL&output=embed",
        ),
        towns=[("Starkey Ranch", "starkey-ranch"), ("Odessa", "odessa"), ("Keystone", "keystone"),
               ("Cheval", "cheval"), ("Trinity", "trinity")],
        copy=dict(
            hero_lead="Fencing for Starkey Ranch families, Odessa acreage, and Trinity neighborhoods.",
            why_local=("Owner-Operated", "76 FENCE Tampa is owned and run by Tom &amp; Kate Donnelly."),
            about_lead="Starkey Fence is part of 76 FENCE Tampa.",
            about_story=["Starkey Fence is part of 76 FENCE Tampa."],
            service_areas_meta="Fence installation in Starkey Ranch, Odessa, Keystone, Cheval, and Trinity from 76 FENCE Tampa.",
            faq_lead="Answers for Starkey Ranch, Odessa, and Trinity homeowners.",
            local_section=None, local_faqs=[],
            town_intros=[
                "Families in {town} want a backyard where kids and dogs can play safely. {brand} builds fences that do that job and fit the neighborhood's look.",
                "{brand} installs fencing across {town} — from new-construction backyards to larger lots that need longer runs and wider gates.",
                "Whether your {town} home is brand new or well established, {brand} will help you pick a fence that suits the lot, the rules, and your budget.",
                "{town} homeowners call {brand} for pet-friendly, pool-safe, low-maintenance fencing installed by the owners' own team.",
            ],
            town_why=[
                "{brand} is owner-operated by Tom &amp; Kate Donnelly, so {town} customers reach the people accountable for the work.",
                "Every {town} installation includes our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> and the manufacturer's material warranty.",
                "We serve communities in Hillsborough, Pasco, Hernando, Pinellas, and Polk counties and are licensed and insured, and we provide the fence diagram for permits on {town} projects.",
            ],
            town_permit=[
                "Depending on the address, {town} projects go through Pasco County or Hillsborough County permitting. We confirm which applies and give you the fence diagram to submit.",
                "Many {town} neighborhoods have an HOA with fence standards. We'll help you gather what the review committee needs before we schedule the install.",
            ],
        ),
    ),

    # ------------------------------------------------------------------ wesleychapelfencing.com (FL42)
    "wesleychapelfencing.com": dict(
        out_dir=REPOS / "wesleychapelfencingcom",
        content="wesleychapel",
        site=dict(
            name="Wesley Chapel Fencing", full_brand="76 FENCE Tampa", brand_sub="Wesley Chapel &amp; Wiregrass",
            phone="813-669-4555", phone_tel="+18136694555", city="Wesley Chapel", region="Pasco County",
            domain="wesleychapelfencing.com",
            map_embed="https://www.google.com/maps?q=Wesley+Chapel,+FL&output=embed",
        ),
        towns=wesleychapel.TOWNS,
        copy=wesleychapel.COPY,
    ),

    # ------------------------------------------------------------------ springhillfences.com (FL42)
    "springhillfences.com": dict(
        out_dir=REPOS / "springhillfencescom",
        content="springhill",
        site=dict(
            name="Spring Hill Fences", full_brand="76 FENCE Tampa", brand_sub="Spring Hill &amp; West Hernando",
            phone="813-669-4555", phone_tel="+18136694555", city="Spring Hill", region="Hernando County",
            domain="springhillfences.com",
            map_embed="https://www.google.com/maps?q=Spring+Hill,+FL&output=embed",
        ),
        towns=springhill.TOWNS,
        copy=springhill.COPY,
    ),

    # ------------------------------------------------------------------ brandonfencing.com (FL47)
    "brandonfencing.com": dict(
        out_dir=REPOS / "brandonfencingcom",
        content="brandon",
        site=dict(
            name="Brandon Fencing", full_brand="76 FENCE Tampa", brand_sub="Brandon &amp; Seffner",
            phone="813-669-4555", phone_tel="+18136694555", city="Brandon", region="East Hillsborough",
            domain="brandonfencing.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Brandon,+FL&output=embed",
        ),
        towns=brandon.TOWNS,
        copy=brandon.COPY,
    ),

    # ------------------------------------------------------------------ valricofence.com (FL47)
    "valricofence.com": dict(
        out_dir=REPOS / "valricofencecom",
        content="valrico",
        site=dict(
            name="Valrico Fence", full_brand="76 FENCE Tampa", brand_sub="Valrico, Bloomingdale &amp; Dover",
            phone="813-669-4555", phone_tel="+18136694555", city="Valrico", region="East Hillsborough",
            domain="valricofence.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Valrico,+FL&output=embed",
        ),
        towns=valrico.TOWNS,
        copy=valrico.COPY,
    ),

    # ------------------------------------------------------------------ zephyrhillsfencing.com (FL40/FL42)
    "zephyrhillsfencing.com": dict(
        out_dir=REPOS / "zephyrhillsfencingcom",
        content="zephyrhills",
        site=dict(
            name="Zephyrhills Fencing", full_brand="76 FENCE Tampa", brand_sub="Zephyrhills &amp; East Pasco",
            phone="813-669-4555", phone_tel="+18136694555", city="Zephyrhills", region="East Pasco",
            domain="zephyrhillsfencing.com",
            map_embed="https://www.google.com/maps?q=Zephyrhills,+FL&output=embed",
        ),
        towns=zephyrhills.TOWNS,
        copy=zephyrhills.COPY,
    ),

    # ------------------------------------------------------------------ dadecityfencing.com (FL40/FL42)
    "dadecityfencing.com": dict(
        out_dir=REPOS / "dadecityfencingcom",
        content="dadecity",
        site=dict(
            name="Dade City Fencing", full_brand="76 FENCE Tampa", brand_sub="Dade City &amp; San Antonio",
            phone="813-669-4555", phone_tel="+18136694555", city="Dade City", region="East Pasco",
            domain="dadecityfencing.com",
            map_embed="https://www.google.com/maps?q=Dade+City,+FL&output=embed",
        ),
        towns=dadecity.TOWNS,
        copy=dadecity.COPY,
    ),

    # ------------------------------------------------------------------ plantcityfences.com
    "plantcityfences.com": dict(
        out_dir=REPOS / "plantcityfencescom",
        content="plantcity",
        site=dict(
            name="Plant City Fences", full_brand="76 FENCE Tampa", brand_sub="Plant City &amp; East Hillsborough",
            phone="813-669-4555", phone_tel="+18136694555", city="Plant City", region="East Hillsborough",
            domain="plantcityfences.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Plant+City,+FL&output=embed",
        ),
        towns=plantcity.TOWNS,
        copy=plantcity.COPY,
    ),

    # ------------------------------------------------------------------ riverviewfences.com
    "riverviewfences.com": dict(
        out_dir=REPOS / "riverviewfencescom",
        content="riverview",
        site=dict(
            name="Riverview Fences", full_brand="76 FENCE Tampa", brand_sub="Riverview &amp; South Hillsborough",
            phone="813-669-4555", phone_tel="+18136694555", city="Riverview", region="South Hillsborough",
            domain="riverviewfences.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Riverview,+FL&output=embed",
        ),
        towns=riverview.TOWNS,
        copy=riverview.COPY,
    ),

    # ------------------------------------------------------------------ fishhawkfencing.com
    "fishhawkfencing.com": dict(
        out_dir=REPOS / "fishhawkfencingcom",
        content="fishhawk",
        site=dict(
            name="FishHawk Fencing", full_brand="76 FENCE Tampa", brand_sub="FishHawk Ranch &amp; Lithia",
            phone="813-669-4555", phone_tel="+18136694555", city="FishHawk", region="Southeast Hillsborough",
            domain="fishhawkfencing.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=FishHawk+Ranch,+Lithia,+FL&output=embed",
        ),
        towns=fishhawk.TOWNS,
        copy=fishhawk.COPY,
    ),

    # ------------------------------------------------------------------ templeterracefence.com
    "templeterracefence.com": dict(
        out_dir=REPOS / "templeterracefencecom",
        content="templeterrace",
        site=dict(
            name="Temple Terrace Fence", full_brand="76 FENCE Tampa", brand_sub="Temple Terrace &amp; Thonotosassa",
            phone="813-669-4555", phone_tel="+18136694555", city="Temple Terrace", region="Northeast Hillsborough",
            domain="templeterracefence.com",
            google="https://www.google.com/maps/place/?q=place_id:ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_review="https://search.google.com/local/writereview?placeid=ChIJuzwBA_LBwogRkPxdIZWDIZw",
            google_office="Tampa",
            map_embed="https://www.google.com/maps?q=Temple+Terrace,+FL&output=embed",
        ),
        towns=templeterrace.TOWNS,
        copy=templeterrace.COPY,
    ),
}

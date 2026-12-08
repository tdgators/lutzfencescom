# -*- coding: utf-8 -*-
"""templeterracefence.com — its own look and its own words.

Voice: "respect the street," combined with the owner's framing, "rejuvenate the look with a new
fence." Temple Terrace is a small incorporated city on the Hillsborough River, planned in the 1920s,
with early Mediterranean Revival homes, later houses from many decades, mature oaks, river lots and
the USF area next door. Much of the work here is replacement: the tired fence comes down and leaves
on our truck, and the new one is chosen to suit the house and the block. The angle is a fence that
freshens how an older property reads from the sidewalk while being a good neighbor: proportion and
style matched to the house, posts placed around big roots, river slopes handled honestly, and the
neighbors' side considered. Calm, observant, a little civic-minded. Not South Tampa's bungalows and
courtyards, not Carrollwood's established-suburb replacement, not North Tampa's refined HOA tone,
not Brandon's straight answers, not Riverview's first-time-buyer guide.

Permits: Temple Terrace and Riverhills are inside the City of Temple Terrace; Temple Crest is in the
City of Tampa; University and Thonotosassa are unincorporated Hillsborough County CDPs. Both
town_permit lines are written to fit any of them. Wording stays hedged: "we check your address and
handle any permit that's needed." No official City of Temple Terrace fence rule was found (only a
third-party summary), so none is cited. No local historic district with design review was verified,
so historic review is not mentioned. Golf is not mentioned. Never name manufacturers, quote prices,
or claim years, job counts or response times.

Sources checked Dec 2026:
- Temple Terrace (Wikipedia): founded 1920, incorporated May 28, 1925; planned in the 1920s; early
  houses and public buildings by M. Leo Elliott (1921) and residences by Dwight James Baum (1926);
  Hillsborough River flows through its eastern and southern parts; Florida College occupies some of
  its oldest buildings. Mediterranean Revival style of the early homes: Tampa Bay History Center,
  Creative Loafing (cltampa.com) and the city's downtown CRA overlay design guidelines.
- Riverhills: Riverhills Drive and Riverhills Park (boardwalk, playground, boat ramp on the
  Hillsborough River), Temple Terrace 33617 (Patch Temple Terrace, Florida Birding Trail,
  neighborhoods.com). Wikipedia notes the name comes from the Riverhills game preserve that predated
  the city. Not the River Hills golf community in Valrico (valricofence.com).
- Temple Crest (Wikipedia): City of Tampa neighborhood west of Temple Terrace, between 30th Street,
  Busch Boulevard and the Hillsborough River; part of the old Riverhills Ranch; annexed into Tampa 1961.
- University (Wikipedia): unincorporated CDP in Hillsborough County; USF lies just southeast of it,
  within Tampa city limits.
- Thonotosassa (Wikipedia): CDP in northeastern Hillsborough County; I-75 forms its western edge,
  I-4 its southern edge, the Hillsborough River its northern edge. Lake Thonotosassa (Wikipedia):
  839 acres, named for the community."""
from new_pages import POOL_LAW, POOL_FEATURES

LAW = f'<a href="{POOL_LAW}" target="_blank" rel="noopener">Fla. Stat. 515.29</a>'
FEAT = f'<a href="{POOL_FEATURES}" target="_blank" rel="noopener">Fla. Stat. 515.27</a>'

# Mixed jurisdictions (City of Temple Terrace, City of Tampa, Hillsborough County), so neither
# town_permit line names a single authority; order here is free.
TOWNS = [
    ("Temple Terrace", "temple-terrace"), ("Riverhills", "riverhills"), ("Temple Crest", "temple-crest"),
    ("University Area", "university-area"), ("Thonotosassa", "thonotosassa"),
]

AREA_LIST = "Temple Terrace, Riverhills, Temple Crest, the University area near USF, and Thonotosassa"

LOCAL_SECTION = dict(
    eyebrow="Respect the Street",
    title="What We Look at Before Recommending a Fence",
    intro="In a city this old, a new fence is part of the streetscape the day it goes up. These are the things we study on the walk-around, long before any material gets picked.",
    cards=[
        ("The House Behind It", "A stucco home with arched windows, a 1950s ranch and a newer two-story each ask for a different height, color and picket rhythm. We fit the fence to the architecture rather than the other way around."),
        ("The Oaks Overhead", "Big live oaks spread their roots well past the drip line. We move a post a few inches, bridge a root, or bend the layout before we would cut into a tree that shades the whole block."),
        ("The Drop to the River", "Lots near the Hillsborough River can fall away toward the water. We step panels down the grade, keep the bottom edge tight, and keep an eye on where rainwater wants to go."),
        ("The People Next Door", "Your fence is their view too. We talk about which face shows outward, where shared lines run, and how the work day will affect them."),
    ],
)

COPY = dict(
    hero_lead="Much of what we do in Temple Terrace is replacement: the weathered fence comes down and leaves with us, and a new one goes up that suits the house, the oaks and the street.",
    why_local=("A Fresh Fence That Fits the Block", "Tom &amp; Kate Donnelly own 76 FENCE Tampa. In Temple Terrace they plan each fence to brighten the property while staying in keeping with the homes around it."),
    about_lead="Temple Terrace Fence is the northeast Hillsborough name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly.",
    about_story=[
        "Temple Terrace Fence is how 76 FENCE Tampa works along the Hillsborough River, from the older streets of Temple Terrace out to Thonotosassa. Tom &amp; Kate Donnelly own the business.",
        "Many calls here start with a fence that has simply aged out. We remove it, cart it off, and put up a replacement that gives the whole place a lift.",
    ],
    service_areas_meta=f"Temple Terrace Fence by 76 FENCE Tampa replaces worn fences and installs privacy, decorative, pool and rental-property fencing in {AREA_LIST}.",
    faq_lead="What Temple Terrace homeowners and landlords ask us about swapping out an old fence, mature trees, river lots, pools and permits.",
    local_section=LOCAL_SECTION,
    local_faqs=[],
    town_intros=[
        "Is the fence around your {town} home gray, leaning or patched in three different boards? {brand} takes the old one down, clears it from the property and builds a replacement that makes the whole lot look cared for again.",
        "Around {town}, {brand} starts every fence by looking up and down the street. The goal is something that suits the house and sits comfortably beside the neighbors' yards.",
        "Oak roots, a slope toward the water, a shared line with the house next door: {brand} plans a {town} fence around what's already there instead of forcing a standard layout onto it.",
        "Owner-occupied or rented, a {town} property is judged first from the sidewalk. {brand} builds fences that hold up to daily use and give the front of the home a cleaner face.",
    ],
    town_why=[
        "Tom &amp; Kate Donnelly own {brand}; the people who walk your {town} lot and price the work are the same people you call if anything needs attention later.",
        "Workmanship on every {town} job is backed by our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>, and materials keep their makers' own coverage.",
        "{brand} is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, and we sort out which government reviews fence work at your {town} address.",
    ],
    town_permit=[
        "Who reviews a fence near {town} depends on which side of a city line the lot sits: the City of Temple Terrace, the City of Tampa, or Hillsborough County. We check your address and handle any permit that's needed.",
        "A mailing address around here doesn't always reveal the jurisdiction, and a pool or a front-yard run can change what's required. For {town} jobs, we check your address and handle any permit that's needed.",
    ],
)

THEME = dict(
    body_class="theme-classic",
    fonts_href="https://fonts.googleapis.com/css2?family=Marcellus&family=Red+Hat+Text:wght@400;500;600;700&display=swap",
    vars={
        "--font-head": "'Marcellus', 'Palatino Linotype', Palatino, Georgia, serif",
        "--font-body": "'Red Hat Text', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif",
        "--head-weight": "400",
        "--head-spacing": ".01em",
        "--accent": "#5a6330",
        "--accent-dark": "#252a12",
        "--eyebrow": "#7d5b2e",
        "--gold": "#b88a42",
        "--alt-bg": "#f4efe4",
        "--hero-eyebrow": "#e4d5a6",
        "--hero-bg": "linear-gradient(130deg, #252a12 0%, #3e4521 50%, #5a6330 100%)",
        "--btn-radius": "2px",
        "--section-pad": "76px",
    },
    hero="split",
    hero_image="hero/southtampa-hero.webp",  # reused from southtampa (AI scenery)
    hero_video="southtampa-hero.mp4",
    home_sections=[
        ("local", False), ("styles", True), ("why", False), ("process", True), ("neighborhoods", False),
        ("warranty", True), ("reviews", False), ("budget", True), ("faq", False), ("areas", True),
    ],
    detail_layout="guide",
    town_sections=["intro", "nearby", "faq", "materials"],
)

LICENSED = "76 FENCE Tampa is licensed in Hillsborough, Pasco, and Hernando counties and fully insured; general liability and workers' compensation policies cover each crew on site."

CONTENT = {
    "labels": {"estimate": "Schedule a Walk-Around", "glance": "Quick Take", "or_call": "or phone", "read_more": "Continue &rarr;",
               "related_materials": "Materials to Consider Alongside", "related_styles": "Looks That Pair Well",
               "related_commercial": "Property &amp; Business Fencing", "related_other": "Other Ways We Help",
               "related_new": "Read Next", "page_faq": "Asked in Temple Terrace",
               "modal_title": "Schedule Your Walk-Around"},
    "trust": [
        ("Licensed, Fully Insured", "Hillsborough, Pasco &amp; Hernando"),
        ("Old Fence Removed", "Taken down and carted away"),
        ("76-Week Warranty", '<a href="warranty.html">On the installation</a>'),
        ("Tom &amp; Kate Donnelly", "Owners, 76 FENCE Tampa"),
    ],
    "reviews": {"picks": ['margarita', 'mike_w', 'angel', 'gooch', 'bethany', 'miguel'],
                "title": "Temple Terrace Fence Reviews",
                "lead": "Google reviews written about 76 FENCE Tampa, the company behind Temple Terrace Fence.",
                "intro": "76 FENCE Tampa maintains one Google Business Profile for the Lutz office and another for the Tampa office, and each shows a 5.0-star rating. We've gathered several here; the rest are on Google.",
                "leave_title": "Is Your New Fence One We Built?",
                "leave_text": "A few words on Google help neighbors along the river decide who to trust with their property. We read each review and thank you for it.",
                "cta_title": "Time to Retire an Old Fence?",
                "cta_sub": "Schedule a walk-around and we'll send the price in writing.",
                "meta_title": "Reviews | Temple Terrace Fence by 76 FENCE Tampa",
                "meta": "Google reviews of 76 FENCE Tampa, which operates Temple Terrace Fence, and a link for adding your own."},
    "financing": {"title": "Spreading Out the Cost of a Temple Terrace Fence",
                  "lead": "Wisetack monthly payments for replacements, pool barriers and new fence lines.",
                  "intro": "Removing an aging fence and building a better one around an older lot can be a sizable project. If monthly payments would suit you, raise Wisetack financing at the walk-around and compare the terms with your written quote before you commit. Financing is subject to credit approval.",
                  "cta_title": "Ask About Wisetack at the Walk-Around",
                  "cta_sub": "Let us know you'd like payment options and we'll send them along with the quote.",
                  "meta_title": "Temple Terrace Fence Financing with Wisetack | Temple Terrace Fence",
                  "meta": "Finance a Temple Terrace fence through Wisetack, subject to credit approval. Bring it up during your free walk-around."},
    "care": {"title": "Keeping a Temple Terrace Fence Looking New",
             "lead": "Shade, leaf litter, roots and river humidity: small habits that protect a fence under big trees.",
             "intro": "Fences under a canopy of oaks age differently from fences in open sun. A few seasonal chores keep a new one looking the way it did on day one.",
             "local": {"title": "Under the Oaks and Near the Water", "paragraphs": [
                 "Leaves and moss pile up along the bottom rail in shady yards and hold moisture against wood and vinyl alike. Rake that strip clear a few times a year, and wash off green film with mild soap before it stains.",
                 "Big trees drop limbs and keep growing roots. After a storm, look along the line for branches resting on panels, and if a post starts to tilt near a large trunk, call us before it pulls the run with it. On lots that slope to the river, check the low end for washed-out soil."]},
             "cta_title": "Panel Cracked or Post Tipping?",
             "cta_sub": "We fix fences around Temple Terrace and Thonotosassa, including ones another company built.",
             "meta_title": "Fence Care for Temple Terrace Homes | Temple Terrace Fence",
             "meta": "Upkeep tips for fences in shady, oak-covered and riverside Temple Terrace yards: clearing leaf litter, washing off mildew and watching posts near big trees."},
    "footer_about": f"Temple Terrace Fence (templeterracefence.com) is the Temple Terrace website of 76 FENCE Tampa, part of the national 76 FENCE network. We replace and install fences in {AREA_LIST}.",
    "cta": {"title": "Ready to Freshen Up the Property?", "sub": "Schedule a free walk-around anywhere near Temple Terrace. We'll look at the house, the trees and the line, then send a written quote."},
    "warranty_box": {
        "eyebrow": "Standing Behind the Build",
        "title": "Our Work Is Covered for 76 Weeks",
        "text": "The {issuer} {name} begins when your fence is finished and runs {weeks} weeks, {approx}. If {context} develops a problem traced to how it was installed in that period, say a post that works loose or a gate that no longer meets its latch, we return and set it right without charge. The materials themselves are warranted separately by whoever manufactured them.",
    },
    "hoa_guide": {
        "title": "Fence Approval Around Temple Terrace",
        "lead": "Some lots here answer to an association or deed restriction, and many don't. How to find out, and what a reviewer wants to see.",
        "intro": "A lot of Temple Terrace homes sit on older streets with no active association, while newer pockets and townhome communities nearby often have one. Before replacing a fence, it's worth ten minutes to confirm which situation you're in.",
        "local": {
            "title": "Checking Before a Replacement",
            "paragraphs": [
                "Look through your closing paperwork for recorded restrictions and ask any association or management company for its current fence standards. Rules can change after you buy, and a like-for-like swap may still need sign-off if the height, color or material changes.",
                "Where review applies, we put together a marked-up survey, a product sheet and a photo of the existing fence so the reviewer can see exactly what's changing. On lots where no association exists, the conversation is mostly with the neighbors, and we're glad to help with that too.",
            ],
        },
        "cta_title": "Need a Packet for the Reviewer?",
        "cta_sub": "We'll assemble the drawing and product details and set your install date once approval is in hand.",
        "meta_title": "HOA &amp; Deed Restriction Fence Approval in Temple Terrace | Temple Terrace Fence",
        "meta": "How Temple Terrace-area owners can tell whether an association or deed restriction reviews a fence, and what to submit before replacing one.",
    },

    # ------------------------------------------------------------------ homepage
    "home": {
        "meta_title": "Temple Terrace Fence | Fence Company in Temple Terrace, FL — 76 FENCE Tampa",
        "meta_description": "Old fence removed and replaced, plus privacy, decorative, pool and rental fencing for Temple Terrace, Temple Crest, the USF area and Thonotosassa. Licensed and insured. Call 813-669-4555.",
        "hero": {
            "eyebrow": "Temple Terrace Fence · 76 FENCE Tampa",
            "h1": "A New Fence Can Make an Older Home Look Its Best",
            "lead": "We take down the tired fence, clear every board and post off the property, and build one that suits the house, the oaks and the rest of the block.",
            "cta": "Schedule a Walk-Around",
            "badges": ["Removal &amp; Haul-Off Handled", "Planned Around Mature Trees",
                       '<a href="warranty.html" style="color:inherit">76-Week Workmanship Warranty</a>', "Run by Its Owners"],
        },
        "local": LOCAL_SECTION,
        "why": {
            "eyebrow": "Why Neighbors Here Call Us",
            "title": "Careful With the Property, Considerate of the Street",
            "intro": "Temple Terrace Fence is 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network.",
            "items": [
                ("Licensed and Insured", LICENSED),
                ("The Old Fence Leaves With Us", "Removal and disposal are part of a replacement job, shown on their own line of the quote."),
                ("Trees Treated Like Neighbors", "We lay out posts around large roots and low limbs instead of cutting first and asking later."),
                ("An Install Date in Writing", "You get an install date in writing; if weather moves it, we call you and give you as much notice as we can."),
                ("Permits Sorted Out", "Temple Terrace, Tampa or the county: we check your address and handle any permit that's needed."),
                ("Workmanship Backed 76 Weeks", "Every installation carries our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a>; ask too about <a href=\"financing.html\">Wisetack financing</a>, subject to credit approval."),
            ],
        },
        "neighborhoods": {
            "eyebrow": "Northeast Hillsborough",
            "title": "Where We Work Along the River",
            "intro": "From the riverfront streets of Temple Terrace to the USF area and the open country around Lake Thonotosassa. Choose a place for what we usually find there.",
            "more": "See what we find there &rarr;",
        },
        "process": {
            "eyebrow": "How a Replacement Unfolds",
            "title": "Out With the Old, Up With the New",
            "intro": "Swapping a fence on an established lot has its own rhythm. Here's how we take it from a worn-out line to a finished one.",
            "steps": [
                ("Walk the Lot Together", "We look at the existing fence, the house, the trees and the neighbors' side, and ask what the old fence never did well."),
                ("Put It on Paper", "You receive a written quote that separates removal, new footage, gates and any extras, along with an install date in writing."),
                ("Clear the Way", "We confirm which government covers your address, file any permit needed, and get public utility lines marked through 811 before any digging."),
                ("Remove, Rebuild, Review", "The crew takes the old fence away, sets fresh posts, builds the new line, and checks each gate with you at the end."),
            ],
        },
        "services": {
            "eyebrow": "Materials",
            "title": "Choosing What Replaces the Old Fence",
            "intro": "Shade, humidity, the style of the house and how much upkeep you want all point toward different materials.",
            "more": "Weigh this option &rarr;",
        },
        "styles": {
            "eyebrow": "Fence Styles",
            "title": "Looks That Belong on an Established Street",
            "intro": "Stucco, brick, painted siding or modern trim: the right style picks up on what the house already says.",
            "more": "View the style &rarr;",
        },
        "reviews": {
            "eyebrow": "From Our Customers",
            "title": "What People Wrote About 76 FENCE Tampa",
            "intro": "A sample from our two Google profiles, Lutz and Tampa, each with a 5.0-star rating.",
        },
        "budget": {
            "eyebrow": "Reading the Quote",
            "title": "Where a Replacement Quote Goes Up or Down",
            "intro": "On an older lot, equal footage doesn't mean an equal bill. These are the usual reasons.",
            "button": "See the Pricing Guide",
            "cards": [
                ("What's Coming Out", "An old wood fence with rotted posts, buried concrete or chain link wound into shrubs takes more labor to remove than a newer one."),
                ("Trees and Terrain", "Working around roots, stepping panels down a slope and hand-digging near trunks all add time on established lots."),
                ("Material and Detail", "A decorative picket or a capped design costs more than plain panels, and each gate adds posts and hardware."),
            ],
        },
        "pricing": {
            "eyebrow": "Price Ranges",
            "title": "Typical Costs Around Temple Terrace",
            "intro": "The ranges describe common residential projects. Your written quote reflects your own footage, gates, removal and material.",
            "button": "Open Full Pricing",
        },
        "gallery": {
            "eyebrow": "Fence Types",
            "title": "Options for Older and Newer Homes Alike",
            "intro": "The materials we install most often around Temple Terrace. Select one for its strengths and trade-offs.",
            "button": "Browse Every Fence Type",
            "tiles": [
                ("Wood Privacy", "wood", "wood-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"),
                ("Aluminum", "aluminum", "aluminum-fence.html"), ("Picket", "picket", "picket-fence.html"),
                ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"),
            ],
        },
        "estimate": {
            "eyebrow": "Free Walk-Around",
            "title": "Let's Look at the Property Together",
            "intro": "Tell us about the house and the fence you have now. We'll walk the line, talk through options and send a written quote.",
            "points": ["Old fence assessed on site", "Trees and slope noted", "Jurisdiction confirmed", "Written quote, no pressure"],
        },
        "commercial": {
            "eyebrow": "Landlords &amp; Businesses",
            "title": "Fencing for Rentals, Shops and Shared Properties",
            "intro": "We also fence rental houses, small apartment buildings, storefront service areas and lots around the USF area and Temple Terrace.",
        },
        "diy": {
            "eyebrow": "Do It Yourself",
            "title": "Planning to Build Part of It Yourself?",
            "intro": "Some owners like to handle the labor. We can supply what's hardest to get right on an older lot.",
            "tiles": [
                ("Contractor-Priced Materials", "Buy panels, posts and hardware through us and put them up when it suits you."),
                ("Post Holes Augered", "We drill the holes along your marked line, working around roots you've flagged."),
                ("A Paid Layout Visit", "We stake the line, size the gates and leave you a parts list."),
            ],
        },
        "areas": {
            "eyebrow": "Service Area",
            "title": "Temple Terrace, Thonotosassa &amp; Nearby",
            "intro": "We work throughout Temple Terrace, the City of Tampa neighborhoods beside it, and the unincorporated county land to the east and north.",
        },
        "faq": {"eyebrow": "Common Questions", "title": "Asked Along the River"},
    },

    # ------------------------------------------------------------------ about
    "about": {
        "title": "About Temple Terrace Fence",
        "lead": "Replacing worn fences and building new ones that suit the homes of northeast Hillsborough. Owned and run by Tom &amp; Kate Donnelly.",
        "story_eyebrow": "Who We Are",
        "story_title": "A Fence Should Improve the Whole Street",
        "story": [
            f"Temple Terrace Fence is the local name of 76 FENCE Tampa, owned by Tom &amp; Kate Donnelly and part of the national 76 FENCE network. We work in {AREA_LIST}.",
            "Temple Terrace was planned in the 1920s, and some of its earliest houses were built in the Mediterranean Revival style. Since then the city has filled in with homes from many eras, under oaks that have had decades to grow. A good share of our work here is replacement: a fence that has done its time comes down, we take it away, and a new one gives the property a lift without looking out of place beside the houses around it.",
            "The 76 FENCE network gives us training, proven installation methods and dependable supply. Local ownership gives you two people who answer for the result, and who think a fence is part of how a neighborhood looks, not just a line around a yard.",
        ],
        "owners_eyebrow": "The Owners",
        "owners_title": "Tom &amp; Kate Donnelly",
        "tom": "Tom came to fencing from more than twenty years in information technology for the banking and finance world, where he worked as a principal engineer and led teams across several countries. In that field you study a system before you change any part of it. He brings the same instinct to a Temple Terrace yard: understand what the old fence was doing, what it was failing at and what sits around it, then design the replacement.",
        "kate": "Kate holds a master's degree and spent more than two decades as an intelligence analyst for the federal government, a career built on reading context and checking sources before drawing a conclusion. At 76 FENCE Tampa she handles the background work that keeps a job clean: confirming which jurisdiction an address falls under, keeping paperwork moving and making sure each customer knows what happens next.",
        "cta_title": "Want to Talk Through Your Property?",
        "cta_sub": "Schedule a free walk-around. No obligation, just a conversation and a written quote.",
        "meta": "Temple Terrace Fence is 76 FENCE Tampa, owned by Tom and Kate Donnelly, replacing and installing fences in Temple Terrace, Temple Crest, the USF area and Thonotosassa.",
    },
    "areas": {
        "title": "Temple Terrace Service Area",
        "lead": f"Fence replacement, privacy, decorative, pool and rental fencing for {AREA_LIST}.",
        "h2": "Places We Cover",
        "intro": "Pick a place below to read what fence work there tends to involve. If your street is nearby but not listed, give us a call and we'll let you know.",
    },
    "contact": {
        "title": "Schedule a Free Walk-Around",
        "lead": "Tell us about the house, the fence you have now and what you'd like instead. We'll set a time to come out and look.",
        "side_html": "<div class=\"divider\"></div><h3>Useful to Have Ready</h3><p>A photo or two of the current fence, your survey if you have it, and a note about any pool, sprinkler lines or large trees near the fence line.</p><h3>Renting the Property Out?</h3><p>Landlords are welcome. Let us know who should be on site for the visit and how to reach the tenant, and we'll coordinate access.</p>",
    },
    "faq": {
        "title": "Temple Terrace Fence FAQ",
        "lead": "Replacement, removal, trees, river lots, rentals, pools and permits around Temple Terrace.",
        "cta_title": "Have a Question We Didn't Cover?",
        "cta_sub": "Call or schedule a walk-around. We're glad to talk it through on site.",
    },
    "faqs": [
        ("Do you remove the old fence when you replace it?",
         "Yes. On a replacement we take the old fence down, pull or cut out the old posts, and haul everything off the property. Removal and disposal appear as their own line on your quote."),
        ("Are you licensed and insured?",
         "Yes. 76 FENCE Tampa is licensed in Hillsborough, Pasco, and Hernando counties and fully insured, including general liability and workers' compensation. We can provide a certificate of insurance on request."),
        ("Who issues fence permits around Temple Terrace?",
         "It depends on the address. Inside city limits it's the City of Temple Terrace; Temple Crest and some addresses near USF are in the City of Tampa; Thonotosassa and the University area are unincorporated Hillsborough County. We check your address and handle any permit that's needed."),
        ("Will the work hurt my oak trees?",
         "We plan to avoid that. We shift posts away from large roots, bridge over them where we can, and dig carefully near trunks. If a tree is protected or you're unsure, an arborist can advise before we start."),
        ("My lot slopes toward the river. Can you still build a straight-looking fence?",
         "Usually. We step panels down the grade so the top line looks orderly and the bottom stays close to the ground, which matters for pets and pool barriers."),
        ("Do I have to call 811?",
         "Florida law (Chapter 556) requires a locate request at least 2 full business days before digging, and it's free. We submit the ticket for our jobs. Private lines such as sprinklers or wiring to a shed or pool pump aren't marked, so point those out."),
        ("Which fence styles suit an older Temple Terrace home?",
         "It depends on the house. Stucco homes often look right with ornamental aluminum or steel, or a clean picket; ranch homes suit wood or vinyl privacy. We'll suggest a height and color that fit the architecture."),
        ("I own a rental near USF. What fence holds up best?",
         "Landlords usually want low upkeep and sturdy gates. Vinyl and aluminum need little care, and chain link is the economical option for a back or side yard. We can coordinate access with your tenant."),
        ("Can you match my neighbor's fence where they meet?",
         "Often, yes. We can line up heights and colors so the two runs look intentional, and we'll talk with you about how to handle a shared property line."),
        ("What's the best fence for a pool?",
         "Aluminum keeps the view open, while vinyl adds privacy. Either way, Florida's pool barrier law calls for gates that close and latch by themselves, and we build to it."),
        ("What does the warranty cover?",
         "Our <a href=\"warranty.html\">76-Week Limited Workmanship Warranty</a> covers problems that come from our installation. The materials carry their manufacturer's warranty."),
        ("Can I finance my fence?",
         "Yes. Ask about <a href=\"financing.html\">Wisetack financing</a> during your walk-around. Financing is subject to credit approval."),
    ],
    "gallery": {
        "title": "Fence Types for Temple Terrace Homes",
        "lead": "Choices for stucco classics, ranch houses, newer builds and rental properties.",
        "meta": "Wood, vinyl, aluminum, picket, steel, chain link and more: fence types 76 FENCE Tampa installs in Temple Terrace, Temple Crest and Thonotosassa.",
        "label": "{cat} &middot; Temple Terrace",
        "intro_html": "<p class=\"hub-intro\">Around Temple Terrace, wood and vinyl privacy cover most backyard replacements, aluminum and steel suit front yards and pools on older homes, and chain link remains the practical pick for rental side yards. Select a type for details.</p>",
        "tiles": [("Wood", "wood", "wood-fence.html"), ("Vinyl Privacy", "vinyl", "vinyl-fence.html"), ("Aluminum", "aluminum", "aluminum-fence.html"), ("Picket", "picket", "picket-fence.html"), ("Steel", "steel", "steel-wrought-iron-fence.html"), ("Composite", "composite", "composite-fence.html"), ("Semi-Privacy", "horizontal", "semi-privacy-fence.html"), ("Chain Link", "chain-link", "chain-link-fence.html"), ("Split Rail", "split-rail", "split-rail-fence.html"), ("Commercial", "security", "security-fencing.html")],
    },
    "pricing": {
        "title": "What a Fence Costs Around Temple Terrace",
        "lead": "Typical ranges for residential fences, plus what tends to raise or lower the price of a replacement.",
        "intro_html": "<p style=\"max-width:760px\">The table reflects common residential projects. Your figure depends on footage, height, gates, the material you choose and what has to come out first, and your written quote breaks each of those out separately.</p>",
        "factors": [
            ("The Old Fence's Condition", "Rotted posts set in concrete or overgrown chain link take more effort to remove than a newer, intact fence."),
            ("Roots, Grade and Access", "Mature trees, slopes toward the river and narrow side yards can slow the work and affect the price."),
            ("Decorative Detail", "Ornamental tops, caps and specialty pickets cost more than plain panels."),
        ],
        "cta_title": "Find Out What Yours Would Cost",
        "cta_sub": "We'll measure on site and send an itemized quote with removal shown separately.",
        "meta": "Typical fence costs in Temple Terrace, FL by material, plus how removal, trees and slope affect a replacement quote.",
    },

    "materials_hub": {
        "title": "Fence Materials",
        "lead": "How each material handles shade, humidity and the look of an established neighborhood.",
        "intro": ["When a fence is being replaced, it's a good moment to ask whether the old material was the right one. Here's how each option behaves under big trees and next to older homes around Temple Terrace."],
    },
    "materials": {
        "vinyl-fence": {
            "tagline": "Low-upkeep privacy that keeps a crisp face toward the street.",
            "meta": "Vinyl fence installation and replacement in Temple Terrace and Thonotosassa.",
            "intro": ["Vinyl is a common choice when an old wood privacy fence finally gives out. It won't rot or need paint, and in a shady yard a rinse now and then keeps it bright."],
            "sections": [
                ("Choosing a color for an older house", ["Bright white can look stark beside stucco or brick. Tan and other muted shades often sit more comfortably next to an older home; we'll show samples on site."]),
                ("Under heavy shade", ["Vinyl doesn't rot, but mildew can still form where sun rarely reaches. A wash with mild soap a couple of times a year keeps it clean."]),
            ],
            "glance": ["No painting or staining", "Muted colors available", "Washes clean", "Good wood replacement"],
        },
        "aluminum-fence": {
            "tagline": "Open, rust-free fencing for pools, river views and front yards.",
            "meta": "Aluminum fence installation in Temple Terrace and Riverhills.",
            "intro": ["Aluminum keeps sight lines open, which suits lots that look toward the Hillsborough River and front yards where a solid fence would hide the house. It doesn't rust and needs very little care."],
            "sections": [
                ("On an older home's front yard", ["A simple ornamental aluminum fence in black or bronze can frame a stucco home nicely without closing it off from the street."]),
                ("For small dogs", ["<a href=\"puppy-picket-fence.html\">Puppy picket</a> panels add extra pickets near the ground so little dogs can't slip through."]),
            ],
            "glance": ["Keeps the view open", "Rust-free", "Pool-rated gates", "Puppy picket option"],
        },
        "wood-fence": {
            "tagline": "Warm, traditional privacy for established yards.",
            "meta": "Wood fence installation and replacement in Temple Terrace, Temple Crest and Thonotosassa.",
            "intro": ["Wood suits the look of many older streets and usually costs the least up front of the privacy options. It does need stain or sealer every few years to stay sound."],
            "sections": [("Replacing like with like", ["If your old wood fence lasted a long time, a new one can too. We set fresh posts rather than reusing old ones, and we can talk about a cap and trim detail that dresses up the top line."])],
            "glance": ["Traditional look", "Lower starting cost", "Needs stain or sealer"],
        },
        "composite-fence": {
            "tagline": "A wood-grain look that skips the staining.",
            "meta": "Composite fence installation in Temple Terrace.",
            "intro": ["Composite boards look like wood but don't need staining and resist rot. They cost more at the start, so they suit owners planning to stay put for years."],
            "sections": [
                ("When composite earns its price", ["In damp, shady yards where wood tends to soften at the bottom, composite holds its shape and look. We'll lay out the trade-off against vinyl and wood at the visit."]),
            ],
            "glance": ["Looks like wood", "No staining", "Higher starting cost"],
        },
        "chain-link-fence": {
            "tagline": "Economical fencing for side yards, dog runs and rentals.",
            "meta": "Chain link fence installation in Temple Terrace, the University area and Thonotosassa.",
            "intro": ["Chain link is the lowest-cost way to enclose a yard. Black vinyl-coated mesh looks far tidier than plain galvanized and fades into the landscaping."],
            "sections": [("For landlords", ["On rental properties, black-coated chain link is durable and inexpensive to repair. Where a property faces the street, we'll check whether local rules or an association restrict it before quoting."])],
            "glance": ["Lowest cost", "Black-coated option", "Rental friendly"],
        },
        "steel-wrought-iron-fence": {
            "tagline": "Ornamental steel for entrances, front walks and driveways.",
            "meta": "Ornamental steel fence and gate installation in Temple Terrace.",
            "intro": ["Powder-coated ornamental steel gives a front yard or driveway a substantial, traditional look that pairs well with stucco and arched details."],
            "sections": [
                ("Steel or aluminum?", ["Aluminum handles most yards and pools without rust. Steel is the choice for a sturdier driveway gate or a front entrance meant to make a statement. We'll talk through finish care either way."]),
            ],
            "glance": ["Stronger than aluminum", "Powder-coated", "Matching gates available"],
        },
    },

    "styles_hub": {"title": "Fence Styles", "lead": "Privacy, partial screening, pickets and open rails, and how each reads against the homes on an established street."},
    "styles": {
        "privacy-fence": {"desc": "Gap-free boards or panels that give the backyard full cover.", "tagline": "A quiet backyard.", "meta": "Privacy fence installation and replacement in Temple Terrace.", "intro": ["Most replacements we do in Temple Terrace are privacy fences: an older wood line swapped for new wood, vinyl or composite."],
                          "sections": [("Being a good neighbor", ["We talk about which side faces the neighbors, how the height steps down toward the front of the house, and where gates go so the fence looks considered from both yards."])], "glance": ["Wood, vinyl or composite", "Finished face outward"]},
        "semi-privacy-fence": {"desc": "Gapped boards for partial cover with a breeze.", "tagline": "Softer screening.", "meta": "Semi-privacy fence installation in Temple Terrace.", "intro": ["Gaps between boards break up the view without making the yard feel walled in, and air keeps moving on humid days."],
                               "sections": [("Near the water or the street", ["On a river-facing back line or along a side street, semi-privacy can feel friendlier than a solid wall while still giving the patio some cover."])], "glance": ["Lets air through", "Wood or vinyl"]},
        "horizontal-fence": {"desc": "Horizontal boards suited to mid-century and newer homes.", "tagline": "Modern lines.", "meta": "Horizontal fence installation in Temple Terrace.", "intro": ["Horizontal boards suit mid-century and contemporary homes and look sharp beside a patio."],
                             "sections": [("Matching the house", ["On a low-slung ranch, horizontal boards echo the roofline. On a stucco classic, a more traditional style usually fits better; we'll tell you honestly which we'd pick."])], "glance": ["Contemporary look", "Suits ranch homes"]},
        "picket-fence": {"desc": "A classic front-yard edge for porches, gardens and walks.", "tagline": "A welcoming front edge.", "meta": "Picket fence installation in Temple Terrace and Temple Crest.", "intro": ["A picket fence defines the front yard while keeping the house in view, which is why it works so well on older streets. We build it in wood, vinyl or aluminum."], "sections": [], "glance": ["Wood, vinyl or aluminum", "Keeps the house in view"]},
        "split-rail-fence": {"desc": "Post-and-rail lines for bigger lots and country parcels.", "tagline": "A light line on open land.", "meta": "Split rail fence installation in Thonotosassa and Temple Terrace.", "intro": ["Split rail suits the larger lots out toward Thonotosassa and river properties where you want to mark the edge without hiding the land."],
                             "sections": [("Keeping a dog in", ["Rails alone won't hold most dogs. Welded wire fastened inside the rails makes it a pet enclosure while it still looks open."])], "glance": ["Rustic and open", "Wire backing for pets"]},
    },

    "commercial_hub": {
        "title": "Commercial, Rental &amp; Community Fencing",
        "lead": "Fencing for landlords, businesses and shared properties around Temple Terrace and the USF area.",
        "intro": "Alongside homes, we fence rental houses, small multifamily buildings, storefronts, churches, offices and service lots in northeast Hillsborough. Property owners and managers get proposals that list each run and gate separately, so it's easy to approve the whole project or tackle it in stages. Near USF, where many properties turn over tenants regularly, we favor sturdy gates, simple hardware and materials that are quick to repair, and we can coordinate access with tenants or a property manager so the work fits around occupied units.",
    },
    "commercial": {
        "industrial-fencing": {"desc": "Heavy perimeters and wide gates for lots and storage yards.", "tagline": "Perimeters for working sites.", "meta": "Commercial perimeter fencing in Temple Terrace and Thonotosassa.", "intro": ["Chain link and steel perimeters with heavy gates for contractor yards, storage lots and service areas."],
                               "sections": [("Built for trucks", ["Sites near the interstates east of Temple Terrace see steady truck traffic. We size gate openings for the biggest vehicle and set heavier posts wherever a gate hangs."])], "glance": ["Wide gates", "Heavy gate posts"]},
        "security-fencing": {"desc": "Taller fencing and controlled gates for restricted areas.", "tagline": "Control who comes in.", "meta": "Security fencing in Temple Terrace.", "intro": ["Steel and chain link security fencing with strong hardware for properties that need to limit access."],
                             "sections": [("Secure but not severe", ["A business on a visible corner needs protection that doesn't look hostile. We balance height and hardware with a style suited to the neighborhood."])], "glance": ["Controlled access", "Neighborhood-appropriate look"]},
        "hoa-fencing": {"desc": "Fencing for shared amenities, ponds and community edges.", "tagline": "Fencing for shared spaces.", "meta": "HOA and community fencing in Temple Terrace.", "intro": ["We fence amenity pools, playgrounds, retention areas and perimeters for associations, condo boards and townhome communities."],
                        "sections": [("Older communities, updated", ["Many established communities around Temple Terrace are replacing fences that went in decades ago. We help boards choose something that refreshes the property while matching what neighbors expect to see."])], "glance": ["Board-ready proposals", "Phased replacement"]},
        "dumpster-enclosures": {"desc": "Screened, gated enclosures for trash and recycling containers.", "tagline": "Hidden and easy to service.", "meta": "Dumpster enclosures in Temple Terrace.", "intro": ["Enclosures that keep containers out of sight from the street and customers while giving haulers easy access."],
                                "sections": [("Gates that last", ["Enclosure gates get swung hard every pickup. We use heavy hinges, drop rods and a rigid frame, finished to complement the building."])], "glance": ["Heavy-duty gates", "Finish to match"]},
    },
    "other": {
        "fence-repair": {"tagline": "Mend it before it fails.", "meta": "Fence repair in Temple Terrace.", "intro": ["Leaning posts, sagging gates, split boards and loose panels can often be repaired, no matter who installed the fence."],
                         "sections": [("Repairs common in older yards", ["Around Temple Terrace we often find posts heaved by growing roots, gates that drifted out of square over years, and bottom boards softened by shade and leaf litter. We reset, rehang and replace sections, and tell you honestly when replacement makes more sense."])], "glance": ["Posts, gates, boards", "Any installer's fence"]},
        "fence-staining": {"tagline": "Keep a wood fence from going gray.", "meta": "Fence staining in Temple Terrace.", "intro": ["Stain or sealer slows the graying, checking and decay that sun and rain bring to wood fences."],
                           "sections": [("Shade changes the schedule", ["Wood under heavy canopy stays damp longer, so it benefits from a sealer that resists mildew. We'll recommend a finish and a recoat interval that suits your yard."])], "glance": ["Stain or sealer", "Shade-aware advice"]},
        "artificial-grass": {"tagline": "Green ground where grass gives up.", "meta": "Artificial grass installation in Temple Terrace.", "intro": ["Under big oaks, grass often thins out. Artificial turf gives shady yards and dog areas a clean surface with no mowing."],
                             "sections": [("Beneath the canopy", ["We plan drainage below the turf and leave room around tree roots, so the surface stays flat and dries quickly."])], "glance": ["No mowing", "Drains well"]},
        "diy-fence": {"tagline": "Help for owners who want to build it themselves.", "meta": "DIY fence help in Temple Terrace.", "intro": ["Contractor-priced materials, augered holes and paid layout visits for homeowners doing some or all of the work."],
                      "sections": [("The tricky parts", ["On older lots, layout around roots and setting solid gate posts are where DIY projects go wrong. We can do just those steps; the 811 locate and any permit still come first."])], "glance": ["Contractor pricing", "Layout and gate posts"]},
        "deck-railing": {"tagline": "Railing that ties in with the new fence.", "meta": "Railing installation in Temple Terrace.", "intro": ["We install aluminum, composite and wood railing on decks, porches and lanais, chosen to coordinate with your fence."],
                         "sections": [("Porches and back steps", ["Plenty of older homes have a raised porch or back step that could use a proper railing. Matching it to the new fence makes the property read as one piece."])], "glance": ["Coordinates with the fence", "Decks, porches, lanais"]},
        "retaining-walls": {"tagline": "Hold the soil where the yard drops away.", "meta": "Retaining walls in Temple Terrace.", "intro": ["A retaining wall holds soil where a yard changes level and gives the fence above it firm footing."],
                            "sections": [("On river slopes", ["Where a lot falls toward the Hillsborough River, runoff can wash soil from under fence posts. A low wall can level the fence line and slow erosion."])], "glance": ["Erosion control", "Firm fence footing"]},
    },
    "towns": {
        "title": "Fence Replacement &amp; Installation in {town}, FL",
        "lead": "New and replacement fences for {town} homes and rentals, planned to suit the house and the street, from 76 FENCE Tampa.",
        "materials_eyebrow": "Choices",
        "materials_title": "Materials That Suit {town} Properties",
        "nearby_title": "Close By Along the River",
        "faq_title": "{town} Fence Questions",
        "cta_title": "Schedule a {town} Walk-Around",
        "cta_sub": "We'll look at the property, the trees and the old fence, then send a written quote.",
        "meta_title": "{town} Fence Company | Temple Terrace Fence by 76 FENCE Tampa",
        "meta_description": "Fence replacement and installation in {town}, FL: old fence removed, new privacy, decorative, pool and rental fencing from 76 FENCE Tampa. Licensed and insured. Call 813-669-4555.",
        "snippet_suffix": ", suited to {town} homes.",
        "snippets": {
            "vinyl-fence": "Vinyl privacy in muted colors",
            "wood-fence": "Wood privacy with a traditional look",
            "aluminum-fence": "Aluminum for pools, fronts and river views",
            "chain-link-fence": "Black-coated chain link for side yards and rentals",
            "composite-fence": "Composite boards for damp, shady yards",
            "steel-wrought-iron-fence": "Ornamental steel for entries and drives",
        },
        "faq_picks": [0, 2, 3, 6],
        "notes": {
            "temple-terrace": "Temple Terrace is an incorporated city in northeastern Hillsborough County, founded in 1920 and incorporated in 1925, with the Hillsborough River running through its eastern and southern parts. Some of its earliest homes are Mediterranean Revival designs, and later decades filled in the streets around them.",
            "riverhills": "Riverhills is the riverside part of Temple Terrace around Riverhills Drive and Riverhills Park, which sits on the Hillsborough River. It is inside the City of Temple Terrace and is not the River Hills community in Valrico. Lots here can slope toward the water.",
            "temple-crest": "Temple Crest is a City of Tampa neighborhood just west of Temple Terrace, bounded by 30th Street, Busch Boulevard and the Hillsborough River. It was annexed into Tampa in 1961, so fence permits here generally go through the city rather than the county.",
            "university-area": "The University area is an unincorporated community just northwest of the University of South Florida, whose campus is within Tampa city limits. Many homes here are rentals, and addresses on either side of the city line follow different permit rules.",
            "thonotosassa": "Thonotosassa is an unincorporated community east of Temple Terrace, with I-75 on its western edge and the Hillsborough River on its northern edge. Lake Thonotosassa takes its name from the community. Lots tend to be larger and more rural than in town.",
        },
    },
}

# ---------------------------------------------------------------- new pages (build_new.py)
NEW_LOCAL = {
    "pool-fence": dict(
        tagline="Pool barriers for Temple Terrace homes, from new pools to aging fences that no longer qualify.",
        intro=["Around Temple Terrace, pool fence calls come from two directions: a new pool going into an established backyard, and an older barrier whose gates no longer close and latch properly."],
        local=("Older yards and shared lines", [
            "Older backyards often have a mix of fence types along different sides, some yours and some a neighbor's. If any section is part of your pool barrier, it has to meet the law too. We review every side, replace what falls short, and plan around tree roots and slopes. Jurisdictions vary here; we check your address and handle any permit that's needed.",
        ])),
    "pool-fence-inspection-florida": dict(
        tagline="Readying a Temple Terrace pool barrier for its inspection.",
        intro=["Whether your address falls under the City of Temple Terrace, the City of Tampa or Hillsborough County, the state's barrier law sets the floor. Walk through these checks before the inspector visits."],
        local=("What older properties tend to miss", [
            "On established lots, the usual trouble spots are older gates with worn hinges that no longer pull shut, a neighbor's fence that forms one side of the barrier but doesn't meet the rules, and soil that has settled or washed out under the bottom rail near trees or slopes.",
        ])),
    "fence-gates": dict(
        tagline="Gates for Temple Terrace yards: front walks, side yards and drives.",
        intro=["A worn gate is often what prompts a replacement. When we rebuild, we rethink where gates go and how wide they need to be for how the property is used now."],
        local=("Front walks and narrow side yards", [
            "On older homes, a front-walk gate is part of the house's face, so we match its style to the architecture. Side yards between older houses can be tight, so we measure for the mower, the trash cans and any pool service access before setting posts.",
        ])),
    "driveway-gates": dict(
        tagline="Driveway gates for larger Temple Terrace and Thonotosassa properties.",
        intro=["On bigger lots in Temple Terrace and the more rural parcels around Thonotosassa, a driveway gate adds security and keeps dogs off the road."],
        local=("Before deciding", [
            "We'll confirm any restrictions at your address and plan the gate so a car can pull fully off the street before it opens. If you want an opener, we discuss power at the start and build the gate ready for one even if it's added later.",
        ])),
    "dog-fence": dict(
        tagline="Dog fences for Temple Terrace yards, river lots and rentals.",
        intro=["A fence that keeps a dog home needs to fit both the dog and the yard. On older lots, the weak spots are usually low gaps, old gates and places where roots lifted the bottom rail."],
        local=("Roots, slopes and wildlife", [
            "Where roots or a slope leave gaps under the fence, small dogs find them first. Lots near the river and the open land toward Thonotosassa also bring wildlife that tempts dogs to dig. We close low gaps, add puppy picket or buried wire where needed, and size the height to the dog.",
        ])),
    "puppy-picket-fence": dict(
        tagline="Puppy picket aluminum that keeps small dogs in without hiding the house.",
        intro=["Puppy picket aluminum adds extra short pickets along the bottom of each panel, closing the gaps small dogs squeeze through while keeping the fence open above."],
        local=("A front-yard option for older homes", [
            "Because it stays see-through, puppy picket aluminum lets a front yard on an older Temple Terrace street hold a small dog without closing the house off from the sidewalk. We make sure gates get the same lower pickets and that the bottom follows the grade.",
        ])),
    "fence-replacement": dict(
        tagline="Replacing a worn fence in Temple Terrace and giving the property a fresh face.",
        intro=["Replacement is the job we do most around Temple Terrace. We take down the old fence, remove the posts and debris from the property, and build a new fence that makes the whole home look refreshed from the street."],
        local=("A new fence that fits the house", [
            "Replacing a fence is a chance to choose something better suited to the home than whatever went in years ago: a material that handles shade, a style that matches the architecture, a layout that respects tree roots and the neighbors' side. Removal and disposal are listed separately on your quote, and we check your address and handle any permit that's needed.",
        ])),
    "hurricane-fence-repair": dict(
        tagline="Storm damage repair for Temple Terrace fences.",
        intro=["After a storm, deal with safety first: downed lines, then the pool barrier, then anything keeping pets in."],
        local=("Fallen limbs and saturated ground", [
            "Under Temple Terrace's big trees, storm damage most often comes from limbs falling across the line, and soaked ground near the river lets posts tilt. Photograph the damage before clearing it for your insurer, then call us to assess what can be repaired and what should be rebuilt.",
        ])),
}

NEW_VARIANTS = {
    "pool-fence": dict(
        glance=["Meets Florida's barrier law", "Gates that close and latch themselves", "Every side checked", "Planned around roots and grade", "Aluminum or vinyl"],
        sections=[
            ("The legal baseline", [f"Florida's residential pool barrier law requires a barrier at least 4 feet tall measured on the outside, surrounding the pool, without gaps a young child could pass through or footholds to climb, and set back from the water ({LAW}). Gates must open outward away from the pool and close and latch on their own, with the release out of a child's reach."]),
            ("Every side counts", ["If a neighbor's fence or a garden wall forms part of the enclosure, it has to meet the same standard. We look at all sides, not only the new run we're building."]),
            ("Picking a material", ["Aluminum keeps a view of the yard or the river; vinyl adds privacy between close neighbors. Either way, the outside face has to be free of anything a child could climb."]),
        ],
        faqs=[("Can my old fence serve as the pool barrier?", "Sometimes, if its gates are replaced with pool-rated ones and gaps are closed. We'll inspect it with you."),
              ("When should I call about a pool fence?", "As soon as your pool builder has a schedule."),
              ("Are there options besides a fence?", f"Florida law lists alternatives such as covers, alarms and door devices for new pools ({FEAT}).")]),
    "pool-fence-inspection-florida": dict(
        glance=["Gates swing shut and latch", "4 feet measured outside", "No gap under the bottom", "Nothing climbable nearby", "House doors addressed"],
        sections=[
            ("Where the checklist comes from", [f"The items below follow Florida's pool barrier statute ({LAW}). Inspectors also apply the building code, so use this as a rehearsal, not a guarantee."]),
            ("Test every gate", ["Open each gate a little and let go; then open it all the way and let go. It should close and latch both times. Confirm it swings away from the pool and the release is high enough that a small child can't reach it."]),
            ("Height and the bottom edge", ["Measure from the outside at the lowest point; you need at least 4 feet. Walk the bottom edge looking for spots where roots, settling or rain have opened a gap."]),
            ("Nearby objects and house doors", [f"Pool equipment, AC units, planters or furniture against the barrier can count as a foothold. House doors that open to the pool area also need an approved safety feature ({FEAT})."]),
        ],
        faqs=[("Will an older fence pass?", "Only if its gates are pool-rated and reliable, gaps are closed and nothing climbable sits against it."),
              ("What fails most often?", "Gates that don't close and latch every time, and house doors without an approved safety feature."),
              ("Can you check it before the inspector?", "Yes. Schedule a visit and we'll walk the barrier with you.")]),
    "fence-gates": dict(
        glance=["Styled to match the house", "Steel-framed against sag", "Pool-rated hardware", "Sized to what passes through", "Single or double"],
        sections=[
            ("Sizing the opening", ["A standard walk gate handles people and wheelbarrows. Go wider for a riding mower and double for a trailer or car. We measure what actually needs to pass."]),
            ("Keeping it square", ["Wood and vinyl gates get a metal frame inside, and gate posts are heavier and set deeper than line posts, so the gate keeps closing cleanly for years."]),
            ("Latches and closers", ["Self-closing hinges and a dependable latch matter for pools, pets and tenants who forget to shut the gate."]),
        ],
        faqs=[("Can you add a gate to an existing fence?", "Usually, yes."),
              ("Why does my old gate drag?", "Often a post that has shifted or a gate with no internal frame."),
              ("Can a gate match an older home's style?", "Yes. We'll suggest a design that suits the architecture.")]),
    "driveway-gates": dict(
        glance=["Swing or slide", "Set back from the street", "Opener-ready", "Power discussed early", "Matches the fence"],
        sections=[
            ("Swing or slide?", ["Swing gates are simple but need a clear, level arc. Sliding gates suit sloped drives and wide openings, as long as there's room beside the drive for the gate to roll."]),
            ("Room to pull in", ["Placing the gate a car length or more from the street keeps you off the road while it opens."]),
            ("Adding an opener", ["The operator, safety sensors and power supply are priced as their own line. Automated gates must comply with the UL 325 safety standard."]),
        ],
        faqs=[("Can the opener be added later?", "Yes, if the gate and posts are built for one."),
              ("Are driveway gates allowed?", "It depends on the address and any association; we check first."),
              ("No power near the gate?", "Solar is often a workable option.")]),
    "dog-fence": dict(
        glance=["Height suited to the dog", "Low gaps closed", "Buried wire for diggers", "Self-closing gates", "Root and slope gaps fixed"],
        sections=[
            ("How tall?", ["Most small and medium dogs never challenge a standard-height fence. Strong jumpers need more, so tell us how your dog behaves and we'll recommend a height."]),
            ("Mind the bottom", ["Small dogs test the gaps near the ground. Puppy picket tightens aluminum fencing at the bottom, and a buried wire strip along the inside stops diggers."]),
            ("Gates are the weak link", ["Spring hinges and a latch a dog can't nudge open keep the gate closed even when someone forgets."]),
        ],
        faqs=[("What works for big dogs?", "Usually a taller solid fence, sized to your dog."),
              ("Can I fence off just part of the yard?", "Yes. A dedicated dog area often costs less."),
              ("Can you add a dig guard to my current fence?", "Usually.")]),
    "puppy-picket-fence": dict(
        glance=["Extra pickets at the bottom", "Stays see-through", "Works on front yards", "Gates included", "Rust-free aluminum"],
        sections=[
            ("How it works", ["Short pickets fill in between the standard ones near the ground on every panel. The top keeps normal spacing, while the bottom, where small dogs push, gets much tighter."]),
            ("Which dogs it suits", ["It's made for puppies and small breeds. Jumpers and climbers need a taller or different fence."]),
            ("Gates and grade", ["Gates get the same lower pickets and spring hinges. We keep the bottom rail close to the ground and can add buried wire for diggers."]),
        ],
        faqs=[("Does it look different from regular aluminum?", "From the street, it reads much like standard aluminum."),
              ("Can it be added to my existing aluminum fence?", "Sometimes. Send a photo and we'll look."),
              ("Does it cost more?", "Somewhat, for the extra pickets. Your quote shows it.")]),
    "fence-replacement": dict(
        glance=["Old fence taken down", "Debris hauled off", "New posts, set deeper", "A refreshed look", "Removal itemized"],
        sections=[
            ("Repair or replace?", ["A few broken boards or one loose post can be repaired. When the whole line leans, posts have rotted at ground level, or patches no longer match, a new fence usually costs less over time and looks far better."]),
            ("How it goes, in order", ["We visit and quote, confirm any approval or permit, and give you an install date in writing; if weather moves it, we call you and give you as much notice as we can. Then the crew removes the old fence and builds the new one, usually on consecutive days."]),
            ("Rejuvenating the look", ["With the old fence gone, it's the ideal time to change the material, adjust the height, move a gate or choose a style that suits the house better. A new fence changes how the whole property looks from the street."]),
        ],
        faqs=[("Do you reuse the old posts?", "Almost never. New posts are the foundation of a fence that lasts."),
              ("Why did my old fence lean?", "Often shallow posts, rot at the ground line or roots pushing from below."),
              ("How long is the crew on site?", "For a typical backyard, usually a day or two.")]),
    "hurricane-fence-repair": dict(
        glance=["Photos before cleanup", "Pool barrier first", "Avoid downed lines", "Section-by-section review", "Stronger posts on rebuild"],
        sections=[
            ("Right after the storm", ["If a power line is down near the fence, stay back and call the utility. Before moving debris, photograph each damaged section from a distance and close up. Keep pets inside and children away from a pool missing its barrier."]),
            ("Repair or rebuild", ["Where posts still stand firm, new panels or boards and a rehung gate may be enough. A post that snapped, tipped or pulled out means rebuilding that section."]),
            ("Rebuilding stronger", ["A rebuild is a chance to set posts deeper, use heavier posts at corners and gates, and consider a more open design where wind hits hardest."]),
        ],
        faqs=[("Will insurance cover it?", "That depends on your policy; ask your agent. We provide a written estimate you can submit."),
              ("Do I need a permit to rebuild?", "It can depend on the address and the scope. We check your address and handle any permit that's needed."),
              ("How soon should I call?", "Once the area is safe to walk, and mention it if a pool or a dog relies on that fence.")]),
}

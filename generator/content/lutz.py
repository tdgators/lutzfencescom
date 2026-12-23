# -*- coding: utf-8 -*-
"""lutzfences.com — uses the default look and wording (data.py / templates); only page-specific
additions live here."""

THEME = {"hero_image": "hero/lutz-hero.webp", "hero_video": "lutz-hero.mp4",
         "bands": [("hero/lutz-detail.webp", "White vinyl privacy fence with palm shadows on a sunny Florida lawn", "Built for Florida sun and storms", "Vinyl, aluminum, wood, and composite, installed to stand up to Lutz summers."), ("hero/lutz-dusk.webp", "Florida backyard at dusk with a white privacy fence, string lights, and a screened pool", "Your backyard, finished", "Privacy for evenings outside and a pool area that meets code. Start with a free estimate.")]}  # default look otherwise

CONTENT = {
    "towns": {
        # Pages with their own wording (build_towns.py): titles, intro, local cards and FAQs
        "pages": {
            "lutz": {
                'meta_title': 'Lutz Fence Company | New Fences, Replacement &amp; Repair',
                'meta_description': ('Fence company in Lutz, FL for new fences, replacements, gates and repairs. Vinyl, wood, aluminum and chain link. Free written estimates: '
                 '813-669-4511.'),
                'title': 'Your Local Fence Company in Lutz, FL',
                'lead': 'New fences, replacements, gates and repairs for Lutz homes and businesses, from an owner-operated local team.',
                'photo': 'vinyl',
                'intro': ["Need a fence in Lutz, or have one that's leaning, rotting or missing panels? Tell us what's going on and we'll look at it with you, then put the "
                 'options and the price in writing.',
                 '76 FENCE Lutz is a division of 76 FENCE Tampa, owned and operated by Tom &amp; Kate Donnelly. Our Lutz and Tampa offices are both rated 5.0 stars '
                 'on Google. <a href="reviews.html">Read what customers say</a>.',
                 'Lutz sits in both Hillsborough and Pasco counties, so two homes with a Lutz address can answer to different offices. We check which rules apply to '
                 'yours. If a permit is needed, you submit it as the owner, with the fence diagram we give you. <a href="faq.html#fence-rules">See the local fence '
                 'rules</a>.'],
                'local': {'title': 'Planning a Fence in Lutz',
                 'cards': [('Repair or Replace?',
                            'A few bad pickets or a dragging gate can often be fixed. When the posts are failing all along the line, a new fence is usually the '
                            'better use of your money. See <a href="fence-repair.html">fence repair</a> and <a href="fence-replacement.html">fence replacement</a>.'),
                           ('Lakes and Trees',
                            'On a lake lot, open aluminum keeps the water in view. On a wooded lot, we plan the line around big trunks and roots before settling '
                            'where posts go.'),
                           ('Neighborhoods With an HOA',
                            "Some Lutz neighborhoods have an association and some don't. If yours does, get its approval first. We provide the diagram and product "
                            'details for your application.'),
                           ('Room for Animals',
                            'Bigger lots may need long runs, wide gates and fencing that suits the animals inside. Start with our <a '
                            'href="horse-pasture-fence.html">horse and pasture fence guide</a>.')]},
                'faqs': [('Do you repair fences in Lutz?',
                  "Yes. Send us photos with your address and tell us what's wrong. We'll let you know whether a repair makes sense or whether the fence is near the "
                  'end of its life.'),
                 ('Is my Lutz address in Hillsborough or Pasco County?',
                  'It could be either. Your property tax bill names the county, and we check it as part of planning your fence, because each county sets its own '
                  'rules.'),
                 ('What do you need for an estimate?',
                  'Your address, a rough idea of where the fence goes and any gates you want. If you can find your property survey, keep it handy. We need a copy '
                  'before we build.'),
                 ('How long does installation take?',
                  "Most residential yards take one to two days once we're on site. Larger properties can take longer. You get an install date in writing; if weather "
                  'moves it, we call you and give you as much notice as we can.')],
            },
        },
    },
    "home": {
        "meta_description": "76 FENCE Lutz builds new fences and replaces old ones, tear-out and all, for homes and businesses in Lutz and Tampa Bay. Free estimates — call 813-669-4511.",
        "hero": {
            "lead": "New fences and fence replacements for homes and businesses across Lutz and Tampa Bay. When an old fence is past fixing, our family-owned team takes it down, clears the debris off your property and installs vinyl, wood, aluminum, chain link, composite or steel in its place.",
            "badges": ["Licensed &amp; Insured", "Old Fence Out, New Fence In",
                       '<a href="warranty.html" style="color:inherit">76-Week Workmanship Warranty</a>', "Family Owned &amp; Locally Operated"],
        },
    },
    "reviews": {"picks": ['jacqueline', 'gooch', 'elizabeth_h', 'angel', 'michael_c', 'kelsey'], "lead": "5-star Google reviews from customers of our Lutz and Tampa offices."},
    "financing": {"lead": "Pay for your new fence over time with Wisetack, with plans up to 24 months for Lutz and Tampa Bay homeowners."},
    "care": {"local": {"title": "Fence Care in Lutz &amp; Pasco", "paragraphs": [
        "Our summer storms and sprinkler systems keep fences wet for long stretches. Aim sprinklers away from the fence and keep mulch beds a few inches below the bottom rail or boards.",
        "Lakefront and wooded lots collect leaves and pine needles along the fence line — clear them out a couple of times a year so moisture doesn't sit against posts."]}},
    "hoa_guide": {
        "local": {
            "title": "HOAs Around Lutz, Land O' Lakes &amp; Wesley Chapel",
            "paragraphs": [
                "Many of the planned communities we serve — places like Wilderness Lake Preserve, Connerton, and Wiregrass Ranch — have an HOA, and some also have a CDD with its own rules about easements and drainage. Older neighborhoods may have recorded deed restrictions instead of an active association.",
                "Not sure who reviews fence requests in your neighborhood? Call us. We can usually point you to the right place to start.",
            ],
        },
    },
}

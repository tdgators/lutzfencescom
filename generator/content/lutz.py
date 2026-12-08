# -*- coding: utf-8 -*-
"""lutzfences.com — uses the default look and wording (data.py / templates); only page-specific
additions live here."""

THEME = {"hero_image": "hero/lutz-hero.webp", "hero_video": "lutz-hero.mp4",
         "bands": [("hero/lutz-detail.webp", "White vinyl privacy fence with palm shadows on a sunny Florida lawn", "Built for Florida sun and storms", "Vinyl, aluminum, wood, and composite, installed to stand up to Lutz summers."), ("hero/lutz-dusk.webp", "Florida backyard at dusk with a white privacy fence, string lights, and a screened pool", "Your backyard, finished", "Privacy for evenings outside and a pool area that meets code. Start with a free estimate.")]}  # default look otherwise

CONTENT = {
    "home": {
        "meta_description": "76 FENCE Lutz builds new fences and replaces old ones, tear-out and all, for homes and businesses in Lutz and Tampa Bay. Free estimates — call 813-669-4511.",
        "hero": {
            "lead": "New fences and fence replacements for homes and businesses across Lutz and Tampa Bay. When an old fence is past fixing, our family-owned team takes it down, clears the debris off your property and installs vinyl, wood, aluminum, chain link, composite or steel in its place.",
            "badges": ["Licensed &amp; Fully Insured", "Old Fence Out, New Fence In",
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

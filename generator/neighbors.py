# -*- coding: utf-8 -*-
"""A few links from each site's Service Areas page to the 76 FENCE Tampa sites next door.

Kept deliberately small so it reads as help for visitors, not a link network:
only 2-3 geographic neighbors per site, plain place-name link text (no "fence company"
keywords), on one page only (never in the header, footer or every page).
"""

LABELS = {
    "lutzfences.com": "Lutz &amp; Land O' Lakes",
    "brooksvillefence.com": "Brooksville",
    "northtampafencing.com": "New Tampa &amp; Tampa Palms",
    "carrollwoodfence.com": "Carrollwood &amp; Northdale",
    "westchasefence.com": "Westchase &amp; Citrus Park",
    "southtampafence.com": "South Tampa",
    "starkeyfence.com": "Starkey Ranch &amp; Odessa",
    "wesleychapelfencing.com": "Wesley Chapel",
    "springhillfences.com": "Spring Hill",
    "brandonfencing.com": "Brandon &amp; Seffner",
    "valricofence.com": "Valrico &amp; Bloomingdale",
    "zephyrhillsfencing.com": "Zephyrhills",
    "dadecityfencing.com": "Dade City",
    "plantcityfences.com": "Plant City",
    "riverviewfences.com": "Riverview",
    "fishhawkfencing.com": "FishHawk &amp; Lithia",
    "templeterracefence.com": "Temple Terrace",
}

NEIGHBORS = {
    "lutzfences.com": ["northtampafencing.com", "starkeyfence.com", "wesleychapelfencing.com"],
    "brooksvillefence.com": ["springhillfences.com", "dadecityfencing.com"],
    "northtampafencing.com": ["lutzfences.com", "templeterracefence.com", "wesleychapelfencing.com"],
    "carrollwoodfence.com": ["westchasefence.com", "northtampafencing.com", "southtampafence.com"],
    "westchasefence.com": ["carrollwoodfence.com", "starkeyfence.com"],
    "southtampafence.com": ["carrollwoodfence.com", "westchasefence.com"],
    "starkeyfence.com": ["westchasefence.com", "lutzfences.com"],
    "wesleychapelfencing.com": ["lutzfences.com", "zephyrhillsfencing.com", "northtampafencing.com"],
    "springhillfences.com": ["brooksvillefence.com", "starkeyfence.com"],
    "brandonfencing.com": ["valricofence.com", "riverviewfences.com", "templeterracefence.com"],
    "valricofence.com": ["brandonfencing.com", "fishhawkfencing.com", "plantcityfences.com"],
    "zephyrhillsfencing.com": ["wesleychapelfencing.com", "dadecityfencing.com"],
    "dadecityfencing.com": ["zephyrhillsfencing.com", "brooksvillefence.com"],
    "plantcityfences.com": ["valricofence.com", "brandonfencing.com"],
    "riverviewfences.com": ["brandonfencing.com", "fishhawkfencing.com"],
    "fishhawkfencing.com": ["riverviewfences.com", "valricofence.com"],
    "templeterracefence.com": ["northtampafencing.com", "brandonfencing.com"],
}


def neighbor_links(domain):
    """HTML paragraph for the Service Areas page, or '' if the site has no neighbors listed."""
    near = NEIGHBORS.get(domain, [])
    if not near:
        return ""
    links = [f'<a href="https://{d}/">{LABELS[d]}</a>' for d in near]
    joined = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]
    return (f'<p class="neighbor-sites">Closer to {joined}? We have local pages for those areas too, '
            f'run by the same local team.</p>')

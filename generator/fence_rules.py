"""Local fence rules shown on each site's FAQ page (#fence-rules).

Only facts read on an official city or county page or document belong here, each with its link.
Checked 16 Dec 2026. Where a fact couldn't be confirmed officially, the text says to ask the office.
"""
CHECKED = "December 2026"

_PASCO_LDC = ("https://cms1files.revize.com/pasco/Documents/Government/Public%20Notices/Ordinances/"
              "ORDINANCE%2024-45%20-%20Neighborhood%20Meeting%20Coordination%20and%20Notice%20(LDC%20Amendment).pdf")
_HCLERK = "https://hernandoclerk.com/wp-content/uploads/_Documents/Historical%20Ordinances/"

# key -> (name, permit rule, height and placement rule, [(link text, url)])
RULES = {
    "pasco": ("Unincorporated Pasco County",
        "Residential fences are on the county's permit-exempt list unless brick, block or concrete columns support them. The county still asks you to check setbacks first.",
        "Up to 4 feet in the front yard or in front of the house, and up to 6 feet in side and rear yards. Corner and waterfront lots have extra rules, and chain link can't be visible from certain main roads.",
        [("Pasco permit exemptions", "https://cms1files.revize.com/pasco/Documents/Services/Building%20Construction/Permits%20And%20Forms/Miscellaneous%20Permits/Permit%20Exemptions_7.2026%20-%20ADA.pdf"),
         ("Pasco code, Section 1003", _PASCO_LDC)]),
    "hillsborough": ("Unincorporated Hillsborough County",
        "The county lists PVC, wood and chain link fences as not needing a permit. Concrete and electric fences do.",
        "Zoning rules still apply to every fence. The county asks you to call its zoning counselors at (813) 272-5600 about the limits for your address.",
        [("Hillsborough permit exemptions", "https://hcfl.gov/businesses/permits-and-records/permits/work-exempt-from-permits"),
         ("Hillsborough zoning help", "https://hcfl.gov/businesses/zoning/zoning-information-and-counseling")]),
    "hernando": ("Unincorporated Hernando County",
        "County code requires a permit for fences 7 feet or taller. Shorter residential fences are on the exempt list unless brick, block or concrete columns support them. Call Zoning at 352-754-4048 to confirm before you build.",
        "Up to 4 feet in the front yard, and at least 25% open, such as picket or chain link. Up to 8 feet in side and rear yards. A rear fence next to water, a golf course or a common area is limited to 4 feet and must be at least 25% open.",
        [("Hernando permit exemptions", "https://www.hernandocounty.us/media/q1oat1te/items-not-requiring-a-building-permit-document.pdf"),
         ("Hernando permit ordinance", _HCLERK + "2024/Ordinance-No.-2024-11.pdf"),
         ("Hernando fence code", _HCLERK + "2021%20and%20Earlier/2004/Ordinance-No.-2004-12.pdf")]),
    "tampa": ("City of Tampa",
        "Ask Construction Services at (813) 274-3100 whether your fence needs a permit. Homes in historic districts can need a separate design review.",
        "In the front yard, up to 3 feet if solid or 4 feet if you can see through it. Up to 6 feet in side and rear yards.",
        [("Tampa zoning guide", "https://www.tampa.gov/sites/default/files/document/2023/abcs-of-zoning-module-one.pdf"),
         ("Tampa residential permits", "https://www.tampa.gov/construction-services/residential-permits")]),
    "templeterrace": ("City of Temple Terrace",
        "A permit is required to install a fence or wall. The application needs a survey showing easements and the fence line, plus the materials and height.",
        "Height and material limits depend on the yard, and front yards are stricter. Call permitting at (813) 506-6460 for your lot.",
        [("Temple Terrace fence rules", "https://www.templeterrace.gov/294/Fence-Wall-Maintenance")]),
    "plantcity": ("City of Plant City",
        "The city's exemption list includes PVC, wood and chain link fences, while concrete and electric fences need a permit. Confirm with Building at (813) 659-4254.",
        "The city asks you to check fence requirements and setbacks with Planning and Zoning, (813) 659-4258, before you build.",
        [("Plant City permit exemptions", "https://www.plantcitygov.com/departments/development/building/permit_exemption.php")]),
    "zephyrhills": ("City of Zephyrhills",
        "The city requires a permit for new and replacement fences, with a plot plan showing property lines, easements and water meters.",
        "Up to 4 feet within the 20-foot front setback, and up to 6 feet on the sides and rear. The finished side faces out.",
        [("Zephyrhills fence requirements", "https://www.zephyrhills.gov/506/Fence-Requirements")]),
    "dadecity": ("City of Dade City",
        "The city has a fence permit application that asks for a site plan. Call the building department at 352-521-1460 to confirm what your fence needs.",
        "Up to 4 feet and no more than 50% solid in the front yard, and up to 6 feet in side and rear yards. The city doesn't allow chain link along public rights-of-way.",
        [("Dade City permit applications", "https://www.dadecityfl.com/business_development/building_permits_applications/index.php"),
         ("Dade City fencing standards", "https://cms9files.revize.com/dadecityfl/Document_Center/Department/Building/Building%20Permit%20Requirements/Article%206_Development%20Standards.pdf")]),
    "sanantonio": ("City of San Antonio",
        "Fences go through city review first, with an application and a site plan. The Dade City Building Department then issues the permit.",
        "Ask the city at 352-588-2127 about height and placement.",
        [("San Antonio application steps", "https://www.sanantonioflorida.org/230/Step-by-Step-Application-Process")]),
    "newportrichey": ("City of New Port Richey",
        "The city requires a permit for new and replacement fences.",
        "Ask the Development Department at 727-853-1047 about height limits, especially for front yards and lots near the river.",
        [("New Port Richey Building Division", "https://www.cityofnewportrichey.org/Business/Development/Building-Division")]),
    "portrichey": ("City of Port Richey",
        "The city requires a permit for new and replacement fences, with a plan or survey showing the fence's location and height.",
        "Ask Development Services at 727-816-1900 about height limits, especially on the water.",
        [("Port Richey permit FAQ", "https://www.cityofportrichey.gov/DocumentCenter/View/1141/FAQs-113-MB")]),
    "brooksville": ("City of Brooksville",
        "The city has its own fence rules, separate from the county's. Call 352-540-3853 before you build.",
        "Many Brooksville mailing addresses are outside the city limits, where Hernando County's rules apply instead.",
        [("Brooksville permitting", "https://www.cityofbrooksville.us/480/Permitting-Information")]),
}

# Which rules each site shows, nearest first.
SITE_RULES = {
    "lutzfences.com": ["pasco", "hillsborough", "hernando", "newportrichey", "portrichey", "zephyrhills", "dadecity", "sanantonio", "brooksville"],
    "brooksvillefence.com": ["hernando", "brooksville", "pasco"],
    "springhillfences.com": ["hernando", "pasco"],
    "northtampafencing.com": ["tampa", "hillsborough", "templeterrace"],
    "carrollwoodfence.com": ["hillsborough", "tampa"],
    "westchasefence.com": ["hillsborough", "tampa"],
    "southtampafence.com": ["tampa"],
    "starkeyfence.com": ["pasco", "hillsborough"],
    "wesleychapelfencing.com": ["pasco"],
    "brandonfencing.com": ["hillsborough"],
    "valricofence.com": ["hillsborough", "plantcity"],
    "riverviewfences.com": ["hillsborough"],
    "fishhawkfencing.com": ["hillsborough"],
    "plantcityfences.com": ["plantcity", "hillsborough"],
    "zephyrhillsfencing.com": ["zephyrhills", "pasco"],
    "dadecityfencing.com": ["dadecity", "pasco", "sanantonio"],
    "templeterracefence.com": ["templeterrace", "tampa", "hillsborough"],
}

POOL_LAW = "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0500-0599/0515/Sections/0515.29.html"


def rules_section(site):
    cards = ""
    for key in SITE_RULES[site['domain']]:
        name, permit, height, links = RULES[key]
        src = " &middot; ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in links)
        cards += f"""
<div class="card">
  <h3>{name}</h3>
  <p><strong>Permit:</strong> {permit}</p>
  <p><strong>Height and placement:</strong> {height}</p>
  <p>Official source: {src}</p>
</div>"""
    n = len(SITE_RULES[site['domain']])
    return f'''
<section class="section section-alt" id="fence-rules" style="scroll-margin-top:60px">
  <div class="container">
    <h2>Local Fence Rules Around {site['city']}</h2>
    <p>Fence rules change from one city or county to the next, so start with whoever governs your address. Your HOA can be stricter. You submit any permit as the property owner, and we give you a fence diagram to go with it.</p>
    <div class="grid {'grid-2' if n > 1 else ''}">{cards}
    </div>
    <p><strong>Have a pool?</strong> <a href="{POOL_LAW}" target="_blank" rel="noopener">Florida law</a> has its own rules for a fence used as a pool barrier, including a height of at least 4 feet and gates that close and latch on their own.</p>
    <p class="consent">Checked {CHECKED} for typical homes. Rules change, so confirm with the city or county before you build.</p>
  </div>
</section>
'''

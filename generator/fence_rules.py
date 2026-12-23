"""Local fence rules shown on each site's FAQ page (#fence-rules).

Only facts read on an official city or county page or document belong here, each with its link.
Links and phone numbers checked 16 Dec 2026.
"""
_PASCO_LDC = ("https://cms1files.revize.com/pasco/Documents/Government/Public%20Notices/Ordinances/"
              "ORDINANCE%2024-45%20-%20Neighborhood%20Meeting%20Coordination%20and%20Notice%20(LDC%20Amendment).pdf")
_HCLERK = "https://hernandoclerk.com/wp-content/uploads/_Documents/Historical%20Ordinances/"

# key -> (name, general note, office phone or "", [(link text, url)]). No heights, permit thresholds or exemptions:
# local codes change, so the page sends people to the office and the official source (Tom, Dec 2026).
RULES = {
    'pasco': ('Unincorporated Pasco County',
        'The county sets the rules for homes outside city limits. What applies can depend on the material, the height and where the fence sits on your lot.',
        '',
        [('Pasco permit exemptions', 'https://cms1files.revize.com/pasco/Documents/Services/Building%20Construction/Permits%20And%20Forms/Miscellaneous%20Permits/Permit%20Exemptions_7.2026%20-%20ADA.pdf'), ('Pasco code, Section 1003', 'https://cms1files.revize.com/pasco/Documents/Government/Public%20Notices/Ordinances/ORDINANCE%2024-45%20-%20Neighborhood%20Meeting%20Coordination%20and%20Notice%20(LDC%20Amendment).pdf')]),
    'hillsborough': ('Unincorporated Hillsborough County',
        "County rules cover homes outside Tampa, Temple Terrace and Plant City. Even when a fence doesn't need a permit, zoning rules can still apply.",
        'Hillsborough zoning counselors, (813) 272-5600',
        [('Hillsborough permit exemptions', 'https://hcfl.gov/businesses/permits-and-records/permits/work-exempt-from-permits'), ('Hillsborough zoning help', 'https://hcfl.gov/businesses/zoning/zoning-information-and-counseling')]),
    'hernando': ('Unincorporated Hernando County',
        'The county sets the rules outside Brooksville city limits. Front yards, corner lots and lots along water or common areas can be treated differently.',
        'Hernando County Zoning, 352-754-4048',
        [('Hernando permit exemptions', 'https://www.hernandocounty.us/media/q1oat1te/items-not-requiring-a-building-permit-document.pdf'), ('Hernando permit ordinance', 'https://hernandoclerk.com/wp-content/uploads/_Documents/Historical%20Ordinances/2024/Ordinance-No.-2024-11.pdf'), ('Hernando fence code', 'https://hernandoclerk.com/wp-content/uploads/_Documents/Historical%20Ordinances/2021%20and%20Earlier/2004/Ordinance-No.-2004-12.pdf')]),
    'tampa': ('City of Tampa',
        "Homes inside Tampa city limits follow the city's rules. Homes in a historic district can need a separate design review.",
        'Tampa Construction Services, (813) 274-3100',
        [('Tampa zoning guide', 'https://www.tampa.gov/sites/default/files/document/2023/abcs-of-zoning-module-one.pdf'), ('Tampa residential permits', 'https://www.tampa.gov/construction-services/residential-permits')]),
    'templeterrace': ('City of Temple Terrace',
        'The city has its own fence rules and permit process, separate from Tampa and the county.',
        'Temple Terrace permitting, (813) 506-6460',
        [('Temple Terrace fence rules', 'https://www.templeterrace.gov/294/Fence-Wall-Maintenance')]),
    'plantcity': ('City of Plant City',
        "Homes inside the city limits follow Plant City's rules. Many Plant City mailing addresses are in the county instead.",
        'Plant City Building, (813) 659-4254. Planning and Zoning, (813) 659-4258',
        [('Plant City permit exemptions', 'https://www.plantcitygov.com/departments/development/building/permit_exemption.php')]),
    'zephyrhills': ('City of Zephyrhills',
        "The city has its own fence requirements and permit process. Many Zephyrhills mailing addresses are outside the city, where Pasco County's rules apply.",
        '',
        [('Zephyrhills fence requirements', 'https://www.zephyrhills.gov/506/Fence-Requirements')]),
    'dadecity': ('City of Dade City',
        "The city has its own fence standards and permit process. Outside the city limits, Pasco County's rules apply.",
        'Dade City building department, 352-521-1460',
        [('Dade City permit applications', 'https://www.dadecityfl.com/business_development/building_permits_applications/index.php'), ('Dade City fencing standards', 'https://cms9files.revize.com/dadecityfl/Document_Center/Department/Building/Building%20Permit%20Requirements/Article%206_Development%20Standards.pdf')]),
    'sanantonio': ('City of San Antonio',
        'San Antonio is its own city and has its own review process for fences.',
        'City of San Antonio, 352-588-2127',
        [('San Antonio application steps', 'https://www.sanantonioflorida.org/230/Step-by-Step-Application-Process')]),
    'newportrichey': ('City of New Port Richey',
        'The city has its own fence rules and permit process. Lots near the river can have extra requirements.',
        'New Port Richey Development Department, 727-853-1047',
        [('New Port Richey Building Division', 'https://www.cityofnewportrichey.org/Business/Development/Building-Division')]),
    'portrichey': ('City of Port Richey',
        'The city has its own fence rules and permit process. Waterfront lots can have extra requirements.',
        'Port Richey Development Services, 727-816-1900',
        [('Port Richey permit FAQ', 'https://www.cityofportrichey.gov/DocumentCenter/View/1141/FAQs-113-MB')]),
    'brooksville': ('City of Brooksville',
        "The city has its own fence rules, separate from the county's. Many Brooksville mailing addresses are outside the city, where Hernando County's rules apply.",
        'City of Brooksville, 352-540-3853',
        [('Brooksville permitting', 'https://www.cityofbrooksville.us/480/Permitting-Information')]),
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
        name, note, phone, links = RULES[key]
        src = " &middot; ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in links)
        call = f"\n  <p><strong>Who to ask:</strong> {phone}</p>" if phone else ""
        cards += f"""
<div class="card">
  <h3>{name}</h3>
  <p>{note}</p>{call}
  <p>Official source: {src}</p>
</div>"""
    n = len(SITE_RULES[site['domain']])
    return f'''
<section class="section section-alt" id="fence-rules" style="scroll-margin-top:60px">
  <div class="container">
    <h2>Local Fence Rules Around {site['city']}</h2>
    <p>Every city and county has its own fence codes and ordinances, and they change. Height, placement and permit requirements can depend on your address, your yard and the type of fence. We check the current local requirements before we build. If you need a permit, you submit it as the property owner, and we give you a fence diagram to go with it. Your HOA may have its own rules too.</p>
    <div class="grid {'grid-2' if n > 1 else ''}">{cards}
    </div>
    <p><strong>Have a pool?</strong> A fence used as a pool barrier also has to meet <a href="{POOL_LAW}" target="_blank" rel="noopener">Florida's pool safety law</a>. Tell us about the pool early so we can plan for it.</p>
    <p class="consent">This is general information. The city or county has the final word on what your property needs.</p>
  </div>
</section>
'''

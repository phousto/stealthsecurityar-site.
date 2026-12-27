# Site content for stealthsecurityar.com. Edit text here, then run build.py.
# Facts kept to what Stealth Security publishes today; nothing invented
# (no license numbers, client names, reviews or response-time promises).

SITE = dict(
    name="Stealth Security",
    legal="Stealth Security, LLC",
    url="https://stealthsecurityar.com",
    app_url="https://app.stealthsecurityar.com",
    phone_display="1-479-746-8298",
    phone_tel="+14797468298",
    email="support@stealthsecurityar.com",
    city="Clarksville", region="AR",
    facebook="https://www.facebook.com/185744284629912",
    tagline="Arkansas-based security, fire alarm, surveillance and managed IT.",
    license_no="CMPY.0003284",
    license_class="Class E Alarm Systems Company (Unrestricted)",
    license_by="Arkansas State Police",
)

SERVICES = [
  dict(slug="fire-alarm", short="Fire Alarm Systems", icon="flame",
    title="Commercial Fire Alarm Systems",
    meta="Fire alarm installation, inspection, testing, monitoring and repair for Arkansas businesses. Fire-Lite, Honeywell, Silent Knight, Bosch and Napco.",
    card="Code-compliant fire alarm design, installation, inspections, testing, monitoring and service.",
    lead="Stealth Security installs, inspects, tests, monitors, programs and repairs commercial fire alarm systems throughout Arkansas.",
    body=[
      "A fire alarm system only protects a building if it works on the day it is needed and passes inspection the rest of the year. We design systems to NFPA 72 and the Arkansas Fire Prevention Code, document every inspection, and keep the paperwork ready for your fire marshal and insurance carrier.",
      "Whether you are opening a new building, finishing out a tenant space or replacing an aging panel, we handle the system from layout through final acceptance testing, then stay on as your service and monitoring provider.",
    ],
    groups=[
      ("Installation", ["New construction", "Tenant finish-outs", "Building expansions", "System upgrades and panel replacements"]),
      ("Inspection and testing", ["Annual inspections", "Semi-annual testing", "Compliance documentation", "Deficiency correction"]),
      ("Monitoring", ["24/7 central station monitoring", "Emergency dispatch", "Trouble and supervisory alerts"]),
      ("Service and repair", ["Troubleshooting", "Device replacement", "Panel programming"]),
    ],
    brands=["Fire-Lite", "Honeywell", "Silent Knight", "Bosch", "Napco"],
    products=[
      ("Fire-Lite Alarms", "by Honeywell",
       "Addressable fire alarm control panels for small to mid-size commercial buildings, using Fire-Lite's LiteSpeed protocol for fast device response, plus conventional 2-, 4-, 5- and 10-zone panels for simpler sites. A dependable, easy-to-service choice for offices, retail, churches and light industrial buildings."),
      ("Silent Knight", "by Honeywell",
       "IFP-series addressable fire alarm panels that scale from smaller sites (IFP-50) to medium and large facilities (IFP-100 and IFP-1000), with voice-evacuation versions for buildings that need spoken emergency instructions. A strong fit for schools, clinics and multi-building campuses."),
    ],
    cta="Schedule fire alarm service"),
  dict(slug="security-systems", short="Security Systems", icon="shield",
    title="Smart Security Systems",
    meta="Residential and commercial intrusion alarm systems with mobile app control and professional monitoring across Arkansas.",
    card="Residential and commercial intrusion alarms with mobile app control and professional monitoring.",
    lead="Protect your family, employees, inventory and property with a professionally installed alarm system you can control from your phone.",
    body=[
      "We install intrusion alarm systems for homes, shops, offices and warehouses: door and window sensors, motion detection, glass-break sensors and keypads, all tied to an app so you can arm, disarm and check status from anywhere.",
      "Every system can be professionally monitored, so a real alarm reaches a person who can dispatch help, not just a notification you might miss.",
    ],
    groups=[
      ("Systems", ["Commercial intrusion alarms", "Home security systems", "Door, window and motion sensors", "Glass-break detection"]),
      ("Control", ["Mobile app arming and disarming", "User codes and schedules", "Real-time alerts"]),
      ("Monitoring", ["Professional 24/7 monitoring", "Emergency dispatch"]),
    ],
    brands=["Napco"],
    products=[
      ("Napco Prima", "one system for alarm, cameras and smart controls",
       "Prima puts your alarm, cameras, video doorbell, smoke and CO detection, and smart locks, lights and thermostat on one 7-inch touchscreen and one phone app. Arm the building, see who's at the door, check a camera or lock up from anywhere. It stays connected over both Wi-Fi and cellular, so the alarm still reaches the monitoring center if your internet goes down."),
    ],
    feature=dict(eyebrow="Opening a new business?",
      title="Start with Napco Prima",
      lead="Prima gives a new shop, office or restaurant a complete security system from day one, without running wires through a building you just finished.",
      points=[
        "One touchscreen and one app for the alarm, cameras, doorbell and door locks",
        "See and talk to whoever is at the door from your phone",
        "Get an alert on your phone when the alarm is armed, disarmed or set off",
        "Give each employee their own code, and change or remove it anytime",
        "Smoke and carbon monoxide detection on the same system",
        "Wi-Fi and cellular, so it keeps working when the internet doesn't",
        "Professional 24/7 monitoring available",
        "Add cameras, doors and sensors as your business grows",
      ],
      cta="Get a Prima quote for your business"),
    cta="Get a security system quote"),
  dict(slug="cctv-surveillance", short="CCTV & Surveillance", icon="camera",
    title="Commercial Camera Systems",
    meta="Commercial CCTV and surveillance camera systems in Arkansas with AI video analytics, remote viewing and license plate recognition.",
    card="Camera systems with AI detection, remote viewing and license plate recognition.",
    lead="Modern surveillance systems that improve security, accountability and visibility across one site or many.",
    body=[
      "Today's IP camera systems do far more than record. AI analytics can tell a person from a passing car, alert you to activity after hours, and let you find an event in seconds instead of scrubbing through hours of footage.",
      "We plan camera placement around what you actually need to see, from entrances and registers to parking lots, loading docks and job sites, and set up secure remote viewing on your phone and computer.",
    ],
    groups=[
      ("Camera solutions", ["Commercial surveillance", "AI video analytics", "Remote viewing", "Multi-location monitoring"]),
      ("Specialty systems", ["License plate recognition", "Warehouse monitoring", "Parking lot surveillance", "Construction site cameras"]),
    ],
    brands=["Ubiquiti UniFi Protect", "Uniview", "Reolink", "Professional IP systems"],
    products=[
      ("Uniview", "professional NVR camera systems",
       "Uniview (UNV) cameras and recorders for businesses that need sharp video day and night, AI detection that tells people from vehicles, and license plate capture. Footage records to a recorder on site, and you view every camera from the EZView app or a computer. A strong fit for clinics, schools, shops and multi-building properties."),
      ("Ubiquiti UniFi Protect", "cameras with no monthly license fees",
       "UniFi Protect cameras record to a recorder at your building, so your video stays on site and you don't pay a per-camera subscription. View every camera, search footage and get alerts from the UniFi Protect app, and add doorbells and more cameras as you grow."),
      ("Reolink", "affordable cameras for homes and small sites",
       "Reolink cameras and recorders give homes, small offices, shops and barns clear video and phone alerts at a lower price. Options include wire-free battery and solar cameras and 4G cellular cameras for places with no internet or power, like gates, fields and job sites."),
    ],
    packages=dict(eyebrow="Camera packages", title="Camera systems sized to your property",
      lead="Every package includes a site walk, camera placement plan, installation, recorder setup and phone viewing. Choose Uniview, UniFi Protect or Reolink to fit your budget.",
      tiers=[
        dict(name="Starter", size="4 cameras", items=["4 cameras", "Recorder with local storage", "Phone and computer viewing", "Motion and person alerts"], best="Homes, small offices, shops and barns"),
        dict(name="Business", size="8 cameras", items=["8 cameras", "AI recorder that tells people from vehicles", "Entrances, registers and parking covered", "Remote viewing for owners and managers"], best="Retail, clinics, offices and restaurants", featured=True),
        dict(name="Property", size="16 cameras and up", items=["16 or more cameras", "Multiple recorders or buildings", "License plate capture", "Wireless links between buildings"], best="Schools, campuses, farms and warehouses"),
      ],
      cta="Get a camera system quote"),
    feature=dict(eyebrow="Already have cameras?",
      title="Camera care plans",
      lead="Cameras get dirty, drives fill up and recorders quietly stop recording. A care plan keeps your system working so the video is there when you need it.",
      points=[
        "We monitor every camera and recorder and get alerted when one goes offline",
        "Regular lens cleaning and inspection on a set schedule",
        "Recorder drive and recording-history checks",
        "Firmware updates for cameras and recorders",
        "Repair labor for covered cameras included; parts quoted separately",
        "Works with Uniview, UniFi Protect, Reolink and most IP systems",
      ],
      cta="Ask about a camera care plan"),
    cta="Get a camera system estimate"),
  dict(slug="access-control", short="Access Control", icon="key",
    title="Access Control Solutions",
    meta="Card, key fob and mobile access control systems for Arkansas businesses. Control who enters your building and when.",
    card="Control who enters your building while improving security and accountability.",
    lead="Control who enters your building and when, and know who came and went.",
    body=[
      "Access control replaces keys you can't track with credentials you can issue, schedule and revoke in seconds. When an employee leaves, you turn off their card instead of rekeying the building.",
      "We install systems from a single door to multi-building campuses, with door schedules, audit logs and remote management.",
    ],
    groups=[
      ("Solutions", ["Card access systems", "Key fob credentials", "Mobile credentials", "Electronic locks", "Multi-door systems"]),
      ("Benefits", ["Employee accountability", "Remote management", "Door schedules", "Entry audit logs"]),
    ],
    brands=["Ubiquiti UniFi Access"],
    products=[
      ("Ubiquiti UniFi Access", "door access on the same system as your network and cameras",
       "UniFi Access readers and hubs let employees open doors with a card, fob or their phone, with schedules and entry logs managed from the same UniFi app as your cameras and network. Pair it with UniFi Protect to see video of who came through a door."),
    ],
    cta="Get an access control quote"),
  dict(slug="managed-it", short="Managed IT Services", icon="server",
    title="Managed IT Services for Arkansas Businesses",
    meta="Managed IT for Arkansas businesses from $55 per device: monitoring, patching, Malwarebytes, offsite backup, help desk, Microsoft 365 and ByteSpeed hardware.",
    card="Proactive support, cybersecurity, Microsoft 365 management and network solutions.",
    lead="Reduce downtime and improve cybersecurity with proactive IT management from a local team.",
    body=[
      "Managed IT means we watch your computers, servers and network before something breaks: installing updates, keeping antivirus current and fixing problems remotely, often before your staff notices.",
      "Because we also install your cameras, alarms and access control, you have one local company accountable for the technology that keeps your business running and secure.",
    ],
    groups=[
      ("Managed services", ["Remote monitoring", "Patch management", "Antivirus management", "Help desk support"]),
      ("Hardware", ["ByteSpeed desktops, laptops and servers", "Lenovo ThinkPad and ThinkCentre", "Esports and computer labs", "Setup, imaging and installation"]),
      ("Microsoft 365", ["Exchange", "Teams", "SharePoint", "OneDrive", "Copilot"]),
      ("Network services", ["Ubiquiti UniFi gateways, switches and Wi-Fi", "Firewalls", "Ruckus Wi-Fi", "Cradlepoint 5G backup internet", "VPNs"]),
      ("Cybersecurity", ["Malwarebytes endpoint protection", "Email security", "Offsite backups", "Security awareness"]),
    ],
    brands=[],
    products=[
      ("ByteSpeed", "computers and servers",
       "Desktops, laptops, workstations and servers built to order in the U.S. by ByteSpeed, which supplies schools, healthcare, government and businesses. ByteSpeed computers come with a 5-year warranty and free lifetime U.S.-based tech support, and we spec, configure, image and install them for you."),
      ("Gravity by ByteSpeed", "esports and high-performance PCs",
       "Custom gaming and high-performance PCs for school esports teams and computer labs, plus esports furniture, Logitech G gear, streaming and shoutcasting equipment, and team-logo builds. The same machines handle Adobe, CAD, engineering and AI work."),
      ("Ubiquiti UniFi networking", "gateways, switches and Wi-Fi",
       "UniFi gateways, switches and Wi-Fi access points managed together from one dashboard and app. It's business-grade networking at a small-business price, and it ties in with UniFi cameras and door access so your whole building runs on one system."),
      ("Wi-Fi and backup internet", "Ruckus and Cradlepoint",
       "Ruckus Wi-Fi that covers the whole building, from classrooms and offices to warehouses, and Cradlepoint LTE and 5G routers that keep your registers, phones and alarm connected when your main internet goes down. Cradlepoint also puts internet on job sites and in vehicles."),
      ("Lenovo", "business laptops and desktops",
       "Lenovo ThinkPad laptops and ThinkCentre desktops for offices that want a widely available business-class brand. We set them up, enroll them in management and keep them patched."),
      ("Malwarebytes", "endpoint protection",
       "Malwarebytes business endpoint protection (now sold as ThreatDown) guards your computers against malware and ransomware. We deploy it, watch its alerts and handle cleanup if something gets through."),
      ("Offsite backups", "encrypted, tested, recoverable",
       "Automatic backups of servers and key computers copied off-site and encrypted, so a fire, theft, failed drive or ransomware attack doesn't take your data with it. We monitor every backup job and test restores, because a backup only counts if it comes back."),
    ],
    cta="Schedule a free IT assessment"),
  dict(slug="wifi-networking", short="Wi-Fi & Networking", icon="wifi",
    title="Business Wi-Fi and Networking",
    meta="Ubiquiti UniFi Wi-Fi packages for Arkansas businesses, schools and farms: gateways, switches, access points, guest Wi-Fi and wireless links between buildings.",
    card="UniFi Wi-Fi packages that cover your whole building, with guest Wi-Fi and secure networks.",
    lead="Fast, reliable Wi-Fi in every room, a secure network behind it, and one local team to call when something drops.",
    body=[
      "Most Wi-Fi problems come from a single consumer router trying to cover a whole building. We replace it with business access points placed where your people actually work, a proper gateway and firewall, and switches that power your access points and cameras.",
      "We build on Ubiquiti UniFi, so your Wi-Fi, network, cameras and door access can all be managed from one dashboard. Staff, guest, camera and payment devices each get their own network, so a guest on your Wi-Fi can't reach your computers.",
    ],
    groups=[
      ("Wi-Fi", ["Indoor and outdoor access points", "Guest Wi-Fi with its own password", "Coverage for shops, barns and warehouses", "Site survey and access point placement"]),
      ("Network", ["UniFi gateways and firewalls", "PoE switches for access points and cameras", "Separate staff, guest and camera networks", "VPN for remote access"]),
      ("Between buildings", ["Point-to-point wireless bridges", "Fiber and Cat6 cabling", "Cellular backup internet"]),
      ("Ongoing care", ["24/7 network monitoring", "Firmware updates", "Remote and on-site support"]),
    ],
    brands=["Ubiquiti UniFi", "Ruckus", "Cradlepoint"],
    products=[
      ("Ubiquiti UniFi", "gateways, switches and Wi-Fi",
       "UniFi Cloud Gateways, PoE switches and Wi-Fi 6 and 7 access points, all managed from one app. Business-grade performance without enterprise license fees, and it ties in with UniFi Protect cameras and UniFi Access doors."),
      ("UniFi building bridges", "wireless links between buildings",
       "Connect a shop, barn, second office or gate to your main network without trenching cable. A pair of UniFi bridge radios links buildings hundreds of feet to miles apart, so cameras and Wi-Fi in the outbuilding work like they're in the main building."),
      ("Ruckus and Cradlepoint", "high-density Wi-Fi and backup internet",
       "Ruckus access points for busy classrooms and large venues, and Cradlepoint LTE and 5G routers that keep registers, phones and alarms online when your main internet goes down."),
    ],
    packages=dict(eyebrow="Wi-Fi packages", title="UniFi Wi-Fi packages",
      lead="Every package includes a walk-through, access point placement, installation, configuration and guest Wi-Fi. Cabling is quoted per site.",
      tiers=[
        dict(name="Small Office", size="up to about 3,000 sq ft", items=["UniFi Cloud Gateway with firewall", "PoE switch", "2 Wi-Fi access points", "Staff and guest Wi-Fi"], best="Small offices, shops and homes"),
        dict(name="Business", size="up to about 10,000 sq ft", items=["UniFi gateway and 24-port PoE switch", "4 to 6 Wi-Fi access points", "Separate staff, guest and camera networks", "Ready for UniFi cameras and door access"], best="Clinics, churches, restaurants and offices", featured=True),
        dict(name="Campus", size="multiple buildings", items=["Gateway and switches in each building", "Indoor and outdoor access points", "Wireless bridges or fiber between buildings", "Coverage for shops, barns and yards"], best="Schools, farms, warehouses and campuses"),
      ],
      cta="Get a Wi-Fi quote"),
    cta="Get a Wi-Fi and networking quote"),
]

PRICING = [
  dict(name="Essentials", price="$55", unit="per device / month", featured=False,
       intro="", items=["24/7 monitoring", "Patch management", "Malwarebytes endpoint protection", "Offsite backup", "Asset tracking"],
       best="Small offices, retail"),
  dict(name="Business", price="$125", unit="per user / month", featured=True,
       intro="Everything in Essentials for all of a user's devices, plus:", items=["Help desk support", "Microsoft 365 support", "Vendor coordination", "Security monitoring"],
       best="Growing businesses"),
  dict(name="Complete", price="$175+", unit="per user / month", featured=False,
       intro="Everything in Business, plus:", items=["Backup and disaster recovery planning", "Compliance support", "Cybersecurity management", "Strategic IT planning", "Co-managed IT"],
       best="Healthcare, multi-site organizations, larger businesses"),
]
PRICING_NOTES = [
  "Malwarebytes protection and offsite backup are included in every plan.",
  "Servers: $150 per server / month.",
  "Every plan starts with a free IT assessment, so you know exactly what you'll pay before you sign.",
]

# Stand-alone services for organizations that don't need a full managed plan.
# Columns: service, unit, standard price, schools/churches/nonprofits price
ADDONS = [
  dict(group="Malwarebytes (ThreatDown) endpoint detection and response",
       lead="Malwarebytes on each computer, with Stealth Security watching its alerts and cleaning up threats.",
       rows=[
         ("Workstation or laptop", "per device / month", "$5", "$3"),
         ("Server", "per server / month", "$10", "$6"),
       ]),
  dict(group="Offsite cloud backup",
       lead="Encrypted nightly backups to the cloud, so a failed server or PC can be restored to new hardware.",
       rows=[
         ("Server, or virtual host (covers all of its VMs)", "per month, 500 GB included", "$99", "$79"),
         ("Workstation or laptop", "per device / month", "$12", "$10"),
         ("Additional storage", "per TB / month", "$75", "$60"),
       ]),
]
ADDON_NOTES = [
  "Schools, churches and nonprofits pay the reduced rate. Annual billing is available to match your budget year.",
  "Both services are already included in the Essentials, Business and Complete plans above.",
]


INDUSTRIES = [
  dict(slug="healthcare", name="Healthcare & Clinics",
    meta="Security, access control, cameras and compliance-minded managed IT for Arkansas clinics and healthcare offices.",
    lead="Clinics and medical offices need protected records, controlled access to back-of-house areas, and systems that stay up during patient hours.",
    needs=["Access control for medication rooms and records areas", "Camera coverage of entrances and parking", "Fire alarm inspection documentation", "Backups, email security and compliance support"]),
  dict(slug="schools-nonprofits", name="Schools, Churches & Nonprofits",
    meta="Fire alarm, access control, cameras and IT for Arkansas schools, churches and nonprofit organizations.",
    lead="Organizations that serve the public need safe buildings and dependable technology on a careful budget.",
    needs=["Door schedules that lock and unlock automatically", "Fire alarm testing and inspections", "Cameras for entrances, hallways and parking lots", "Managed IT and network support for staff and classrooms", "Esports and computer labs built on ByteSpeed PCs"]),
  dict(slug="retail-restaurants", name="Retail & Restaurants",
    meta="Cameras, alarms and IT for Arkansas retail stores and restaurants, with remote viewing from your phone.",
    lead="Shrink, after-hours break-ins and a point-of-sale outage all cost money. The right systems prevent most of it.",
    needs=["Cameras over registers, entrances and stock rooms", "Intrusion alarms with mobile app control", "Reliable networks and Wi-Fi for point of sale", "Fire alarm service and inspections"]),
  dict(slug="industrial-construction", name="Industrial, Warehouse & Construction",
    meta="Warehouse cameras, license plate recognition, construction site cameras and access control across Arkansas.",
    lead="Large sites, high-value equipment and materials, and trucks coming and going need more than a few cameras.",
    needs=["Warehouse and yard surveillance", "License plate recognition at gates", "Temporary construction site cameras", "Access control for multiple buildings"]),
  dict(slug="offices-professional", name="Offices & Professional Services",
    meta="Managed IT, Microsoft 365, cybersecurity and building security for Arkansas offices and professional firms.",
    lead="Your team runs on email, files and a network that has to work every morning.",
    needs=["Managed IT and help desk", "Microsoft 365 setup and management", "Cybersecurity and backups", "Access control and alarms for after hours"]),
]

TOWNS = [
  dict(slug="clarksville", name="Clarksville", area="Clarksville and Johnson County",
    meta="Security systems, fire alarms, cameras, access control and managed IT in Clarksville, AR, from a company based here.",
    paras=[
      "Clarksville is home base for Stealth Security. We live and work in Johnson County, so when a business on Main Street, a shop out on the highway or a family home in town needs a security system or an IT fix, the company you call is local.",
      "We install and service fire alarm systems for Clarksville businesses, schools and organizations, including inspections and the documentation your fire marshal and insurer ask for. We also set up camera systems, intrusion alarms and access control, and provide managed IT and Microsoft 365 support for local offices.",
      "Being nearby means site visits, estimates and service calls without waiting on a national company to send someone from out of town.",
    ],
    nearby="Lamar, Coal Hill, Hartman, Knoxville, London and the rest of Johnson County"),
  dict(slug="russellville", name="Russellville", area="Russellville and Pope County",
    meta="Fire alarm, security, camera, access control and managed IT services for Russellville, AR businesses and homes.",
    paras=[
      "Russellville is just down I-40 from our Clarksville base, and businesses across Pope County rely on Stealth Security for fire alarm, security and IT work.",
      "From retail and restaurants along the main corridors to offices, clinics and industrial sites, we design camera systems, intrusion alarms and access control around how each building is actually used. Our fire alarm team handles installation, inspection, testing and repair, and our managed IT service keeps computers, networks and Microsoft 365 running.",
      "Because security and IT are handled by one local company, there is one number to call and one team accountable for the whole system.",
    ],
    nearby="Dover, Atkins, Pottsville, London and Pope County"),
  dict(slug="ozark", name="Ozark", area="Ozark and Franklin County",
    meta="Security systems, fire alarms, cameras and managed IT for Ozark, AR and Franklin County.",
    paras=[
      "Stealth Security serves Ozark and Franklin County from our home base in neighboring Johnson County.",
      "We install and service fire alarm systems, intrusion alarms, surveillance cameras and access control for businesses, schools, churches and homes in the Ozark area, and provide managed IT support for local offices that need dependable computers, networks and email.",
      "Whether you need a single camera system for a shop or fire alarm inspections for a larger building, we can come out, look at the site and give you a clear quote.",
    ],
    nearby="Altus, Charleston, Mulberry and Franklin County"),
  dict(slug="fort-smith", name="Fort Smith", area="Fort Smith and the River Valley",
    meta="Commercial fire alarm, security cameras, access control and managed IT services in Fort Smith, AR.",
    paras=[
      "Stealth Security works with businesses in Fort Smith and across the western River Valley on fire alarm, security, surveillance and IT projects.",
      "Fort Smith's warehouses, manufacturers, offices and retail centers often need more than a basic alarm: multi-camera systems with AI analytics, license plate recognition at gates, access control across several doors or buildings, and fire alarm systems that pass inspection year after year. We design, install and support all of it.",
      "Our managed IT plans give Fort Smith offices proactive monitoring, patching, help desk and cybersecurity at a predictable monthly price per device.",
    ],
    nearby="Van Buren, Alma, Greenwood, Barling and Sebastian and Crawford Counties"),
  dict(slug="northwest-arkansas", name="Northwest Arkansas", area="Northwest Arkansas",
    meta="Security, fire alarm, surveillance camera, access control and managed IT services for Northwest Arkansas businesses.",
    paras=[
      "Stealth Security takes on fire alarm, security, surveillance and IT projects for businesses in Northwest Arkansas.",
      "Growing companies in the region need systems that scale: camera platforms that cover several locations from one app, access control that grows with new hires and new doors, and IT support that keeps a busy office moving. We plan for that from the first estimate.",
      "Call or request a quote to talk through your project and schedule a site visit.",
    ],
    nearby="Fayetteville, Springdale, Rogers, Bentonville and surrounding communities"),
]

# ---------------------------------------------------------------- Managed Wi-Fi pricing (approved Nov 23, 2026)
# own: customer buys the equipment (equip + setup one time, then monthly). lease: Stealth Security owns it
# (setup one time, then monthly, 24-month agreement). Prices exclude internet service and sales tax on equipment.
WIFI = dict(
  term_months=24,
  plans={
    "home": [
      dict(id="home-basic", name="Home Basic", size="Apartments and homes up to about 1,500 sq ft",
           items=["UniFi Express 7: router and Wi-Fi 7 in one", "Separate guest Wi-Fi", "Set up on the UniFi app for you"],
           own=dict(equip=249, setup=149, monthly=15), lease=dict(setup=99, monthly=29)),
      dict(id="home-plus", name="Home Plus", size="Homes about 2,000 to 3,500 sq ft", featured=True,
           items=["UniFi Cloud Gateway Max", "2 ceiling Wi-Fi 7 access points (U7 Pro)", "8-port PoE switch", "Up to 2 cable runs"],
           own=dict(equip=899, setup=399, monthly=25), lease=dict(setup=199, monthly=65)),
      dict(id="home-premium", name="Home Premium", size="Large homes, shops and patios",
           items=["UniFi Cloud Gateway Max", "3 ceiling Wi-Fi 7 access points", "1 outdoor access point", "PoE switch, up to 4 cable runs"],
           own=dict(equip=1399, setup=599, monthly=35), lease=dict(setup=299, monthly=99)),
    ],
    "business": [
      dict(id="biz-starter", name="Business Starter", size="One floor, up to about 10 staff",
           items=["UniFi Cloud Gateway Max with firewall", "2 Wi-Fi 7 access points (U7 Pro)", "8-port PoE switch",
                  "Staff, guest and device networks kept apart", "Guest splash page with your logo and terms"],
           own=dict(equip=899, setup=599, monthly=59), lease=dict(setup=299, monthly=109)),
      dict(id="biz-standard", name="Business Standard", size="About 3,000 to 6,000 sq ft, about 25 staff", featured=True,
           items=["UniFi Cloud Gateway Fiber (10G)", "4 Wi-Fi 7 access points", "16-port PoE switch",
                  "Staff, guest and device networks kept apart", "Guest splash page with your logo and terms"],
           own=dict(equip=1599, setup=999, monthly=99), lease=dict(setup=499, monthly=179)),
      dict(id="biz-pro", name="Business Pro", size="Several areas, warehouses, outdoor coverage", quote=True,
           items=["UniFi Dream Machine Pro", "6 or more access points, indoor and outdoor", "Building-to-building links if needed",
                  "Everything in Business Standard"],
           own=dict(equip=2499, setup=0, monthly=149), lease=None),
    ],
  },
  # kind: qty (several allowed) | check (on or off). For: home, business or both. Business plans include some.
  addons=[
    dict(id="ap", name="Extra indoor access point", note="U7 Pro, with one cable run up to 150 ft", kind="qty",
         own=dict(once=399, monthly=0), lease=dict(once=99, monthly=15)),
    dict(id="outdoor", name="Outdoor access point", note="U7 Outdoor for yards, lots and patios", kind="qty",
         own=dict(once=449, monthly=0), lease=dict(once=149, monthly=15)),
    dict(id="mesh", name="Wireless mesh access point", note="U7 Mesh, where a cable can't go", kind="qty",
         own=dict(once=299, monthly=0), lease=dict(once=79, monthly=12)),
    dict(id="drop", name="Extra cable run", note="Each additional network cable", kind="qty",
         own=dict(once=149, monthly=0), lease=dict(once=149, monthly=0)),
    dict(id="splash", name="Guest splash page", note="Your logo, Wi-Fi rules and a button to connect", kind="check", only="home",
         own=dict(once=99, monthly=5), lease=dict(once=99, monthly=5)),
    dict(id="voucher", name="Rental and voucher Wi-Fi", note="Airbnb, waiting rooms: codes that expire", kind="check",
         own=dict(once=149, monthly=10), lease=dict(once=149, monthly=10)),
    dict(id="iot", name="Separate camera and smart-device network", note="Keeps cameras and gadgets off your computers", kind="check", only="home",
         own=dict(once=79, monthly=0), lease=dict(once=79, monthly=0)),
    dict(id="ups", name="Battery backup for the network", note="Keeps Wi-Fi and cameras up through short outages", kind="check",
         own=dict(once=199, monthly=0), lease=dict(once=0, monthly=10)),
    dict(id="filter", name="Content filtering and parental controls", note="Block adult and risky sites, ad blocking", kind="check",
         own=dict(once=0, monthly=5), lease=dict(once=0, monthly=5)),
  ],
  included=["24/7 monitoring: we're alerted when your network or an access point goes down",
            "Firmware and security updates", "Remote changes: Wi-Fi passwords, guest access, blocking a device",
            "A monthly health check", "One local team to call: on-site visits at our standard service rate"],
  notes=["Prices don't include internet service or Arkansas sales tax on equipment.",
         "You buy it: the equipment is yours, and the monthly plan is month to month.",
         "We own it: no equipment to buy, a 24-month agreement, and we replace failed equipment at no charge.",
         "Every home is different: we confirm coverage with a free walk-through before anything is installed."],
)

# Privacy policy: (anchor, heading, [paragraphs as HTML]). Google and Meta link to /privacy and /privacy#delete, so keep both working.
PRIVACY_UPDATED = "December 27, 2026"
_MAIL = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
_TEL = f'<a href="tel:{SITE["phone_tel"]}">{SITE["phone_display"]}</a>'
PRIVACY = [
  ("who", "Who we are", [
    f'This policy covers stealthsecurityar.com and the reporting tools run by {SITE["legal"]}, of {SITE["city"]}, Arkansas ("we"). Questions go to {_MAIL} or {_TEL}.']),
  ("collect", "What you send us", [
    "When you use our quote form or chat box, we receive what you type: your name, email, phone number, town, the service you are interested in and your message. We also receive the page you sent it from and, if you came from an ad, the ad's campaign name.",
    "We use it to answer you, prepare quotes, and provide service."]),
  ("analytics", "Website statistics", [
    'We use Google Analytics to count visits and see which pages are useful. It uses cookies and collects details such as your device type, approximate location and the pages you view. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses this information</a>, or <a href="https://tools.google.com/dlpage/gaoptout">opt out of Google Analytics</a>.']),
  ("reporting", "Our Google, YouTube, Facebook and Instagram reporting", [
    "We run a private reporting tool that reads statistics for accounts our business manages. It is not offered to the public, and only our own accounts are connected to it.",
    "With the account owner's permission, it reads Google Analytics reports, YouTube channel statistics, and Facebook and Instagram page, account and ad statistics. Examples are visits, views, reach, clicks and ad spend. It only reads these numbers. It cannot post, change ads or change account settings.",
    "The statistics are stored on our own server and used only for our own business reporting. We do not sell them, give them to other companies for their own use, or use them to advertise to individuals.",
    'Our use of information received from Google APIs follows the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including its Limited Use requirements. The tool uses YouTube API Services, which are covered by the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.',
    'Access can be removed at any time in <a href="https://myaccount.google.com/connections">Google account connections</a> or in Facebook under Settings, Business integrations.']),
  ("share", "Who we share information with", [
    "We do not sell your personal information. Service providers that run our website, email and business software handle it for us, and we share it when the law requires it."]),
  ("delete", "See, correct or delete your information", [
    f'Email {_MAIL} with the subject "Privacy request", or call {_TEL}, and tell us what you want to see, correct or delete. We may ask you to confirm who you are. We may need to keep some records, such as invoices and alarm system records, where the law or our license requires it.',
    "The same request works for information received through Facebook, Instagram or Google."]),
  ("changes", "Changes", [
    "If this policy changes, we will post the new version here and update the date at the top."]),
]

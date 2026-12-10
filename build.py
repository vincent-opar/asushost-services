#!/usr/bin/env python3
"""Generate all Asushost service pages into this directory.
Each entry: slug, title, category, intro, features[], price/cta note."""
import html, os

CAT = {
    "domains":  "Domain Services",
    "hosting":  "Web Hosting",
    "reseller": "Reseller Hosting",
    "servers":  "VPS & Dedicated Servers",
    "email":    "Business Email",
    "security": "Security & Backup",
    "software": "Software & Business Automation",
    "design":   "Design & Digital Marketing",
    "it":       "IT & Server Services",
    "partners": "Partners & Enterprise",
    "industry": "Solutions by Industry",
}

# slug, title, category, intro, features, price
S = [
# ---------- DOMAINS ----------
("domain-registration","Domain Registration","domains",
 "Register your perfect name with Kenya's .co.ke specialists. Search hundreds of extensions — .co.ke, .com, .or.ke, .ac.ke, .africa, .net, .org and more — with instant availability checks, fair pricing and free DNS management on every domain.",
 ["Instant domain search across hundreds of extensions",".co.ke from KSh 600/yr — free first year on annual hosting plans","Free DNS zone editor, forwarding & theft protection","Fast KeNIC processing by a local team","Renewal reminders so you never lose your name"],
 ".co.ke from KSh 600/yr"),
("co-ke-domains",".CO.KE Domains","domains",
 "Kenya's own domain extension, done properly. We handle .co.ke, .or.ke, .ac.ke, .go.ke and .sc.ke registrations end-to-end — including the documentation KeNIC requires for reserved extensions like .ac.ke (schools) and .go.ke (government).",
 ["All KeNIC extensions: .co.ke .or.ke .ac.ke .go.ke .sc.ke .me.ke","Reserved-extension paperwork handled for you","Free DNS hosting & nameserver management","Local support that knows the KeNIC process"],
 ".co.ke from KSh 600/yr"),
("transfer-domain","Domain Transfer","domains",
 "Move your domain to Asushost and manage everything — domain, hosting, email and billing — in one client area. Our team handles the EPP code, registry process and a downtime-free cutover.",
 ["Free transfer assistance from any registrar","Zero-downtime transfer process","Consolidate domain + hosting billing","We'll remind you before every renewal"],None),
("domain-renewal","Domain Renewal","domains",
 "Renew your domains at the same honest rate — no intro-pricing traps, no surprise markup after year one. Multi-year renewals available so you can lock your name in and forget it.",
 ["Same-rate renewals — no bait pricing","Multi-year renewal discounts","Auto-renew option so you never expire","Grace-period recovery help for lapsed domains"],None),
("domain-promos","Domain Promos","domains",
 "Limited-time offers on popular extensions — seasonal discounts on .co.ke, .com, .africa and more. Check back regularly or join our list to hear about promos first.",
 ["Seasonal discounts on top extensions","Bundle deals with hosting plans","First-year promos for new customers","M-Pesa payment on all promos"],None),
("domain-and-hosting","Domain + Hosting Bundles","domains",
 "Get your name and your home on the web together. Bundle a domain with any hosting plan and save — with a free .co.ke for the first year on every annual plan.",
 ["Free .co.ke year one on annual plans","One account, one bill, one support team","Instant setup — domain auto-connected to hosting","Upgrade or extend anytime"],None),

# ---------- HOSTING ----------
("web-hosting","Web Hosting Kenya","hosting",
 "Fast, secure NVMe web hosting with cPanel for personal and business websites. Every plan includes unlimited websites, unlimited bandwidth, unlimited email and unlimited MySQL databases — on LiteSpeed Enterprise servers with daily backups and a 30-day money-back guarantee.",
 ["Starter Spark — 35 GB NVMe · KSh 215/mo","Pro Boost — 100 GB NVMe · KSh 350/mo (most popular)","Elite Power — 280 GB NVMe · KSh 650/mo","Infinity Host — Unlimited NVMe + free .com · KSh 750/mo","cPanel, free SSL, free migration, daily backups included","CloudLinux + CageFS isolation & Imunify360 defense"],
 "From KSh 215/mo"),
("wordpress-hosting","WordPress Hosting","hosting",
 "Servers tuned specifically for WordPress — LiteSpeed Cache, one-click installs, managed updates and WP Toolkit with 1-click staging. Choose managed WordPress and our team handles updates, security and performance for you.",
 ["LiteSpeed Cache + HTTP/3 — seriously faster pages","One-click WordPress install via Softaculous","WP Toolkit, staging sites & WP-CLI included","Managed updates, backups & security available","Free migration of your existing WordPress site"],
 "From KSh 215/mo"),
("value-hosting","Value Hosting","hosting",
 "The most affordable way to get a real website online — billed yearly with the same honest pricing. Perfect for simple sites, landing pages, portfolios and side projects that don't need monthly billing.",
 ["Lowest-cost entry point — billed yearly","Same NVMe + LiteSpeed infrastructure","Free SSL & daily backups still included","Easy upgrade path to bigger plans"],
 "Billed yearly — best value"),
("ecommerce-hosting","E-commerce Hosting","hosting",
 "Sell online out of the box — WooCommerce, PrestaShop or OpenCart on hosting tuned for checkouts. Free SSL protects every transaction, LiteSpeed caching keeps product pages fast, and daily backups mean a bad update never costs you a sale.",
 ["WooCommerce, PrestaShop & OpenCart ready","Free M-Pesa integration support","LiteSpeed caching for fast product pages","Free SSL + daily backups as standard","Scales to VPS when your store takes off"],
 "From KSh 215/mo"),
("moodle-hosting","Moodle Hosting","hosting",
 "eLearning hosting that's Moodle-ready — right-sized PHP limits, cron support and databases configured for Moodle out of the box. Ideal for schools, colleges and corporate training portals, especially alongside a .ac.ke domain.",
 ["Pre-tuned PHP limits & cron for Moodle","Perfect with .ac.ke school domains","Daily backups & free SSL included","Handles exam-season traffic spikes","Upgrade path to VPS as enrolment grows"],
 "From KSh 215/mo"),
("cloud-hosting","Cloud Hosting","hosting",
 "Scalable cloud infrastructure that flexes with your traffic. Resources grow with demand — no server move mid-campaign, no downtime while you upgrade. The natural next step after shared hosting.",
 ["Resources scale with your traffic","Burst-friendly for campaigns & spikes","No migration needed to grow","99.9% uptime commitment","Pay for what you use"],None),
("free-website-migration","Free Website Migration","hosting",
 "Moving from another host? Our migration team transfers your files, databases, WordPress install and email accounts at no cost — with a planned, near-zero downtime cutover your visitors never notice.",
 ["Files, databases & email moved for you","Planned cutover — near-zero downtime","WordPress & cPanel migrations are our specialty","Free with every hosting plan","Post-move verification before we call it done"],
 "Free with hosting"),

# ---------- RESELLER ----------
("reseller-hosting","Reseller Hosting","reseller",
 "Start your own hosting business on Asushost infrastructure. WHM + cPanel, private nameservers and white-label client areas — you set the packages and prices, we keep the servers fast and online.",
 ["Create unlimited cPanel accounts","WHM control panel + private nameservers","100% white-label — your brand everywhere","Free SSL for every account you sell","NVMe + LiteSpeed under your brand"],None),
("master-reseller","Master Reseller Hosting","reseller",
 "One level up — create and sell reseller accounts, not just cPanel logins. Ideal for agencies and entrepreneurs building a hosting brand with resellers working under them.",
 ["Sell both cPanel & WHM reseller accounts","Fully white-label WHMCS-ready setup","Perfect for web design agencies","Your resellers get their own WHM","Priority support for your operation"],
 "Most popular reseller tier"),
("alpha-reseller-hosting","Alpha Reseller Hosting","reseller",
 "The top reseller tier — sell master resellers, who sell resellers, who sell hosting. Maximum leverage on Asushost's NVMe + LiteSpeed infrastructure for serious hosting entrepreneurs.",
 ["Three levels of resale beneath you","Sell master reseller, reseller & cPanel accounts","Enterprise-grade NVMe + LiteSpeed","White-label at every level","The highest-leverage plan we offer"],None),

# ---------- SERVERS ----------
("vps-hosting","VPS Servers","servers",
 "Dedicated CPU, RAM and NVMe storage with full root access — for apps, APIs, busy sites and workloads that have outgrown shared hosting. Linux distros of your choice, managed or unmanaged.",
 ["Guaranteed CPU, RAM & NVMe — no noisy neighbours","Full root access, your choice of Linux","Deploy apps, APIs, Docker & databases","Optional managed setup & monitoring","Scale resources without reinstalling"],None),
("windows-vps-hosting","Windows VPS","servers",
 "Licensed Windows Server VPS for .NET applications, MSSQL databases, Remote Desktop workflows and Windows-only business software — with NVMe storage for snappy remote sessions.",
 ["Genuine Windows Server licensing included","RDP access from anywhere","NVMe storage for responsive remote desktops","Run .NET, MSSQL & Windows-only apps","Managed options available"],None),
("dedicated-server","Dedicated Servers","servers",
 "Entire machines for high-traffic sites and mission-critical workloads — maximum power, control and isolation. Custom configurations built to your spec with managed options and SLA-backed uptime.",
 ["Full hardware — no virtualisation sharing","Custom CPU/RAM/storage to your spec","Managed or unmanaged options","Ideal for SaaS, busy stores & agencies","SLA-backed uptime available"],
 "Maximum power & control"),

# ---------- EMAIL ----------
("business-email","Business Email","email",
 "Professional you@yourcompany.co.ke email — because customers trust branded email more than a free Gmail address. Webmail, IMAP/POP3 for any mail app, spam filtering and generous storage; unlimited accounts included with hosting plans.",
 ["you@yourdomain — instant credibility","Unlimited accounts on hosting plans","Roundcube webmail + any mail app","SPF, DKIM & spam filtering configured","Works with Outlook, Gmail app, Apple Mail"],
 "Free with hosting plans"),
("titan-business-email","Titan Business Email","email",
 "Premium business email by Titan — a clean, modern interface with built-in calendar, contacts and reliable delivery for teams that live in their inbox.",
 ["Modern webmail & mobile apps","Built-in calendar & contacts","Higher deliverability & storage","Professional templates & signatures","Easy migration from existing email"],None),
("enterprises-email","Enterprise Email","email",
 "Email built for larger organisations — more storage per mailbox, admin controls, shared inboxes for departments and compliance-friendly retention for teams that need oversight.",
 ["High-volume & shared mailboxes","Admin console & policy controls","Department groups & aliases","Compliance-friendly retention","Scales to hundreds of seats"],None),
("google-workspace","Google Workspace","email",
 "Gmail on your domain plus Drive, Meet, Docs, Sheets and Forms — the full Google productivity suite, set up, migrated and billed locally by Asushost in Kenyan shillings.",
 ["Gmail on your company domain","Drive, Meet, Docs, Sheets & Forms","We handle MX records, verification & migration","Local KSh billing — M-Pesa accepted","Ongoing admin support"],None),

# ---------- SECURITY ----------
("ssl-certificate","SSL Certificates","security",
 "Secure your site with HTTPS — free auto-SSL on every hosted domain, plus premium certificates (DV, OV, EV and wildcard) for organisations that need validated identity in the browser bar.",
 ["Free auto-SSL on all hosted domains","Premium DV, OV, EV & wildcard certs","Better Google rankings & browser trust","Installation & renewal handled for you"],None),
("sitelock-malware","SiteLock Malware Protection","security",
 "Daily malware scanning, automatic removal and vulnerability patching for your website — proactive protection that finds threats before your visitors or Google do.",
 ["Daily automated malware scans","Automatic malware removal","Blacklist monitoring & recovery","Vulnerability patching & WAF"],None),
("malware-removal","Malware Removal","security",
 "Already hacked? One-off expert cleanup — we find the infection, remove every trace, close the hole they came through and help you get off any blacklists.",
 ["Full-site malware cleanup","Backdoor & injected-code removal","Google blacklist removal assistance","Post-cleanup hardening included"],None),
("website-security","Website Security","security",
 "Hardening and ongoing protection for your website — WAF rules, brute-force defense, file-integrity monitoring and security reviews that keep attackers out.",
 ["Web application firewall rules","Brute-force & bot protection","File-integrity monitoring","Security audits & hardening reports"],None),
("server-security","Server Security","security",
 "Server-level security done by the team that runs a 22-server fleet — hardening, patch management, firewall configuration, intrusion detection and lockdown for your VPS or dedicated box.",
 ["Server hardening & lockdown","Firewall & intrusion detection","Patch & update management","Security configuration review"],None),
("codeguard-backup","CodeGuard Backup","security",
 "Automatic website backups with one-click restore — daily snapshots of your files and database stored safely off-server, so any mistake rolls back in minutes.",
 ["Automatic daily website backups","One-click restore to any point","Off-server encrypted storage","Change monitoring & alerts"],None),
("acronis-cyber-backup","Acronis Cyber Backup","security",
 "Enterprise-grade cyber protection for servers, workstations and endpoints — image backups, ransomware protection and disaster recovery powered by Acronis.",
 ["Full-image server backups","Ransomware & cryptojacking protection","Fast disaster recovery","Endpoints, servers & workstations"],None),
("backup-and-recovery","Backup & Recovery","security",
 "A managed backup and recovery service — we design your backup schedule, store copies safely off-server and restore for you when something goes wrong. Sleep easy.",
 ["Scheduled file & database backups","Off-server secure storage","Assisted restores on request","Retention policies to your spec"],None),

# ---------- SOFTWARE ----------
("custom-software-development","Custom Software Development","software",
 "Web applications and internal tools built for your exact workflow — from requirements workshops through deployment and ongoing maintenance. Real engineers, real code, hosted on our infrastructure.",
 ["Requirement workshops & documentation","Laravel/PHP, APIs & integrations","Iterative delivery with your feedback","Hosted & maintained on our infrastructure","Built for your business — not off a shelf"],None),
("web-development","Web Development","software",
 "Professional web development beyond templates — custom functionality, client portals, dashboards and integrations built to spec by our in-house developers.",
 ["Client portals & dashboards","Custom features & integrations","API development & third-party wiring","Performance & accessibility built-in","Ongoing development support available"],None),
("mpesa-services","M-Pesa Services","software",
 "Daraja API integration done properly — STK Push (Lipa na M-Pesa), C2B, B2C, transaction callbacks and reconciliation, built into your website, shop or system.",
 ["STK Push / Lipa na M-Pesa online","C2B & B2C payment flows","Transaction callbacks & reconciliation","Till & Paybill integration","Sandbox-to-production handled end-to-end"],None),
("payment-gateway-integration","Payment Gateway Integration","software",
 "Accept payments on your website — M-Pesa, Visa, Mastercard, PayPal and bank transfer, integrated cleanly into your store, booking system or billing flow.",
 ["M-Pesa, Visa, Mastercard & PayPal","WooCommerce & custom checkout integration","Subscription & recurring billing","Secure, PCI-aware implementation"],None),
("business-automation","Business Automation","software",
 "Automate the repetitive work — invoicing, follow-ups, stock updates, reporting and approvals — with systems wired into the tools you already use.",
 ["Workflow & approval automation","System-to-system integrations","Automated reports & alerts","M-Pesa & accounting tool wiring","Save hours every week"],None),
("crm-development","CRM Development","software",
 "Customer-relationship management built for how your team actually sells — lead capture, pipelines, follow-up reminders and reporting in one system.",
 ["Lead capture & pipeline tracking","Follow-up & task automation","Sales reporting & dashboards","M-Pesa & email integration","Built around your sales process"],None),
("erp-development","ERP Development","software",
 "Run your whole business in one system — finance, inventory, HR, purchasing and reporting on a custom ERP sized for your organisation, not an enterprise budget.",
 ["Finance, stock, HR & purchasing modules","Role-based access for your team","Reporting & audit trails","Scales with your organisation","Local support & training"],None),
("pos-systems","POS Systems","software",
 "Point-of-sale systems for shops, restaurants and hospitality — fast checkout, stock control, receipts and daily reports, with M-Pesa built in.",
 ["Fast touchscreen-friendly checkout","Stock & inventory control","M-Pesa, card & cash payments","Daily sales & stock reports","Multi-branch support"],None),
("flutter-app-development","Flutter App Development","software",
 "One codebase, both app stores — Flutter apps designed, built and published for Android and iOS, with the backend API and hosting handled by the same team.",
 ["Single codebase — Android & iOS","Backend API & hosting included","App store submission handled","Push notifications & offline support","Post-launch maintenance plans"],None),
("android-development","Android App Development","software",
 "Native Android apps built for the platform most Kenyans actually use — Kotlin development, Play Store publishing and M-Pesa integration as standard.",
 ["Native Kotlin development","Google Play publishing handled","M-Pesa & USSD-friendly flows","Works on low-end devices & slow networks","Ongoing updates & support"],None),
("ios-development","iOS App Development","software",
 "Native iOS apps for iPhone and iPad — Swift development, App Store submission and the polish Apple users expect.",
 ["Native Swift development","App Store submission & review handled","Push notifications & Apple integrations","Designed to Apple's HIG","Maintenance & update plans"],None),
("website-design","Website Design","software",
 "Fast, modern, conversion-focused websites designed by our team — business sites, landing pages and online stores that look established and load instantly.",
 ["Custom design — no cookie-cutter templates","Mobile-first & fast-loading","Copy, images & launch assistance","Website-in-a-day rapid option","Hosting, domain & email bundled"],
 "Includes website-in-a-day"),
("website-in-a-day","Website in a Day","software",
 "Need to be online yesterday? Our rapid service takes you from brief to live website in a single day — domain, hosting, design and email, done.",
 ["Brief to live site in one day","Domain + hosting + email included","Professional design, mobile-ready","Perfect for launches & campaigns","Revisions after launch"],None),
("software","Business Software","software",
 "From a single automation to a full custom platform — Asushost builds the software that runs Kenyan businesses, backed by the servers that host them.",
 ["Custom systems, CRM, ERP & POS","Web & mobile development","M-Pesa & payment integration","Hosting & maintenance included"],None),

# ---------- DESIGN & MARKETING ----------
("logo-design","Logo Design","design",
 "A logo that makes your business look established from day one — custom-designed marks with variations for print, web and social media.",
 ["Custom logo concepts & revisions","Full brand kit: colors & fonts","Print, web & social formats","Letterheads & business cards available"],None),
("graphic-design","Graphic Design","design",
 "Marketing graphics that sell — flyers, brochures, banners, product packaging and social media creative designed to a professional standard.",
 ["Flyers, brochures & banners","Social media creative packs","Product & packaging graphics","Consistent brand visuals"],None),
("ui-ux-design","UI/UX Design","design",
 "Interfaces designed around your users — wireframes, clickable prototypes and polished screens for websites, portals and mobile apps before a line of code is written.",
 ["User research & wireframes","Clickable prototypes","Web & mobile app UI design","Usability & conversion focus"],None),
("seo-services","SEO Services","design",
 "Rank higher on Google Kenya — keyword research, on-page optimisation, technical SEO and local search for Nairobi, Thika and beyond, with honest monthly reporting.",
 ["Keyword research & strategy","Technical & on-page SEO","Local SEO & Google Business Profile","Monthly ranking reports","Content recommendations"],None),
("google-ads","Google Ads Management","design",
 "Paid search campaigns that pay for themselves — account setup, keyword targeting, ad copy and ongoing optimisation so your budget goes to clicks that convert.",
 ["Campaign setup & structure","Keyword & audience targeting","Ad copywriting","Conversion tracking & ROI reporting"],None),
("social-media-marketing","Social Media Marketing","design",
 "Grow your audience and your sales on Facebook, Instagram, X and TikTok — content calendars, creative and paid campaigns managed for you.",
 ["Content calendars & posting","Ad campaigns & boosting","Creative design included","Growth & engagement reporting"],None),

# ---------- IT SERVICES ----------
("server-management","Server Management","it",
 "Setup, hardening, monitoring and fixes for your servers — cPanel, Plesk, DirectAdmin or bare metal — handled by the team that runs our own 22-server fleet.",
 ["Initial setup & security hardening","24/7 monitoring & incident response","Patch & update management","Migrations between providers","cPanel, Plesk & DirectAdmin experts"],None),
("server-monitoring","Server Monitoring","it",
 "Real monitoring with real alerting — uptime, load, disk and service checks with notifications before small issues become outages.",
 ["24/7 uptime & service checks","Instant outage alerts","Resource trending & capacity alerts","Monthly availability reports"],None),
("devops-services","DevOps Services","it",
 "Deployment pipelines, infrastructure-as-code and release automation — ship faster with fewer broken deploys, on infrastructure we help you run.",
 ["CI/CD pipeline setup","Infrastructure as code","Deployment automation","Environment & secrets management"],None),
("docker-services","Docker Services","it",
 "Containerisation done right — Docker images, Compose stacks and orchestration for your applications, on our servers or yours.",
 ["Dockerfile & image builds","Compose & orchestration setup","Container hosting on our fleet","Registry & deployment pipelines"],None),
("whmcs-services","WHMCS Services","it",
 "Deep WHMCS expertise — installation, configuration, custom modules, payment gateways and billing automation for hosting businesses, from a team that runs WHMCS daily.",
 ["WHMCS install & configuration","Custom module development","M-Pesa & gateway integration","Billing automation & migrations","Theme & template customisation"],None),
("it-support","IT Support","it",
 "Ongoing technical support for your business — retainer plans and on-demand help for email, hosting, networks, workstations and everything in between.",
 ["Retainer & on-demand plans","Email, hosting & network help","Remote & on-site support","Real engineers, not a call centre"],None),
("it-consulting","IT Consulting","it",
 "Honest technology advice in plain language — audits, planning and vendor-neutral recommendations for businesses making infrastructure decisions.",
 ["Infrastructure audits","Technology planning & roadmaps","Vendor-neutral recommendations","Cost optimisation reviews"],None),
("network-setup","Network Setup","it",
 "Office network design and installation — structured cabling, Wi-Fi coverage, routers, firewalls and VPN access configured properly the first time.",
 ["Office LAN & Wi-Fi setup","Router & firewall configuration","VPN & remote access","Secure guest networks"],None),

# ---------- PARTNERS ----------
("affiliates","Affiliate Program","partners",
 "Refer customers to Asushost and earn commission on every hosting signup — tracking links, ready-made banners and reliable payouts for bloggers, agencies and freelancers.",
 ["Commission on every referral sale","Ready-made banners & tracking links","Reliable payout schedule","Open to creators, agencies & freelancers","Sign up free in minutes"],None),

# ---------- INDUSTRIES ----------
("hosting-for-schools","Hosting for Schools & Education","industry",
 "Websites, Moodle and .ac.ke domains for schools, colleges and training centres — including help with the KeNIC documentation educational domains require.",
 [".ac.ke domain registration & paperwork","Moodle-ready eLearning hosting","Admissions-ready sites that stay online","Branded school email addresses"],None),
("hosting-for-saccos","Hosting for SACCOs & Cooperatives","industry",
 "Member portals, statement systems and M-Pesa integration for SACCOs and cooperatives — secure hosting for member financial data.",
 ["Member portals & statements","M-Pesa collection & reconciliation","Secure, backed-up hosting","Compliance-conscious setup"],None),
("hosting-for-ngos","Hosting for NGOs & Charities","industry",
 ".or.ke domains, donation pages and grant-ready web presence for NGOs and charities — professional infrastructure that respects a nonprofit budget.",
 [".or.ke domain registration","Donation & M-Pesa integration","Volunteer & project pages","Reporting-friendly tools"],None),
("hosting-for-hospitals","Hosting for Hospitals & Clinics","industry",
 "Appointment booking, patient privacy and reliable uptime for hospitals, clinics and medical practices — with the security health data deserves.",
 ["Appointment booking systems","Privacy-conscious hosting","Professional email for staff","Reliable, monitored uptime"],None),
("hosting-for-tours-travel","Hosting for Tours & Travel","industry",
 "Safari websites, booking engines and enquiry management for tour operators — fast image-heavy pages that turn browsers into bookings.",
 ["Booking & enquiry systems","Fast image-heavy page delivery","Seasonal traffic handling","International payment gateways"],None),
("hosting-for-agribusiness","Hosting for Agribusiness","industry",
 "Websites and systems for farms, co-ops and agribusinesses — M-Pesa collection, member management and market information pages.",
 ["M-Pesa collection for produce","Co-op & member management","Market info & price pages","Simple tools for rural teams"],None),
("hosting-for-logistics","Hosting for Logistics & Transport","industry",
 "Quote systems, tracking pages and fleet portals for logistics and transport companies — keep customers informed without phone calls.",
 ["Instant quote systems","Shipment tracking pages","Fleet & driver portals","Customer notification tools"],None),
("hosting-for-churches","Hosting for Churches","industry",
 "Websites, streaming support and member communication for churches and ministries — reach your congregation online every day, not just Sundays.",
 ["Sermon streaming & archives","Member communication tools","Event & announcement pages","Online giving integration"],None),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Asushost</title>
<meta name="description" content="{desc}">
<style>
  :root{{--navy:#0b1f3a;--navy2:#12294d;--blue:#1565d8;--sky:#38bdf8;--ink:#0f172a;--mut:#5b6b82;--bg:#f6f9fd;--card:#fff;--line:#e2e9f2;--accent:#0ea5a5}}
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{font-family:'Segoe UI',system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65}}
  .wrap{{max-width:900px;margin:0 auto;padding:0 22px}}
  a{{color:var(--blue);text-decoration:none}}
  nav{{background:var(--navy);padding:14px 0}}
  nav .wrap{{display:flex;justify-content:space-between;align-items:center}}
  nav a{{color:#c8d8ee;font-size:.9rem}}
  nav .brand{{color:#fff;font-weight:700;font-size:1.1rem}}
  .crumb{{font-size:.82rem;color:var(--mut);padding:22px 0 6px}}
  h1{{color:var(--navy);font-size:clamp(1.6rem,3.5vw,2.3rem);margin:4px 0 8px}}
  .catlabel{{display:inline-block;background:#e7f0fd;color:var(--blue);font-size:.75rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;border-radius:6px;padding:3px 10px;margin-bottom:10px}}
  .intro{{color:#33465f;font-size:1.05rem;max-width:780px;margin-bottom:30px}}
  .card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:28px 26px;margin-bottom:22px}}
  .card h2{{font-size:1.15rem;color:var(--navy);margin-bottom:14px}}
  .card ul{{list-style:none}}
  .card li{{padding:7px 0 7px 24px;position:relative;color:#33465f;font-size:.95rem}}
  .card li::before{{content:"\\2713";position:absolute;left:0;color:var(--accent);font-weight:700}}
  .price{{display:inline-block;font-size:.9rem;font-weight:600;color:var(--accent);background:#e7f8f8;border-radius:6px;padding:6px 14px;margin-top:4px}}
  .cta{{background:linear-gradient(135deg,var(--navy),#16457f);border-radius:14px;color:#fff;padding:36px 30px;text-align:center;margin:14px 0 50px}}
  .cta p{{color:#c8d8ee;margin-bottom:20px}}
  .btns{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}}
  .btn{{display:inline-block;padding:12px 26px;border-radius:9px;font-weight:600;font-size:.92rem}}
  .btn-p{{background:var(--sky);color:var(--navy)}}
  .btn-s{{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.45)}}
  footer{{padding:26px 0 40px;color:var(--mut);font-size:.84rem;text-align:center;border-top:1px solid var(--line)}}
</style>
</head>
<body>
<nav><div class="wrap"><a class="brand" href="index.html">Asushost</a><a href="index.html">&larr; All services</a></div></nav>
<main class="wrap">
  <div class="crumb"><a href="index.html">Services</a> &rsaquo; {cat}</div>
  <span class="catlabel">{cat}</span>
  <h1>{title}</h1>
  <p class="intro">{intro}</p>
  <div class="card">
    <h2>What's included</h2>
    <ul>{features}</ul>
    {price_html}
  </div>
  <div class="cta">
    <h2>Ready to get started?</h2>
    <p>Talk to a real engineer in Nairobi or Thika — 24/7, by ticket, email, phone or WhatsApp.</p>
    <div class="btns">
      <a class="btn btn-p" href="https://asushost.co.ke/{slug}/">Get {title}</a>
      <a class="btn btn-s" href="https://asushost.co.ke/">Contact Asushost</a>
    </div>
  </div>
</main>
<footer><div class="wrap"><b>Asushost Limited</b> · Westlands, Nairobi &amp; Thika, Kenya · <a href="https://asushost.co.ke/">asushost.co.ke</a></div></footer>
</body>
</html>
"""

count = 0
for slug, title, cat, intro, feats, price in S:
    desc = html.escape(intro[:155])
    feats_html = "\n".join(f"      <li>{f}</li>" for f in feats)
    price_html = f'<span class="price">{price}</span>' if price else ''
    page = TEMPLATE.format(title=title, cat=CAT[cat], intro=intro, slug=slug,
                           desc=desc, features=feats_html, price_html=price_html)
    with open(f"{slug}.html", "w") as f:
        f.write(page)
    count += 1

print(f"generated {count} pages")

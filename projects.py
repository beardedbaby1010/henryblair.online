#!/usr/bin/env python3
"""
projects.py — the single source of truth for henryblair.online.

Everything the site shows about a project lives here: the copy, the numbers on
its card, where its page comes from, and which manuscript sits behind the
passphrase gate. build_site.py reads this file and writes the site.

Re-pointing a project at a new file is a one-line edit here plus `./publish`.
Paths starting with ~ are expanded; paths outside the repo are fine (the build
copies or encrypts what it needs and never commits the source).

If a path is missing, the build says so and keeps going — the card still
renders, it just loses the link. Nothing silently half-builds.
"""

# ---------------------------------------------------------------- where source folders live
# Project sources (manuscripts, hubs, figures) are named relative to these roots;
# the first root that contains the file wins. Move Maimo_Work somewhere else and
# you change one line here, not ten paths below.
SOURCE_ROOTS = [
    "~/Documents",
    "~/mnt",          # the folder mounts used when Claude builds the site
]

# ---------------------------------------------------------------- downloads
# Anything dropped in _downloadable/ is published at /downloads/<same name>.
# These patterns additionally publish the NEWEST match under a fixed URL, so links
# that are already out in the world keep working when a new version lands.
DOWNLOAD_ALIASES = {
    "Henry_Blair_CV_*.pdf": "Henry-Blair-CV.pdf",
}

# Downloads that require a passphrase. A file listed here is published ONLY as a
# passphrase page at /downloads/<name>/ — the raw file is never copied into the
# site, so there is no unprotected URL. Give each one a passphrase in
# _secrets/passwords.txt, keyed by the same file name.
# ------------------------------------------------------- fully private pages
# A page whose whole content is encrypted. The published file is ciphertext, so
# the working notes below are not readable by anyone without a passphrase. The
# source lives in _source/ and is never committed.
PAGE_GATES = {
    "in-preparation": {
        "source": "_source/in-preparation.html",
        "dir": "in-preparation",
        "title": "In preparation",
        "subtitle": "Working notes \u2014 what needs doing to reach submission",
        "note": "These are my own notes rather than a public page. ",
        "back_url": "/", "back_label": "back to the portfolio",
    },
}

# ------------------------------------------------------- passphrase-gated embeds
# Video and other media that is too large to live in this repository. What gets
# encrypted is the embed address itself, so it is not in the page source until
# someone enters a passphrase; then it plays in place at /watch/<key>/.
# Give each key a passphrase in _secrets/passwords.txt (the masterkey always works).
EMBED_GATES = {
    "aua-snm-video": {
        "url": "https://share.descript.com/embed/MudR8c10Jra",
        "title": "Sacral Neuromodulation Placement",
        "subtitle": "AUA Core Curriculum teaching video · 7:58 · submitted August 31st, 2026",
        "note": "Under review by the AUA. ",
        "back_url": "/projects/aua-core-videos/", "back_label": "back to the project",
    },
    "aua-pessary-video": {
        "url": "https://share.descript.com/embed/t1mErexxxMb",
        "title": "Vaginal Pessaries: Types and Fitting",
        "subtitle": "AUA Core Curriculum teaching video · 7:09 · submitted August 31st, 2026",
        "note": "Under review by the AUA. ",
        "back_url": "/projects/aua-core-videos/", "back_label": "back to the project",
    },
}

DOWNLOAD_GATES = {
    "urps-exposure-manuscript.pdf": {
        "title": "Exposure Isn\u2019t Everything: What Drives Urology Resident Interest in URPS?",
        "subtitle": "Manuscript \u00b7 national survey of US urology residents",
        "back_url": "/projects/urogyn-perceptions/", "back_label": "back to the project"},
    "urps-who-owns-manuscript.pdf": {
        "title": "Who Owns Urogynecology and Reconstructive Pelvic Surgery, and Can We All Get Along?",
        "subtitle": "Manuscript \u00b7 national survey of US urology residents",
        "back_url": "/projects/urogyn-perceptions/", "back_label": "back to the project"},
    "urps-why-not-manuscript.pdf": {
        "title": "Why Not URPS? Barriers and Facilitators to Fellowship Interest",
        "subtitle": "Manuscript \u00b7 national survey of US urology residents",
        "back_url": "/projects/urogyn-perceptions/", "back_label": "back to the project"},
    "abstract-nocturia-patient-goals.pdf": {
        "title": "What Do Patients with Nocturia Want Treated? Patient-Defined Goals and Tolerance Beyond Void Count",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Urodynamics/Lower Urinary Tract Dysfunction/Female Pelvic Medicine",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-adt-bone-density-screening.pdf": {
        "title": "Bone-density screening is triggered by prior bone disease rather than androgen-deprivation therapy itself",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Health Services Research: Quality Improvement & Patient Safety",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-adt-intensification-trends.pdf": {
        "title": "Trends in treatment intensification for metastatic castration-sensitive prostate cancer in men aged 70 or older, 2017-2023",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Prostate Cancer: Advanced (including drug therapy)",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-ketamine-cystitis.pdf": {
        "title": "Tracing the Ketamine: Illicit Supply, Medical Access, and the Epidemiology of Ketamine Cystitis",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Infections/Inflammation/Cystic Disease of the Genitourinary Tract: Kidney & Bladder",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-bph-bleeding.pdf": {
        "title": "National Trends in Bleeding and Perioperative Outcomes After TURP, Photoselective Vaporization, and HoLEP: An ACS NSQIP Analysis, 2012–2024",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Benign Prostatic Hyperplasia: Surgical Therapy & New Technology",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-colpopexy.pdf": {
        "title": "Robotic Sacrocolpopexy Versus Transvaginal Sacrospinous Ligament Fixation, Comparison of Urinary Tract Infections and Perioperative Complications: An ACS NSQIP Analysis, 2022–2024",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Urodynamics/Lower Urinary Tract Dysfunction/Female Pelvic Medicine: Female Pelvic Organ Prolapse and Reconstructive Surgery (including non-trauma related fistula and urethral diverticulum)",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-opioids-at-discharge.pdf": {
        "title": "Half Leave With Opioids: Is Urologic Surgery Overprescribing Pain Medication? An ACS NSQIP Analysis of 2024 Data",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Health Services Research: Quality Improvement & Patient Safety",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-rasp-elderly-frail.pdf": {
        "title": "Too Old or Too Frail for Robot-Assisted Enucleation Prostatectomy? An ACS NSQIP Analysis, 2022–2024",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Health Services Research: Quality Improvement & Patient Safety",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-rasp-vs-osp.pdf": {
        "title": "The Rapid Rise of Robot-Assisted Simple Prostatectomy, Less Blood, Fewer Complications: National Utilization Trends and Perioperative Outcomes, 2022-2024",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Benign Prostatic Hyperplasia: Surgical Therapy & New Technology",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-nsqip-same-day-discharge.pdf": {
        "title": "Home the Same Day, No Harm Done? The National Shift Toward Same-Day Discharge After Robotic Prostatectomy: An ACS NSQIP Analysis, 2012–2024",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Health Services Research: Quality Improvement & Patient Safety",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-pediatric-ebike-gu-trauma.pdf": {
        "title": "National Trends in Pediatric Bicycle-Associated Genitourinary Trauma Amid the Rise of E-Bikes",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Pediatrics: Tumors, Trauma & Transplantation",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-urps-exposure.pdf": {
        "title": "Exposure isn't everything: What drives urology resident interest in Urogynecology and Reconstructive Pelvic Surgery",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Education Research",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-urps-who-owns.pdf": {
        "title": "Who owns Urogynecology and Reconstructive Pelvic Surgery, and can we all get along?",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Urodynamics/Lower Urinary Tract Dysfunction/Female Pelvic Medicine: Female Pelvic Organ Prolapse and Reconstructive Surgery (including non-trauma related fistula and urethral diverticulum)",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-urps-why-not.pdf": {
        "title": "Why not Urogynecology and Reconstructive Pelvic Surgery? Barriers and facilitators to fellowship interest among current United States urology residents",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Expanding the Urology Workforce",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-ve-breast-cancer-undertreatment.pdf": {
        "title": "Overburdened and undertreated: Breast cancer patients carry the highest genitourinary symptom burden but the lowest vaginal estrogen use.",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Sexual Function/Dysfunction: Medical, Hormonal & Non-surgical Therapy",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-ve-fda-announcement.pdf": {
        "title": "Vaginal estrogen prescribing accelerated after the Food and Drug Administration boxed-warning announcement, independent of formulation labeling",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Health Policy Research",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-ve-racial-treatment-gap.pdf": {
        "title": "Rise in vaginal estrogen use after the FDA announcement widened the absolute racial treatment gap",
        "subtitle": "Abstract · 2027 AUA Annual Meeting · Improving Access and Outcomes Across All Populations",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-sufu-ve-fda-announcement.pdf": {
        "title": "Vaginal estrogen prescribing before and after the FDA announcement on removing boxed warnings",
        "subtitle": "Abstract \u00b7 2027 SUFU Winter Meeting",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-sufu-ve-breast-cancer-burden.pdf": {
        "title": "Breast cancer: overburdened and undertreated \u2014 highest genitourinary symptom burden and lowest vaginal estrogen use",
        "subtitle": "Abstract \u00b7 2027 SUFU Winter Meeting",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-sufu-ve-receptor-status.pdf": {
        "title": "Vaginal estrogen underuse after breast cancer is independent of receptor status",
        "subtitle": "Abstract \u00b7 2027 SUFU Winter Meeting",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "abstract-sufu-ve-formulation.pdf": {
        "title": "Announcement, not label: vaginal estrogen prescribing after recent FDA actions is not formulation-specific",
        "subtitle": "Abstract \u00b7 2027 SUFU Winter Meeting",
        "back_url": "/abstracts/", "back_label": "back to the abstracts"},
    "2024-maude-msre-poster.pdf": {
        "title": "Analysis of adverse events, robotic urological surgeries",
        "subtitle": "Conference poster · Society of Urologic Robotic Surgeons Focal Therapy, 2024",
        "back_url": "/projects/maude-sealing-devices/", "back_label": "back to the project",
    },
    "Henry_Blair_CV_2026_Nov.pdf": {
        "title": "Curriculum vitae — Henry M. Blair",
        "subtitle": "Updated November 2026",
        "back_url": "/resume/", "back_label": "back to the resume",
    },
}

# ---------------------------------------------------------------- hand-written pages
# ---------------------------------------------------------------- analytics
# GoatCounter is cookieless and stores no persistent personal data, so it needs
# no consent banner. Put your site code here -- the "<code>" in
# https://<code>.goatcounter.com -- and every published page gets the counter on
# the next build. Leave it empty and no page carries any tracking at all.
ANALYTICS = {
    "goatcounter": "henryblair",
    # Gate landing pages are passphrase prompts for named manuscripts and
    # abstracts. Counting them would hand a third party the path of every gated
    # item a visitor opened, so they stay out unless you say otherwise.
    "skip": ("downloads/", "watch/", "in-preparation/"),
}

PAGES = [
    {"key": "about",   "tab": "About Me",           "href": "/about/",   "file": "about/index.html"},
    {"key": "contact", "tab": "Contact Me",         "href": "/contact/", "file": "contact/index.html"},
    {"key": "resume",  "tab": "Resume",             "href": "/resume/",  "file": "resume/index.html"},
    {"key": "home",    "tab": "Research Portfolio", "href": "/",         "file": "index.html"},
    # A menu, not a page: nav_html() turns this entry into the Projects dropdown.
    {"key": "projects", "tab": "Projects", "href": "/", "file": None, "menu": True,
     "right": True},
    {"key": "abstracts", "tab": "Abstracts",     "href": "/abstracts/", "file": "abstracts/index.html"},
    {"key": "earlier",   "tab": "Earlier Work",  "href": "/earlier/",   "file": "earlier/index.html"},
    {"key": "other",     "tab": "Other",         "href": "/other/",     "file": "other/index.html"},
    {"key": "in-preparation", "tab": "In Preparation", "href": "/in-preparation/",
     "file": "in-preparation/index.html", "gate": True, "right": True},
]

# ---------------------------------------------------------------- projects
# "page"  : how the project page is produced
#           {"kind": "generated", "source": ..., "strip_paper": True}  built from a self-contained hub
#           {"kind": "static"}                                          hand-written at projects/<slug>/index.html
#           None                                                        card only, no page and no tab
# "paper" : the manuscript to put behind a passphrase (per-project passphrase
#           in _secrets/passwords.json, which git ignores). Omit for none.

PROJECTS = [

    # ============================================================ current work

    {
        "slug": "adt-initiation", "tab": "ADT Initiation", "group": "current",
        "title": "The Missed Moment of ADT Initiation",
        "kicker": "Retrospective aggregate cohort study · TriNetX US Collaborative Network",
        "status": "Manuscript V7 · in preparation",
        "summary": "When an older man starts androgen-deprivation therapy for prostate cancer, one moment "
                   "carries two guideline duties: monitor his bones, and—if the cancer is already "
                   "metastatic—intensify treatment. Examined together in one population, both duties fail "
                   "at the same moment.",
        "stats": [("28,524", "men starting ADT"), ("13.1%", "screened within a year"),
                  ("72.2%", "never screened"), ("45.0%", "intensified when metastatic")],
        "tags": ["Prostate cancer", "ADT", "Bone health", "Treatment intensification", "TriNetX"],
        "page": {"kind": "generated", "source": "_source/pca_project_hub_standalone.html", "strip_paper": True},
        "paper": {"pdf": "Maimo_Work/5_PCa_x_ADT/Old/Henry - PCa Manuscript V7.pdf",
                  "label": "Manuscript V7", "note": "In preparation."},
    },

    {
        "slug": "ve-boxed-warning", "tab": "Vaginal Estrogen", "group": "current",
        "title": "Prescribing After the Warning Disappeared",
        "kicker": "Retrospective cohort study · TriNetX US Collaborative Network · Jan 2023 – Mar 2026",
        "status": "Three manuscripts",
        "summary": "For twenty-two years low-dose vaginal estrogen carried the same boxed warning as "
                   "high-dose systemic hormone therapy. The FDA announced its intent to remove it on "
                   "10 November 2025, three months before any label changed — and prescribing inflected "
                   "at the announcement, not at the label. It did not reach everyone equally.",
        "stats": [("+45.0%", "change in slope at Nov 2025"),
                  ("+48% vs +21%", "five-month rise vs a year earlier"),
                  ("+37.6%", "slope change, continuing use"),
                  ("39.8 → 56.4", "White–Black gap per 10,000")],
        "tags": ["Menopause", "GSM", "FDA labeling", "Pharmacoepidemiology", "Breast cancer", "TriNetX"],
        "page": {"kind": "static"},
        "paper": {"pdf": "Maimo_Work/3_VE/Old/Old_Manuscripts/Henry - VE Manuscript V3.pdf",
                  "label": "Manuscript V3", "note": "Co-authored with Dr. Arshia Sandozi."},
    },

    {
        "slug": "ve-breast-cancer", "tab": "VE after Breast Cancer", "group": "current",
        "title": "Overburdened and Underserved",
        "kicker": "Retrospective cohort study \u00b7 TriNetX US Collaborative Network \u00b7 four windows, Jun 2024 \u2013 Mar 2026",
        "status": "Manuscript in preparation",
        "summary": "Women with breast cancer carry more documented genitourinary morbidity than women "
                   "without it, and receive vaginal estrogen less often. Restricting to women who "
                   "carry the diagnosis narrows the gap; matching on everything measured widens it "
                   "again. Alternative therapies account for about a fifteenth of the deficit.",
        "stats": [("0.86", "rate ratio against women without"),
                  ("13.7", "per 10,000 \u2014 the deficit that never moved"),
                  ("16\u201329%", "less likely once matched"),
                  ("6.6%", "of the gap explained by alternatives")],
        "tags": ["Breast cancer", "Menopause", "GSM", "Survivorship", "Pharmacoepidemiology", "TriNetX"],
        "page": {"kind": "static"},
        "paper": {"pdf": "Maimo_Work/3_VE/VEB.pdf",
                  "label": "Manuscript \u00b7 December 2026", "note": "In preparation."},
    },

    {
        "slug": "nsqip-opioids", "tab": "Opioids at Discharge", "group": "current",
        "title": "Half leave with opioids after urologic surgery",
        "kicker": "ACS NSQIP Participant Use File · 2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Opioids prescribed at discharge are a modifiable source of persistent use and diversion. Using national data on discharge prescriptions, we described how often patients leave with an opioid after urologic surgery and how prescribing varies by procedure, surgical approach and patient characteristics.",
        "stats": [("55.4%", "discharged with an opioid"), ("59,773", "patients"), ("26–79%", "range across procedures"), ("2024", "PUF year")],
        "tags": ["Opioid prescribing", "NSQIP", "Quality improvement", "Urologic surgery"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '9', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1.</b> Opioid prescription at discharge by procedure category.'}}, {'figure': {'src': 'Figure_1_horizontal.png', 'alt': 'The same comparison, drawn horizontally so the longer procedure labels sit in full.', 'caption': '<b>Figure 1 horizontal.</b> The same comparison, drawn horizontally so the longer procedure labels sit in full. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1b.png', 'alt': 'Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size o', 'caption': '<b>Figure 1b.</b> Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size of that prescription in oral morphine milligram equivalents, by procedure category.'}}, {'figure': {'src': 'Figure_1c.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1c.</b> Opioid prescription at discharge by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1d.png', 'alt': 'Prescription and prescription size by procedure category.', 'caption': '<b>Figure 1d.</b> Prescription and prescription size by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.', 'caption': '<b>Figure 2.</b> Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Opioid prescription at discharge by patient subgroup.', 'caption': '<b>Figure 3.</b> Opioid prescription at discharge by patient subgroup.'}}, {'figure': {'src': 'Figure_3_horizontal.png', 'alt': 'The same subgroups, drawn horizontally.', 'caption': '<b>Figure 3 horizontal.</b> The same subgroups, drawn horizontally. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.', 'caption': '<b>Figure 4.</b> Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '9', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1.</b> Opioid prescription at discharge by procedure category.'}}, {'figure': {'src': 'Figure_1_horizontal.png', 'alt': 'The same comparison, drawn horizontally so the longer procedure labels sit in full.', 'caption': '<b>Figure 1 horizontal.</b> The same comparison, drawn horizontally so the longer procedure labels sit in full. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1b.png', 'alt': 'Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size o', 'caption': '<b>Figure 1b.</b> Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size of that prescription in oral morphine milligram equivalents, by procedure category.'}}, {'figure': {'src': 'Figure_1c.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1c.</b> Opioid prescription at discharge by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1d.png', 'alt': 'Prescription and prescription size by procedure category.', 'caption': '<b>Figure 1d.</b> Prescription and prescription size by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.', 'caption': '<b>Figure 2.</b> Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Opioid prescription at discharge by patient subgroup.', 'caption': '<b>Figure 3.</b> Opioid prescription at discharge by patient subgroup.'}}, {'figure': {'src': 'Figure_3_horizontal.png', 'alt': 'The same subgroups, drawn horizontally.', 'caption': '<b>Figure 3 horizontal.</b> The same subgroups, drawn horizontally. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.', 'caption': '<b>Figure 4.</b> Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '9', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1.</b> Opioid prescription at discharge by procedure category.'}}, {'figure': {'src': 'Figure_1_horizontal.png', 'alt': 'The same comparison, drawn horizontally so the longer procedure labels sit in full.', 'caption': '<b>Figure 1 horizontal.</b> The same comparison, drawn horizontally so the longer procedure labels sit in full. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1b.png', 'alt': 'Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size o', 'caption': '<b>Figure 1b.</b> Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size of that prescription in oral morphine milligram equivalents, by procedure category.'}}, {'figure': {'src': 'Figure_1c.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1c.</b> Opioid prescription at discharge by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1d.png', 'alt': 'Prescription and prescription size by procedure category.', 'caption': '<b>Figure 1d.</b> Prescription and prescription size by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.', 'caption': '<b>Figure 2.</b> Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Opioid prescription at discharge by patient subgroup.', 'caption': '<b>Figure 3.</b> Opioid prescription at discharge by patient subgroup.'}}, {'figure': {'src': 'Figure_3_horizontal.png', 'alt': 'The same subgroups, drawn horizontally.', 'caption': '<b>Figure 3 horizontal.</b> The same subgroups, drawn horizontally. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.', 'caption': '<b>Figure 4.</b> Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '9', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1.</b> Opioid prescription at discharge by procedure category.'}}, {'figure': {'src': 'Figure_1_horizontal.png', 'alt': 'The same comparison, drawn horizontally so the longer procedure labels sit in full.', 'caption': '<b>Figure 1 horizontal.</b> The same comparison, drawn horizontally so the longer procedure labels sit in full. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1b.png', 'alt': 'Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size o', 'caption': '<b>Figure 1b.</b> Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size of that prescription in oral morphine milligram equivalents, by procedure category.'}}, {'figure': {'src': 'Figure_1c.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1c.</b> Opioid prescription at discharge by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1d.png', 'alt': 'Prescription and prescription size by procedure category.', 'caption': '<b>Figure 1d.</b> Prescription and prescription size by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.', 'caption': '<b>Figure 2.</b> Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Opioid prescription at discharge by patient subgroup.', 'caption': '<b>Figure 3.</b> Opioid prescription at discharge by patient subgroup.'}}, {'figure': {'src': 'Figure_3_horizontal.png', 'alt': 'The same subgroups, drawn horizontally.', 'caption': '<b>Figure 3 horizontal.</b> The same subgroups, drawn horizontally. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.', 'caption': '<b>Figure 4.</b> Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '9', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1.</b> Opioid prescription at discharge by procedure category.'}}, {'figure': {'src': 'Figure_1_horizontal.png', 'alt': 'The same comparison, drawn horizontally so the longer procedure labels sit in full.', 'caption': '<b>Figure 1 horizontal.</b> The same comparison, drawn horizontally so the longer procedure labels sit in full. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1b.png', 'alt': 'Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size o', 'caption': '<b>Figure 1b.</b> Prescription and prescription size together: <b>A</b> the share discharged with an opioid, <b>B</b> the size of that prescription in oral morphine milligram equivalents, by procedure category.'}}, {'figure': {'src': 'Figure_1c.png', 'alt': 'Opioid prescription at discharge by procedure category.', 'caption': '<b>Figure 1c.</b> Opioid prescription at discharge by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_1d.png', 'alt': 'Prescription and prescription size by procedure category.', 'caption': '<b>Figure 1d.</b> Prescription and prescription size by procedure category. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.', 'caption': '<b>Figure 2.</b> Opioid prescription at discharge by surgical approach — endoscopic, open, minimally invasive.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Opioid prescription at discharge by patient subgroup.', 'caption': '<b>Figure 3.</b> Opioid prescription at discharge by patient subgroup.'}}, {'figure': {'src': 'Figure_3_horizontal.png', 'alt': 'The same subgroups, drawn horizontally.', 'caption': '<b>Figure 3 horizontal.</b> The same subgroups, drawn horizontally. <i>(layout variant)</i>'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.', 'caption': '<b>Figure 4.</b> Prescriptions above 200 oral morphine milligram equivalents, by patient subgroup — the secondary outcome.'}}]},
            ],
            "people": ["Henry M. Blair", "Edward Wu", "Ariel Schulman"],
            "lede": "Opioids prescribed at discharge are a modifiable source of persistent use and diversion. Using national data on discharge prescriptions, we described how often patients leave with an opioid after urologic surgery and how prescribing varies by procedure, surgical approach and patient characteristics.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "How often does a patient leave the hospital with an opioid after urologic surgery, and is that decided by the operation or by the patient?",
            "approach": ["We identified urologic procedures in the 2024 American College of Surgeons National Surgical Quality Improvement Program (ACS NSQIP) Participant Use File.", "Emergent cases, preoperative admission, moribund status, preoperative sepsis or ventilator dependence, and missing length of stay were excluded.", "The primary outcome was any opioid prescription at discharge; the secondary outcome was a prescription above 200 oral morphine milligram equivalents.", "Rates were compared across procedures, approaches and patient groups with unadjusted two-proportion tests.", 
                "<a href=\"/projects/nsqip-opioids/methods/opioids_replay_Methods.html\">See the methods HTML file for more information</a> \u2014 the written methods the pipeline generated for this cohort: every definition, exclusion and test it applied."
            ],
            "findings": ["Of 59,773 patients, 33,110 (55.4%) were discharged with an opioid.", "Prescribing ranged from 26.0% after bladder tumor resection to 79.1% after kidney surgery and varied by approach (endoscopic 26.9%, open 65.7%, minimally invasive 75.1%).", "Opioids were prescribed less to patients aged ≥ 70 (45.3% vs 62.2%), and more often to women (62.4% vs 53.8%) and inpatients (61.3% vs 51.5%; all p&lt;0.001).", "Readmission rates were similar in those with vs without an opioid (overall <span data-q=\"readmit_rx\">5.8%</span> vs <span data-q=\"readmit_norx\">6.2%</span>) but also varied by procedure (TURBT 5.7% vs 5.6%; Radical prostatectomy 4.1% vs 5.2%)."],
            "findings_note": "More than half of patients leave the hospital with an opioid after urologic surgery. Procedure type explains far more of the variation (26% to 79%) than any patient factor (45% to 62%). Low prescribing after endoscopic procedures suggests opioid-free discharge is feasible for many patients.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-opioids-at-discharge/"}],
            "sidefoot": "Henry M. Blair · Edward Wu · Ariel Schulman<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "nsqip-bph-bleeding", "tab": "BPH Bleeding", "group": "current",
        "title": "Bleeding after TURP, photoselective vaporization and HoLEP",
        "kicker": "ACS NSQIP Participant Use File · 2012–2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Laser procedures for benign prostatic hyperplasia are often chosen to limit bleeding, particularly in anticoagulated men. We compared 30-day bleeding after transurethral resection of the prostate (TURP), photoselective vaporization (PVP) and holmium laser enucleation (HoLEP), and described changes in procedure mix and transfusion over 13 years.",
        "stats": [("123,020", "procedures"), ("0.28", "PVP vs TURP transfusion RR"), ("5.8→14.8%", "HoLEP share"), ("13", "years")],
        "tags": ["BPH", "Surgical therapy", "Bleeding", "NSQIP"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '4', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the tren', 'caption': '<b>Figure 1.</b> Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the trend test compares. Transfusion fell after all three operations.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going', 'caption': '<b>Figure 2.</b> Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going from 5.8% to 14.8%.'}}, {'figure': {'src': 'Figure_3.png', 'alt': "Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b", 'caption': "<b>Figure 3.</b> Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b>A</b> HoLEP vs TURP, <b>B</b> PVP vs TURP."}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.', 'caption': '<b>Figure 4.</b> Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '4', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the tren', 'caption': '<b>Figure 1.</b> Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the trend test compares. Transfusion fell after all three operations.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going', 'caption': '<b>Figure 2.</b> Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going from 5.8% to 14.8%.'}}, {'figure': {'src': 'Figure_3.png', 'alt': "Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b", 'caption': "<b>Figure 3.</b> Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b>A</b> HoLEP vs TURP, <b>B</b> PVP vs TURP."}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.', 'caption': '<b>Figure 4.</b> Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '4', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the tren', 'caption': '<b>Figure 1.</b> Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the trend test compares. Transfusion fell after all three operations.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going', 'caption': '<b>Figure 2.</b> Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going from 5.8% to 14.8%.'}}, {'figure': {'src': 'Figure_3.png', 'alt': "Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b", 'caption': "<b>Figure 3.</b> Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b>A</b> HoLEP vs TURP, <b>B</b> PVP vs TURP."}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.', 'caption': '<b>Figure 4.</b> Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '4', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the tren', 'caption': '<b>Figure 1.</b> Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the trend test compares. Transfusion fell after all three operations.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going', 'caption': '<b>Figure 2.</b> Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going from 5.8% to 14.8%.'}}, {'figure': {'src': 'Figure_3.png', 'alt': "Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b", 'caption': "<b>Figure 3.</b> Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b>A</b> HoLEP vs TURP, <b>B</b> PVP vs TURP."}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.', 'caption': '<b>Figure 4.</b> Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '4', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the tren', 'caption': '<b>Figure 1.</b> Transfusion within 72 hours after BPH surgery, by year and procedure, with 2019–2024 shaded — the era the trend test compares. Transfusion fell after all three operations.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going', 'caption': '<b>Figure 2.</b> Share of BPH procedures by year and procedure type — how the mix moved across thirteen years, with HoLEP going from 5.8% to 14.8%.'}}, {'figure': {'src': 'Figure_3.png', 'alt': "Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b", 'caption': "<b>Figure 3.</b> Thirty-day outcomes after HoLEP and PVP compared with TURP, each arm's rates printed beside its risk ratio. <b>A</b> HoLEP vs TURP, <b>B</b> PVP vs TURP."}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.', 'caption': '<b>Figure 4.</b> Transfusion within 72 hours, 2019–2024 against 2012–2018, by procedure — the era comparison behind the trend.'}}]},
            ],
            "people": ["Henry M. Blair", "Edward Wu", "Michael Lee", "Payam Hakimian"],
            "lede": "Laser procedures for benign prostatic hyperplasia are often chosen to limit bleeding, particularly in anticoagulated men. We compared 30-day bleeding after transurethral resection of the prostate (TURP), photoselective vaporization (PVP) and holmium laser enucleation (HoLEP), and described changes in procedure mix and transfusion over 13 years.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "Laser procedures are chosen to limit bleeding. Across thirteen years of national data, does that hold — and has bleeding fallen for every approach?",
            "approach": ["We identified TURP, PVP and HoLEP cases in the American College of Surgeons National Surgical Quality Improvement Program (ACS NSQIP) Participant Use File, 2012-2024.", "Emergent cases, preoperative admission, moribund status, preoperative sepsis or ventilator dependence, and missing length of stay were excluded.", "Outcomes were transfusion within 72 hours, reoperation and readmission for bleeding, a composite of the three, complications and readmission.", "PVP and HoLEP were compared with TURP using unadjusted relative risks, and yearly transfusion was tested for linear trend.", 
                "See the methods HTML file for more information \u2014 the written methods the pipeline generated, one per comparison: <a href=\"/projects/nsqip-bph-bleeding/methods/bph_bleeding_replay__pvp_Methods.html\">PVP vs TURP</a>, <a href=\"/projects/nsqip-bph-bleeding/methods/bph_bleeding_replay__holep_Methods.html\">HoLEP vs TURP</a>."
            ],
            "findings": ["Of 123,020 procedures, 82,020 were TURP, 31,087 PVP and 9,913 HoLEP; HoLEP’s share rose from 5.8% to 14.8%.", "Compared with TURP, PVP had lower transfusion (<span data-q=\"pvp_transf\">0.25%</span> vs <span data-q=\"turp_transf\">0.90%</span>; relative risk <span data-q=\"pvp_transf_rr\">0.28 (0.22\u20130.35)</span>) and half the bleeding composite (<span data-q=\"pvp_bleed\">1.4%</span> vs <span data-q=\"turp_bleed\">2.6%</span>).", "HoLEP had similar bleeding (<span data-q=\"holep_bleed\">2.5%</span> vs <span data-q=\"turp_bleed\">2.6%</span>) but fewer serious complications (<span data-q=\"holep_serious\">1.4%</span> vs <span data-q=\"turp_serious\">1.7%</span>) and readmissions (<span data-q=\"holep_readmit\">4.1%</span> vs <span data-q=\"turp_readmit\">5.3%</span>).", "Transfusion fell after all three: TURP 1.7% to 0.6%, PVP 0.5% to 0.0% (both p&lt;0.001), HoLEP 2.5% to 0.5% (p=0.049)."],
            "findings_note": "PVP carried the lowest bleeding risk, while HoLEP matched TURP on bleeding with fewer complications and readmissions. Transfusion after surgery for benign prostatic hyperplasia has become rare nationally, declining for every procedure. It is likely that improved techniques, technology, and experience have contributed to this trend. Comparisons are unadjusted and do not account for prostate size.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-bph-bleeding/"}],
            "sidefoot": "Henry M. Blair · Edward Wu · Michael Lee<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "nsqip-same-day-discharge", "tab": "Same-Day Discharge", "group": "current",
        "title": "The national shift to same-day discharge after robotic prostatectomy",
        "kicker": "ACS NSQIP Participant Use File · 2012–2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Medicare removed laparoscopic radical prostatectomy from its Inpatient-Only List in January 2018, allowing same-day discharge. We described national uptake of same-day discharge after robot-assisted radical prostatectomy (RARP) and asked whether its growth has been accompanied by more readmissions or complications.",
        "stats": [("119,220", "patients"), ("<1→15.6%", "same-day discharge"),
                  ("0.78", "readmission risk ratio", "", "readmit_rr0"), ("16×", "growth after 2018")],
        "tags": ["Prostate cancer", "Same-day discharge", "Health policy", "NSQIP"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '2', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1_uptake.png', 'alt': 'Same-day discharge stayed under 1% while laparoscopic prostatectomy sat on Medicare’s Inpatient-Only List, the', 'caption': '<b>Figure 1 uptake.</b> Same-day discharge stayed under 1% while laparoscopic prostatectomy sat on Medicare’s Inpatient-Only List, then climbed every year after the January 2018 removal — 0.9% in 2012 to 15.6% in 2024. Cases per year are printed beneath, because the denominator more than doubles across the series.'}}, {'figure': {'src': 'Figure_2_readmission.png', 'alt': 'Thirty-day readmission by year and discharge timing. Same-day discharge sits at or below overnight stay throug', 'caption': '<b>Figure 2 readmission.</b> Thirty-day readmission by year and discharge timing. Same-day discharge sits at or below overnight stay throughout, and overnight readmission is flat at about 4% while same-day discharge scales sixteenfold — the safety claim the abstract makes. Before 2019 there are fewer than 100 same-day cases a year, so those points swing on a handful of events and are shaded as noise.'}}]},
            ],
            "people": ["Edward Wu", "Henry M. Blair", "Ariel Schulman"],
            "lede": "Medicare removed laparoscopic radical prostatectomy from its Inpatient-Only List in January 2018, allowing same-day discharge. We described national uptake of same-day discharge after robot-assisted radical prostatectomy (RARP) and asked whether its growth has been accompanied by more readmissions or complications.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "Medicare opened the door to same-day discharge after prostatectomy in 2018. Did surgeons walk through it, and did readmissions rise when they did?",
            "approach": ["We identified RARP cases (laparoscopic or robotic; 94% robotic where recorded) in the American College of Surgeons National Surgical Quality Improvement Program (ACS NSQIP) Participant Use File, 2012-2024.", "Emergent cases, preoperative admission, moribund status, preoperative sepsis or ventilator dependence, and missing length of stay were excluded.", "Yearly same-day discharge rates were tested for linear trend.", "Thirty-day outcomes were compared with overnight stay, and readmission between 2012-2018 and 2019-2024, using unadjusted relative risks."],
            "findings": ["Of 119,220 patients, <span data-q=\"n_sdd\">7,088</span> (5.9%) went home the same day.", "The rate stayed below 1% through 2018, then rose to 1.9% in 2019 and 15.6% in 2024 (p&lt;0.001 for trend), including patients aged 70 or older (0.6% to 8.2%).", "Compared with overnight stay, same-day discharge was associated with lower readmission (<span data-q=\"readmit_sdd\">3.3%</span> vs <span data-q=\"readmit_on\">4.2%</span>; relative risk <span data-q=\"readmit_rr\">0.78 (0.69\u20130.89)</span>), complications (<span data-q=\"anycomp_sdd\">5.0%</span> vs <span data-q=\"anycomp_on\">6.4%</span>; <span data-q=\"anycomp_rr\">0.78 (0.71\u20130.87)</span>) and reoperation (<span data-q=\"reop_sdd\">0.5%</span> vs <span data-q=\"reop_on\">1.1%</span>; <span data-q=\"reop_rr\">0.50 (0.36\u20130.68)</span>).", "Overall readmission did not change between eras (4.1% vs 4.2%; relative risk 1.02, 0.97-1.08)."],
            "findings_note": "Same-day discharge after RARP grew sixteenfold after 2018 and now applies to about one in six patients, without a rise in national readmission rates. Lower complication rates after same-day discharge likely reflect selection of healthier patients, and comparisons are unadjusted.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-same-day-discharge/"}],
            "sidefoot": "Edward Wu · Henry M. Blair · Ariel Schulman<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "nsqip-rasp-vs-osp", "tab": "RASP vs OSP", "group": "current",
        "title": "The rapid rise of robot-assisted simple prostatectomy",
        "kicker": "ACS NSQIP Participant Use File · 2022–2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Robot-assisted simple prostatectomy (RASP) is increasingly used for large-gland benign prostatic hyperplasia, but national data on its uptake and early safety compared with open simple prostatectomy (OSP) are limited. We described national adoption of RASP and compared 30-day outcomes between approaches, overall and across patient subgroups.",
        "stats": [("3,033", "simple prostatectomies"), ("73→91%", "robotic share"), ("0.10", "transfusion risk ratio"), ("11.2% vs 28.0%", "any complication")],
        "tags": ["BPH", "Simple prostatectomy", "Robotic surgery", "NSQIP"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '5', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).', 'caption': '<b>Figure 1.</b> Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Transfusion within 72 hours after simple prostatectomy, by year and approach.', 'caption': '<b>Figure 2.</b> Transfusion within 72 hours after simple prostatectomy, by year and approach.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes after simple prostatectomy, RASP against OSP.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes after simple prostatectomy, RASP against OSP.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.', 'caption': '<b>Figure 4.</b> The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Thirty-day complications after simple prostatectomy, complication by complication.', 'caption': '<b>Figure 5.</b> Thirty-day complications after simple prostatectomy, complication by complication.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '5', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).', 'caption': '<b>Figure 1.</b> Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Transfusion within 72 hours after simple prostatectomy, by year and approach.', 'caption': '<b>Figure 2.</b> Transfusion within 72 hours after simple prostatectomy, by year and approach.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes after simple prostatectomy, RASP against OSP.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes after simple prostatectomy, RASP against OSP.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.', 'caption': '<b>Figure 4.</b> The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Thirty-day complications after simple prostatectomy, complication by complication.', 'caption': '<b>Figure 5.</b> Thirty-day complications after simple prostatectomy, complication by complication.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '5', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).', 'caption': '<b>Figure 1.</b> Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Transfusion within 72 hours after simple prostatectomy, by year and approach.', 'caption': '<b>Figure 2.</b> Transfusion within 72 hours after simple prostatectomy, by year and approach.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes after simple prostatectomy, RASP against OSP.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes after simple prostatectomy, RASP against OSP.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.', 'caption': '<b>Figure 4.</b> The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Thirty-day complications after simple prostatectomy, complication by complication.', 'caption': '<b>Figure 5.</b> Thirty-day complications after simple prostatectomy, complication by complication.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '5', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).', 'caption': '<b>Figure 1.</b> Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Transfusion within 72 hours after simple prostatectomy, by year and approach.', 'caption': '<b>Figure 2.</b> Transfusion within 72 hours after simple prostatectomy, by year and approach.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes after simple prostatectomy, RASP against OSP.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes after simple prostatectomy, RASP against OSP.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.', 'caption': '<b>Figure 4.</b> The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Thirty-day complications after simple prostatectomy, complication by complication.', 'caption': '<b>Figure 5.</b> Thirty-day complications after simple prostatectomy, complication by complication.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '5', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p < 0.001).', 'caption': '<b>Figure 1.</b> Robot-assisted share of simple prostatectomy by year (Cochran–Armitage trend z = 9.83, p &lt; 0.001).'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Transfusion within 72 hours after simple prostatectomy, by year and approach.', 'caption': '<b>Figure 2.</b> Transfusion within 72 hours after simple prostatectomy, by year and approach.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes after simple prostatectomy, RASP against OSP.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes after simple prostatectomy, RASP against OSP.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.', 'caption': '<b>Figure 4.</b> The same outcomes within each subgroup — anaesthesia risk class, frailty, age, obesity, anaemia.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Thirty-day complications after simple prostatectomy, complication by complication.', 'caption': '<b>Figure 5.</b> Thirty-day complications after simple prostatectomy, complication by complication.'}}]},
            ],
            "people": ["Edward Wu", "Henry M. Blair", "Marino Kokolis-Lattanzio", "Ariel Schulman"],
            "lede": "Robot-assisted simple prostatectomy (RASP) is increasingly used for large-gland benign prostatic hyperplasia, but national data on its uptake and early safety compared with open simple prostatectomy (OSP) are limited. We described national adoption of RASP and compared 30-day outcomes between approaches, overall and across patient subgroups.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "Robotic simple prostatectomy has all but replaced the open operation. What did that change in transfusion and complications?",
            "approach": ["We identified simple prostatectomies in 2022-2024 within the American College of Surgeons National Surgical Quality Improvement Program (ACS NSQIP) - either RASP (robot used) or OSP (open, no robot).", "Emergent cases, preoperative admission, moribund status, preoperative sepsis or ventilator dependence, and missing length of stay were excluded.", "Robotic share was tested for linear trend.", "Outcomes were compared with unadjusted relative risks and two-proportion or Fisher’s exact tests.", "Subgroups were defined by anesthesia risk class, frailty, age ≥70 years, obesity and anemia.", 
                "<a href=\"/projects/nsqip-rasp-vs-osp/methods/rasp_osp_replay_Methods.html\">See the methods HTML file for more information</a> \u2014 the written methods the pipeline generated for this cohort: every definition, exclusion and test it applied."
            ],
            "findings": ["Of 3,033 simple prostatectomies, 2,580 (85.1%) were RASP, rising from 73.2% in 2022 to 91.2% in 2024 (p-trend&lt;0.001).", "RASP had lower transfusion within 72 hours (<span data-q=\"rasp_transf\">1.8%</span> vs <span data-q=\"osp_transf\">18.3%</span>; relative risk <span data-q=\"transf_rr\">0.10 (0.07\u20130.14)</span>), any complication (<span data-q=\"rasp_anycomp\">11.2%</span> vs <span data-q=\"osp_anycomp\">28.0%</span>), readmission (<span data-q=\"rasp_readmit\">5.5%</span> vs <span data-q=\"osp_readmit\">8.2%</span>) and reoperation (<span data-q=\"rasp_reop\">1.6%</span> vs <span data-q=\"osp_reop\">4.2%</span>).", "Superficial wound infection (0.9% vs 2.6%) and kidney injury (0.7% vs 2.6%) were also less frequent; urinary infection, thromboembolism, pneumonia and sepsis did not differ.", "Lower transfusion held in every subgroup."],
            "findings_note": "RASP now accounts for more than 90% of simple prostatectomies in NSQIP hospitals and is associated with a tenfold lower transfusion rate and less than half the complication rate of OSP, a benefit that persists in older, frail and anemic patients. Comparisons are unadjusted and OSP patients carried more comorbidity, so selection bias is likely.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-rasp-vs-osp/"}],
            "sidefoot": "Edward Wu · Henry M. Blair · Marino Kokolis-Lattanzio<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "nsqip-rasp-elderly", "tab": "RASP in the Elderly", "group": "current",
        "title": "Too old or too frail? An analysis on robot-assisted simple prostatectomy",
        "kicker": "ACS NSQIP Participant Use File · 2022–2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Robot-assisted simple prostatectomy (RASP) is an established surgical approach for the treatment of large-gland benign prostatic hyperplasia (BPH). However, perioperative outcomes following RASP among elderly and frail patients remain incompletely characterized. This study aimed to evaluate and compare 30-day postoperative complications following RASP across age and frailty subgroups.",
        "stats": [("2,580", "men"), ("26.8%", "aged 75 or older"), ("20.5%", "frail (mFI ≥ 2)"), ("0.1%", "mortality")],
        "tags": ["BPH", "Frailty", "Older adults", "Robotic surgery", "NSQIP"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '12', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty str', 'caption': '<b>Figure 1.</b> The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty stratum.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day complications, age 75 and over against under 75.', 'caption': '<b>Figure 2.</b> Thirty-day complications, age 75 and over against under 75.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.', 'caption': '<b>Figure 3.</b> Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Thirty-day complications, men who are both old and frail against men who are neither.', 'caption': '<b>Figure 4.</b> Thirty-day complications, men who are both old and frail against men who are neither.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Prostatectomy-specific complications by age, among cases in the procedure-targeted file.', 'caption': '<b>Figure 5.</b> Prostatectomy-specific complications by age, among cases in the procedure-targeted file.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Prostatectomy-specific complications by frailty.', 'caption': '<b>Figure 6.</b> Prostatectomy-specific complications by frailty.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Prostatectomy-specific complications, both against neither.', 'caption': '<b>Figure 7.</b> Prostatectomy-specific complications, both against neither.'}}, {'figure': {'src': 'Figure_8.png', 'alt': 'Thirty-day outcomes by age and frailty, as one forest plot.', 'caption': '<b>Figure 8.</b> Thirty-day outcomes by age and frailty, as one forest plot.'}}, {'figure': {'src': 'Figure_9.png', 'alt': 'Complications and resource use across the four age-and-frailty groups.', 'caption': '<b>Figure 9.</b> Complications and resource use across the four age-and-frailty groups.'}}, {'figure': {'src': 'Figure_10.png', 'alt': 'Serious complications, infection, readmission and reoperation across the same four groups.', 'caption': '<b>Figure 10.</b> Serious complications, infection, readmission and reoperation across the same four groups.'}}, {'figure': {'src': 'Figure_11.png', 'alt': 'Prostatectomy-specific complications across the four groups.', 'caption': '<b>Figure 11.</b> Prostatectomy-specific complications across the four groups.'}}, {'figure': {'src': 'Figure_12.png', 'alt': 'Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshol', 'caption': '<b>Figure 12.</b> Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshold.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '12', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty str', 'caption': '<b>Figure 1.</b> The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty stratum.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day complications, age 75 and over against under 75.', 'caption': '<b>Figure 2.</b> Thirty-day complications, age 75 and over against under 75.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.', 'caption': '<b>Figure 3.</b> Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Thirty-day complications, men who are both old and frail against men who are neither.', 'caption': '<b>Figure 4.</b> Thirty-day complications, men who are both old and frail against men who are neither.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Prostatectomy-specific complications by age, among cases in the procedure-targeted file.', 'caption': '<b>Figure 5.</b> Prostatectomy-specific complications by age, among cases in the procedure-targeted file.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Prostatectomy-specific complications by frailty.', 'caption': '<b>Figure 6.</b> Prostatectomy-specific complications by frailty.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Prostatectomy-specific complications, both against neither.', 'caption': '<b>Figure 7.</b> Prostatectomy-specific complications, both against neither.'}}, {'figure': {'src': 'Figure_8.png', 'alt': 'Thirty-day outcomes by age and frailty, as one forest plot.', 'caption': '<b>Figure 8.</b> Thirty-day outcomes by age and frailty, as one forest plot.'}}, {'figure': {'src': 'Figure_9.png', 'alt': 'Complications and resource use across the four age-and-frailty groups.', 'caption': '<b>Figure 9.</b> Complications and resource use across the four age-and-frailty groups.'}}, {'figure': {'src': 'Figure_10.png', 'alt': 'Serious complications, infection, readmission and reoperation across the same four groups.', 'caption': '<b>Figure 10.</b> Serious complications, infection, readmission and reoperation across the same four groups.'}}, {'figure': {'src': 'Figure_11.png', 'alt': 'Prostatectomy-specific complications across the four groups.', 'caption': '<b>Figure 11.</b> Prostatectomy-specific complications across the four groups.'}}, {'figure': {'src': 'Figure_12.png', 'alt': 'Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshol', 'caption': '<b>Figure 12.</b> Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshold.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '12', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty str', 'caption': '<b>Figure 1.</b> The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty stratum.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day complications, age 75 and over against under 75.', 'caption': '<b>Figure 2.</b> Thirty-day complications, age 75 and over against under 75.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.', 'caption': '<b>Figure 3.</b> Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Thirty-day complications, men who are both old and frail against men who are neither.', 'caption': '<b>Figure 4.</b> Thirty-day complications, men who are both old and frail against men who are neither.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Prostatectomy-specific complications by age, among cases in the procedure-targeted file.', 'caption': '<b>Figure 5.</b> Prostatectomy-specific complications by age, among cases in the procedure-targeted file.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Prostatectomy-specific complications by frailty.', 'caption': '<b>Figure 6.</b> Prostatectomy-specific complications by frailty.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Prostatectomy-specific complications, both against neither.', 'caption': '<b>Figure 7.</b> Prostatectomy-specific complications, both against neither.'}}, {'figure': {'src': 'Figure_8.png', 'alt': 'Thirty-day outcomes by age and frailty, as one forest plot.', 'caption': '<b>Figure 8.</b> Thirty-day outcomes by age and frailty, as one forest plot.'}}, {'figure': {'src': 'Figure_9.png', 'alt': 'Complications and resource use across the four age-and-frailty groups.', 'caption': '<b>Figure 9.</b> Complications and resource use across the four age-and-frailty groups.'}}, {'figure': {'src': 'Figure_10.png', 'alt': 'Serious complications, infection, readmission and reoperation across the same four groups.', 'caption': '<b>Figure 10.</b> Serious complications, infection, readmission and reoperation across the same four groups.'}}, {'figure': {'src': 'Figure_11.png', 'alt': 'Prostatectomy-specific complications across the four groups.', 'caption': '<b>Figure 11.</b> Prostatectomy-specific complications across the four groups.'}}, {'figure': {'src': 'Figure_12.png', 'alt': 'Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshol', 'caption': '<b>Figure 12.</b> Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshold.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '12', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty str', 'caption': '<b>Figure 1.</b> The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty stratum.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day complications, age 75 and over against under 75.', 'caption': '<b>Figure 2.</b> Thirty-day complications, age 75 and over against under 75.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.', 'caption': '<b>Figure 3.</b> Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Thirty-day complications, men who are both old and frail against men who are neither.', 'caption': '<b>Figure 4.</b> Thirty-day complications, men who are both old and frail against men who are neither.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Prostatectomy-specific complications by age, among cases in the procedure-targeted file.', 'caption': '<b>Figure 5.</b> Prostatectomy-specific complications by age, among cases in the procedure-targeted file.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Prostatectomy-specific complications by frailty.', 'caption': '<b>Figure 6.</b> Prostatectomy-specific complications by frailty.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Prostatectomy-specific complications, both against neither.', 'caption': '<b>Figure 7.</b> Prostatectomy-specific complications, both against neither.'}}, {'figure': {'src': 'Figure_8.png', 'alt': 'Thirty-day outcomes by age and frailty, as one forest plot.', 'caption': '<b>Figure 8.</b> Thirty-day outcomes by age and frailty, as one forest plot.'}}, {'figure': {'src': 'Figure_9.png', 'alt': 'Complications and resource use across the four age-and-frailty groups.', 'caption': '<b>Figure 9.</b> Complications and resource use across the four age-and-frailty groups.'}}, {'figure': {'src': 'Figure_10.png', 'alt': 'Serious complications, infection, readmission and reoperation across the same four groups.', 'caption': '<b>Figure 10.</b> Serious complications, infection, readmission and reoperation across the same four groups.'}}, {'figure': {'src': 'Figure_11.png', 'alt': 'Prostatectomy-specific complications across the four groups.', 'caption': '<b>Figure 11.</b> Prostatectomy-specific complications across the four groups.'}}, {'figure': {'src': 'Figure_12.png', 'alt': 'Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshol', 'caption': '<b>Figure 12.</b> Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshold.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '12', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty str', 'caption': '<b>Figure 1.</b> The cohort by age and frailty: <b>A</b> the four groups, <b>B</b> the age distribution within each frailty stratum.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day complications, age 75 and over against under 75.', 'caption': '<b>Figure 2.</b> Thirty-day complications, age 75 and over against under 75.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.', 'caption': '<b>Figure 3.</b> Thirty-day complications, frail (mFI-5 ≥ 2) against not frail.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'Thirty-day complications, men who are both old and frail against men who are neither.', 'caption': '<b>Figure 4.</b> Thirty-day complications, men who are both old and frail against men who are neither.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Prostatectomy-specific complications by age, among cases in the procedure-targeted file.', 'caption': '<b>Figure 5.</b> Prostatectomy-specific complications by age, among cases in the procedure-targeted file.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Prostatectomy-specific complications by frailty.', 'caption': '<b>Figure 6.</b> Prostatectomy-specific complications by frailty.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Prostatectomy-specific complications, both against neither.', 'caption': '<b>Figure 7.</b> Prostatectomy-specific complications, both against neither.'}}, {'figure': {'src': 'Figure_8.png', 'alt': 'Thirty-day outcomes by age and frailty, as one forest plot.', 'caption': '<b>Figure 8.</b> Thirty-day outcomes by age and frailty, as one forest plot.'}}, {'figure': {'src': 'Figure_9.png', 'alt': 'Complications and resource use across the four age-and-frailty groups.', 'caption': '<b>Figure 9.</b> Complications and resource use across the four age-and-frailty groups.'}}, {'figure': {'src': 'Figure_10.png', 'alt': 'Serious complications, infection, readmission and reoperation across the same four groups.', 'caption': '<b>Figure 10.</b> Serious complications, infection, readmission and reoperation across the same four groups.'}}, {'figure': {'src': 'Figure_11.png', 'alt': 'Prostatectomy-specific complications across the four groups.', 'caption': '<b>Figure 11.</b> Prostatectomy-specific complications across the four groups.'}}, {'figure': {'src': 'Figure_12.png', 'alt': 'Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshol', 'caption': '<b>Figure 12.</b> Thirty-day outcomes by frailty score, mFI-5 from 0 to 3 or more — frailty as a gradient rather than a threshold.'}}]},
            ],
            "people": ["Edward Wu", "Henry M. Blair", "Ariel Schulman"],
            "lede": "Robot-assisted simple prostatectomy (RASP) is an established surgical approach for the treatment of large-gland benign prostatic hyperplasia (BPH). However, perioperative outcomes following RASP among elderly and frail patients remain incompletely characterized. This study aimed to evaluate and compare 30-day postoperative complications following RASP across age and frailty subgroups.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "Age and frailty are routinely used to steer older men away from robotic simple prostatectomy. Do the outcomes justify that?",
            "approach": ["We identified robotic simple prostatectomies in 2022-2024 within the American College of Surgeons National Surgical Quality Improvement Program (ACS NSQIP).", "Serious complications were defined as wound dehiscence/infection, organ space infections, pneumonia, re-intubation, pulmonary embolism, renal failure, cerebrovascular accident, cardiac arrest, sepsis, and septic shock.", "Outcomes were compared with unadjusted relative risks and two-proportion or Fisher’s exact tests.", "Subgroups were defined by frailty (Modified Frailty Index (mFI) ≥ 2) and elderly status (age ≥75 years).", 
                "See the methods HTML file for more information \u2014 the written methods the pipeline generated, one per comparison: <a href=\"/projects/nsqip-rasp-elderly/methods/rasp_elderly_replay__75_only_Methods.html\">Age 75 and over</a>, <a href=\"/projects/nsqip-rasp-elderly/methods/rasp_elderly_replay__frail_only_Methods.html\">Frail</a>, <a href=\"/projects/nsqip-rasp-elderly/methods/rasp_elderly_replay__both_Methods.html\">Both</a>."
            ],
            "findings": ["Of 2,580 men, 691 (26.8%) were aged 75 or older, 519 (20.5%) were frail and 182 (7.2% were both).", "Older men had more complications overall (<span data-q=\"old_anycomp\">13.5%</span> vs <span data-q=\"young_anycomp\">10.3%</span>; RR <span data-q=\"old_anycomp_rr\">1.30 (1.03\u20131.64)</span>), transfusion (<span data-q=\"old_transf\">3.2%</span> vs <span data-q=\"young_transf\">1.3%</span>), non-home discharge (<span data-q=\"old_nonhome\">2.0%</span> vs <span data-q=\"young_nonhome\">0.6%</span>) and stays longer than one day (32.9% vs 25.8%), but similar serious complications (3.8% vs 3.4%) and readmission (5.6% vs 5.5%).", "Frail men had longer stays (36.0% vs 25.6%).", "Mortality was 0.1%."],
            "findings_note": "In men aged 75 or older and frail men, RASP was associated with longer stays, more transfusion, and more non-home discharge. However, rates of serious complication, readmission, and mortality remained low and similar to younger, non-frail men. RASP has demonstrated safety in the frail and elderly population with comparable rates of serious complications, readmission, and mortality.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-rasp-elderly-frail/"}],
            "sidefoot": "Edward Wu · Henry M. Blair · Ariel Schulman<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "nsqip-colpopexy", "tab": "Sacrocolpopexy vs SSLF", "group": "current",
        "title": "Robotic sacrocolpopexy versus transvaginal sacrospinous ligament fixation",
        "kicker": "ACS NSQIP Participant Use File · 2022–2024",
        "status": "Abstract submitted — 2027 AUA Annual Meeting",
        "summary": "Apical pelvic organ prolapse can be repaired abdominally with robotic sacrocolpopexy (SCP) or vaginally with sacrospinous ligament fixation (SSLF), with or without a hysterectomy. While vaginal native tissue repairs are often considered a lower risk option, comparative data on postoperative complications between these remain limited. This study compared 30-day postoperative complications.",
        "stats": [("12,623", "patients"), ("6.6% vs 8.8%", "overall complications"), ("0.70", "UTI risk ratio"), ("5.4% vs 14.0%", "stay beyond one day")],
        "tags": ["Pelvic organ prolapse", "Reconstructive surgery", "Urinary tract infection", "NSQIP"],
        "page": {"kind": "auto"},
        "hub": {
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '7', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.', 'caption': '<b>Figure 1.</b> Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day urinary tract infection by year and procedure.', 'caption': '<b>Figure 2.</b> Thirty-day urinary tract infection by year and procedure.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is wher', 'caption': '<b>Figure 4.</b> The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is where the UTI difference is interrogated.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Individual 30-day complications, robotic SCP against SSLF.', 'caption': '<b>Figure 5.</b> Individual 30-day complications, robotic SCP against SSLF.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.', 'caption': '<b>Figure 6.</b> Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Thirty-day urinary tract infection by subgroup.', 'caption': '<b>Figure 7.</b> Thirty-day urinary tract infection by subgroup.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '7', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.', 'caption': '<b>Figure 1.</b> Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day urinary tract infection by year and procedure.', 'caption': '<b>Figure 2.</b> Thirty-day urinary tract infection by year and procedure.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is wher', 'caption': '<b>Figure 4.</b> The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is where the UTI difference is interrogated.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Individual 30-day complications, robotic SCP against SSLF.', 'caption': '<b>Figure 5.</b> Individual 30-day complications, robotic SCP against SSLF.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.', 'caption': '<b>Figure 6.</b> Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Thirty-day urinary tract infection by subgroup.', 'caption': '<b>Figure 7.</b> Thirty-day urinary tract infection by subgroup.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '7', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.', 'caption': '<b>Figure 1.</b> Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day urinary tract infection by year and procedure.', 'caption': '<b>Figure 2.</b> Thirty-day urinary tract infection by year and procedure.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is wher', 'caption': '<b>Figure 4.</b> The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is where the UTI difference is interrogated.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Individual 30-day complications, robotic SCP against SSLF.', 'caption': '<b>Figure 5.</b> Individual 30-day complications, robotic SCP against SSLF.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.', 'caption': '<b>Figure 6.</b> Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Thirty-day urinary tract infection by subgroup.', 'caption': '<b>Figure 7.</b> Thirty-day urinary tract infection by subgroup.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '7', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.', 'caption': '<b>Figure 1.</b> Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day urinary tract infection by year and procedure.', 'caption': '<b>Figure 2.</b> Thirty-day urinary tract infection by year and procedure.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is wher', 'caption': '<b>Figure 4.</b> The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is where the UTI difference is interrogated.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Individual 30-day complications, robotic SCP against SSLF.', 'caption': '<b>Figure 5.</b> Individual 30-day complications, robotic SCP against SSLF.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.', 'caption': '<b>Figure 6.</b> Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Thirty-day urinary tract infection by subgroup.', 'caption': '<b>Figure 7.</b> Thirty-day urinary tract infection by subgroup.'}}]},
            ],
            "sections_after": [
                {'id': 'figures', 'title': 'Figures', 'nav': 'Figures', 'tag': '7', 'intro': "Produced by the <a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a> from this project's workbook, and recoloured onto the site's palette. Every value drawn here is a cell in that workbook.", 'blocks': [{'figure': {'src': 'Figure_1.png', 'alt': 'Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.', 'caption': '<b>Figure 1.</b> Sacrocolpopexy and sacrospinous ligament fixation cases by year, with the robotic share of SCP.'}}, {'figure': {'src': 'Figure_2.png', 'alt': 'Thirty-day urinary tract infection by year and procedure.', 'caption': '<b>Figure 2.</b> Thirty-day urinary tract infection by year and procedure.'}}, {'figure': {'src': 'Figure_3.png', 'alt': 'Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.', 'caption': '<b>Figure 3.</b> Thirty-day outcomes, robotic sacrocolpopexy against sacrospinous ligament fixation.'}}, {'figure': {'src': 'Figure_4.png', 'alt': 'The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is wher', 'caption': '<b>Figure 4.</b> The same outcomes by subgroup — isolated procedures against those with any concurrent procedure, which is where the UTI difference is interrogated.'}}, {'figure': {'src': 'Figure_5.png', 'alt': 'Individual 30-day complications, robotic SCP against SSLF.', 'caption': '<b>Figure 5.</b> Individual 30-day complications, robotic SCP against SSLF.'}}, {'figure': {'src': 'Figure_6.png', 'alt': 'Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.', 'caption': '<b>Figure 6.</b> Thirty-day outcomes under each cohort definition — how much the result depends on who is counted.'}}, {'figure': {'src': 'Figure_7.png', 'alt': 'Thirty-day urinary tract infection by subgroup.', 'caption': '<b>Figure 7.</b> Thirty-day urinary tract infection by subgroup.'}}]},
            ],
            "people": ["Arsha Venkat", "Edward Wu", "Henry M. Blair", "Allison Polland"],
            "lede": "Apical pelvic organ prolapse can be repaired abdominally with robotic sacrocolpopexy (SCP) or vaginally with sacrospinous ligament fixation (SSLF), with or without a hysterectomy. While vaginal native tissue repairs are often considered a lower risk option, comparative data on postoperative complications between these remain limited. This study compared 30-day postoperative complications.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting. Built with the "
                             "<a href='/projects/nsqip-pipeline/'>NSQIP pipeline</a>.",
            "question": "Vaginal native-tissue repair is often presented as the lower-risk option for apical prolapse. Does the national record agree?",
            "approach": ["We identified patients who underwent SCP (CPT 57425, designated robotic) or SSLF (CPT 57282) in 2022-2024 in the National Surgical Quality Improvement Program (NSQIP).", "Serious complications were defined as wound dehiscence/infection, organ space infections, pneumonia, re-intubation, pulmonary embolism, renal failure, cerebrovascular accident, cardiac arrest, sepsis, and septic shock.", "Other complications included superficial infections, UTI, deep venous thromboses, and blood transfusions.", "Outcomes were compared with unadjusted relative risks (RR) and two-proportion or Fisher’s exact tests.", 
                "See the methods HTML file for more information \u2014 the written methods the pipeline generated, one per comparison: <a href=\"/projects/nsqip-colpopexy/methods/colpo_replay__robotic_scp_Methods.html\">Robotic SCP</a>, <a href=\"/projects/nsqip-colpopexy/methods/colpo_replay__scp_not_robotic_Methods.html\">SCP, not robotic</a>."
            ],
            "findings": ["Of 12,623 patients, 7,589 underwent robotic SCP and 5,034 SSLF; 89% and 94% had concomitant procedures.", "Robotic SCP had fewer overall complications (<span data-q=\"scp_anycomp\">6.6%</span> vs <span data-q=\"sslf_anycomp\">8.8%</span>), reoperations (<span data-q=\"scp_reop\">0.9%</span> vs <span data-q=\"sslf_reop\">1.5%</span>) and stays &gt;1 day (<span data-q=\"scp_los\">5.4%</span> vs <span data-q=\"sslf_los\">14.0%</span>).", "Serious complications (<span data-q=\"scp_serious\">1.4%</span> vs <span data-q=\"sslf_serious\">1.3%</span>) and readmission (1.9% each) were similar.", "UTI was less common after robotic SCP versus SSLF (<span data-q=\"scp_uti\">3.6%</span> vs <span data-q=\"sslf_uti\">5.1%</span>; RR <span data-q=\"uti_rr\">0.70 (0.60\u20130.83)</span>).", "On subgroup analysis of patients without concomitant procedures, UTI risk remained elevated for the SSLF group (RR 0.56 [0.41-0.77])."],
            "findings_note": "Because SCP addresses all vaginal compartments, fewer SCP patients required concomitant procedures, potentially affecting outcomes. UTI differences suggest that the vaginal approach may influence UTI risk. However, unadjusted comparisons and differences in patient selection and prolapse severity may impact findings. Nonetheless, these results may help counsel patients hesitant about SCP.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-nsqip-colpopexy/"}],
            "sidefoot": "Arsha Venkat · Edward Wu · Henry M. Blair<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "oab-pvr", "tab": "PVR Self-Estimation", "group": "current",
        "title": "Can women self-estimate their post-void residual?",
        "kicker": "Cross-sectional study · Urogynecology, Maimonides Medical Center · Brooklyn, 2024–2025",
        "status": "Manuscript — Journal of Rural Health",
        "summary": "AUA guidelines require a post-void residual measurement to diagnose overactive bladder — "
                   "which needs an in-office ultrasound, at odds with the telemedicine pathway the same "
                   "guidelines endorse. One hundred women estimated their own residual before it was measured.",
        "stats": [("100", "women enrolled"), ("22%", "estimated within 30%"),
                  ("95%", "had a normal residual"), ("0", "met retention criteria")],
        "tags": ["Overactive bladder", "Telemedicine", "Guidelines", "Access to care", "Primary care"],
        "page": {"kind": "auto"},
        "paper": {"pdf": "Maimo_Work/1_PVR_Self-Estimation/old_PVR/Henry Edits V7 PVR Manuscript Family Practice.pdf",
                  "label": "Manuscript", "gate": False,
                  "note": "Written for the Journal of Rural Health; earlier versions went to "
                          "Family Practice and JWOCN."},
        "hub": {
            "people": ["Colby Rondeau, MD", "Henry M. Blair", "Sumyia Razzak",
                                    "Sarah Chaudhary", "Trashana Smith", "Michael Silver",
                                    "Allison Polland, MD"],
            "lede": "A guideline can contradict itself. AUA and SUFU guidance endorses telemedicine for the "
                    "initial evaluation of overactive bladder, and separately requires a post-void residual "
                    "measurement to exclude retention — which requires the in-office bladder ultrasound that "
                    "telemedicine was meant to avoid, and that most primary-care offices do not own. The "
                    "practical question for a family physician is not whether PVR <i>can</i> be measured, but "
                    "whether it <i>must</i> be, before treatment can safely begin.",
            "status_detail": "Submitted to <i>Family Practice</i> (Oxford University Press). Approved by the "
                             "Maimonides Medical Center IRB. I am corresponding author.",
            "sections": [
                {
                    "id": "design", "title": "How the study was built", "nav": "How it was built",
                    "intro": "Single-centre cross-sectional study at a urogynecology practice in Brooklyn — "
                             "a dense urban setting — designed so that a negative result would still answer "
                             "the clinical question.",
                    "blocks": [
                        {"h3": "Who was included"},
                        {"prose": "English-speaking women aged 18–85 presenting with bladder complaints — "
                                  "urgency, frequency, sensation of incomplete emptying, hesitancy or "
                                  "incontinence. Women over 85 were excluded to preserve deidentification "
                                  "given how few there were."},
                        {"h3": "Who was excluded, and why it matters"},
                        {"prose": "Anyone with a documented history of catheterization or incomplete "
                                  "emptying. That exclusion is the study's most consequential design "
                                  "decision and its main limitation: it removes precisely the women most "
                                  "likely to have an elevated residual, which is why the retention rate here "
                                  "is not a population baseline."},
                        {"h3": "How the estimate was elicited"},
                        {"prose": "Participants were told that normal bladder capacity is 300–500 mL and a "
                                  "normal residual under 50–100 mL, then shown pre-filled reference balloons "
                                  "at 5, 10, 100 and 200 mL — anchoring the estimate to something physical "
                                  "rather than a number in the abstract. Immediately after voiding they gave "
                                  "an estimate, and ultrasound measurement followed."},
                        {"h3": "What counted as accurate"},
                        {"prose": "Pre-specified as within 30% of the measured value — equivalently, an "
                                  "estimated-to-measured ratio between 0.7 and 1.3 — following Drangsholt et "
                                  "al., in which women estimated <i>voided</i> volumes to that margin. "
                                  "Analysis was by Mann-Whitney U for predictors of accuracy and linear "
                                  "regression of estimated against measured volume."},
                        {"table": {
                            "head": ["Category", "Post-void residual (mL)"],
                            "rows": [["Normal", "&lt; 100"], ["Acceptably elevated", "100 – &lt;200"],
                                     ["Incomplete emptying", "200 – &lt;300"], ["Retention", "≥ 300"]],
                            "note": "<b>Table 1.</b> Retention-risk categories, modified from Ballstaedt et al. "
                                    "The original ≥300 mL and ≥400 mL tiers were combined to align with the AUA "
                                    "threshold for chronic urinary retention."}},
                    ],
                },
                {
                    "id": "cohort", "title": "Who took part", "nav": "Who took part", "tag": "Table 2",
                    "blocks": [
                        {"prose": "One hundred women, median age 68 (IQR 55–76), median inter-void interval "
                                  "2 hours. Measured residuals ranged from 1 to 241 mL."},
                        {"table": {
                            "head": ["Characteristic", "Value"],
                            "rows": [["Age, years — median (IQR)", "68 (55.3–76.0)"],
                                     ["Inter-void interval, hours — median (IQR)", "2 (1–3)"],
                                     ["Caffeinated drinks, cups — median (IQR)", "1.0 (0.6–2.0)"],
                                     ["Non-caffeinated drinks, cups — median (IQR)", "5.0 (3.1–7.0)"],
                                     ["Presenting: urinary frequency", "82%"],
                                     ["Presenting: urinary incontinence", "66%"],
                                     ["Presenting: sensation of incomplete emptying", "33%"],
                                     ["Presenting: hesitancy", "21%"],
                                     ["Urgency without incontinence", "62%"],
                                     ["Nocturia", "60%"],
                                     ["Urgency incontinence", "51%"],
                                     ["Stress incontinence", "47%"],
                                     ["Anxiety", "20%"], ["Type 2 diabetes", "18%"],
                                     ["Depression", "16%"], ["Diuretic use", "5%"],
                                     ["Prior pelvic radiation", "2%"]],
                            "note": "<b>Table 2.</b> Symptoms and comorbidities were yes/no survey items; "
                                    "continuous variables are medians with interquartile range."}},
                    ],
                },
                {
                    "id": "results", "title": "What the measurements showed", "nav": "What it shows",
                    "tag": "Table 3 · Figures 1–3",
                    "blocks": [
                        {"stats": [("95%", "normal residual (<100 mL)", "4% acceptably elevated"),
                                   ("1%", "incomplete emptying", "a single participant"),
                                   ("0%", "met retention criteria", "none reached 300 mL"),
                                   ("29.5", "mean measured residual, mL", "vs 43.0 mL estimated", "mean_meas")]},
                        {"h3": "The estimates were not accurate"},
                        {"prose": "<span data-q=\"est_within\">22%</span> of women estimated within 30% of their "
                                  "measured value. Estimated and measured volumes were significantly but weakly "
                                  "correlated (slope 0.21, 95% CI 0.06–0.36; p = <span data-q=\"reg_p\">0.006</span>), "
                                  "with R² = <span data-q=\"r2\">0.076</span> — "
                                  "the self-estimate explains about 8% of the variance, which is a real "
                                  "association and a useless one for any individual patient."},
                        {"figure": {"src": "fig1.jpg",
                                    "caption": "<b>Figure 1.</b> Measured versus estimated post-void residual, "
                                               "stratified by retention category."}},
                        {"h3": "Category accuracy is a mirage"},
                        {"prose": "Eighty-five per cent of women named the correct residual category — but "
                                  "almost entirely because nearly everyone was normal and nearly everyone "
                                  "guessed normal. Among the 15 who estimated an elevation, only 3 had any "
                                  "elevation at all. Self-identification of an abnormal residual has poor "
                                  "positive predictive value."},
                        {"table": {
                            "head": ["Estimated category", "Normal", "Acceptably elevated",
                                     "Incomplete emptying", "Retention", "Total", "Correctly classified"],
                            "rows": [["Normal", "83", "1", "1", "0", "85", "97.6%"],
                                     ["Acceptably elevated", "10", "2", "0", "0", "12", "16.7%"],
                                     ["Incomplete emptying", "2", "1", "0", "0", "3", "0%"],
                                     ["Retention", "0", "0", "0", "0", "0", "—"],
                                     {"cls": "up", "cells": ["Measured total", "<span data-q=\"meas_normal\">95</span>", "4", "1", "0", "100",
                                              "<span data-q=\"correct_tot\">85.0%</span>"]}],
                            "note": "<b>Table 3, Panel B.</b> Rows are what participants estimated; columns are "
                                    "what was measured. Correctly classified is the diagonal divided by the "
                                    "row total — the proportion of women choosing a category who were right."}},
                        {"figure": {"src": "fig2.jpg",
                                    "caption": "<b>Figure 2.</b> Inter-void interval by urinary-frequency status. "
                                               "Women endorsing frequency void about two hours apart, those denying it "
                                               "about three and a half (Welch p = <span data-q=\"fig1_p\">0.002</span>)."}},
                        {"h3": "Nothing predicted who would estimate well"},
                        {"prose": "Mann-Whitney U tests across every urinary symptom and comorbidity — "
                                  "frequency, incomplete emptying, hesitancy, incontinence, urgency, "
                                  "nocturia, anxiety, depression, diabetes, diuretic use, prior pelvic "
                                  "radiation — found no significant association with estimation accuracy "
                                  "(all p &gt; <span data-q=\"mwu_min\">0.123</span>). There is no subgroup in whom "
                                  "self-estimation can be trusted more."},
                        {"table": {
                            "head": ["Symptom or comorbidity", "Denied", "Endorsed", "p"],
                            "rows": [
                                ["Urinary frequency (complaint)", "1.50 (0.83\u20133.33)", "1.46 (0.79\u20133.85)", "0.977"],
                                ["Incomplete emptying", "1.52 (0.71\u20135.00)", "1.43 (1.00\u20132.50)", "0.822"],
                                ["Urinary hesitancy", "1.49 (0.71\u20133.85)", "1.43 (0.83\u20132.63)", "0.786"],
                                ["Urinary incontinence", "2.25 (0.91\u20135.00)", "1.38 (0.77\u20132.56)", "0.124"],
                                ["Anxiety", "1.43 (0.77\u20133.85)", "1.55 (0.83\u20132.92)", "0.862"],
                                ["Depression", "1.43 (0.78\u20133.59)", "1.55 (0.82\u20134.79)", "0.980"],
                                ["Leaking with urgency", "1.43 (0.67\u20132.78)", "1.52 (0.88\u20135.00)", "0.418"],
                                ["Leaking with Valsalva", "1.49 (0.77\u20132.56)", "1.39 (0.83\u20135.00)", "0.787"],
                                ["Urgent rushing to the bathroom", "1.13 (0.63\u20132.94)", "1.55 (0.83\u20135.00)", "0.297"],
                                ["Frequent urination (checklist)", "1.52 (0.86\u20133.59)", "1.43 (0.77\u20133.59)", "0.709"],
                                ["Nighttime urination", "1.32 (0.69\u20132.75)", "1.73 (0.87\u20135.00)", "0.208"],
                                ["Pelvic radiation", "1.52 (0.80\u20133.85)", "0.75 (0.50\u20131.00)", "0.279"],
                                ["Diabetes", "1.46 (0.83\u20133.33)", "1.41 (0.67\u201310.00)", "0.757"],
                                ["Use of a diuretic", "1.52 (0.80\u20133.85)", "0.83 (0.77\u20130.91)", "0.175"],
                            ],
                            "note": "<b>Table 4.</b> Ratio of estimated to measured residual, median "
                                    "(IQR), among women who denied and who endorsed each item; "
                                    "Mann\u2013Whitney U. Fourteen comparisons, none significant. A ratio "
                                    "of 1 would be a perfect estimate, and every group sits above it \u2014 "
                                    "the typical woman overestimated, whatever she reported."}},
                        {"figure": {"src": "fig3.jpg",
                                    "caption": "<b>Figure 3.</b> Self-estimated category against the measured category. "
                                               "The total bar is the <span data-q=\"correct_tot\">85.0%</span> that is almost "
                                               "entirely the normal row."}},
                        {"callout": "Put it the other way round: of the 15 women who predicted any "
                                    "elevation, 3 had one. A woman\u2019s own claim that she is not "
                                    "emptying carries a positive predictive value near 20%, so the 85% "
                                    "categorical hit rate is a property of the population, not a skill "
                                    "of the patients."},
                                            ],
                },
                {
                    "id": "argument", "title": "The argument the paper actually makes", "nav": "The argument",
                    "blocks": [
                        {"callout": "<b>The headline hypothesis failed, and the clinically useful finding "
                                    "came from the denominator.</b> Women cannot estimate their own residual "
                                    "— so self-estimation is not a substitute for measurement. But almost "
                                    "none of them needed the measurement: 95% normal, one woman with "
                                    "incomplete emptying, nobody in retention."},
                        {"prose": "That reframes the requirement. If the point of measuring PVR before "
                                  "treating overactive bladder is to catch retention, and retention is "
                                  "essentially absent in women presenting with OAB symptoms and no history "
                                  "of incomplete emptying, then the requirement is buying very little at the "
                                  "cost of an in-office visit — a visit that, for some women, is the reason "
                                  "care does not happen at all."},
                        {"prose": "The paper therefore argues for deferral rather than substitution: in "
                                  "low-risk women, treatment can reasonably begin in primary care or by "
                                  "telemedicine, with measurement reserved for those whose history warrants "
                                  "it. Reassurance comes from the low baseline risk, not from the patient's "
                                  "guess."},
                    ],
                },
                {
                    "id": "access", "title": "What it means where the scan is not",
                    "nav": "In primary care",
                    "blocks": [
                        {"prose":
                            "Overactive bladder is one of the commonest reasons a woman sees her primary "
                            "care physician, and the AUA/SUFU guideline asks for a post-void residual "
                            "before the diagnosis is settled. The 2024 update names telemedicine as a "
                            "reasonable first consultation \u2014 then asks for an in-person visit "
                            "afterwards for examination, urinalysis and residual measurement. What the "
                            "first sentence offers in access, the second takes back."},
                        {"prose":
                            "Bladder ultrasound is seldom at hand in general practice. For a clinician "
                            "without one the question is not whether a residual <em>can</em> be measured; "
                            "it is whether it <em>must</em> be, before treatment can safely start. That "
                            "is a question about the prior probability of retention, and this cohort "
                            "answers it directly: 95% normal, 1% with incomplete emptying, none in "
                            "retention."},
                        {"h3": "A rule that works without a scanner"},
                        {"bullets": [
                            "<b>Measure</b> when the history raises a specific concern \u2014 prior "
                            "retention or incomplete emptying, previous catheterization, neurologic "
                            "disease, pelvic surgery.",
                            "<b>Otherwise treat.</b> Behavioural measures and pharmacotherapy can begin "
                            "on the symptom history alone, with the residual deferred rather than "
                            "skipped.",
                            "<b>Never substitute the patient\u2019s own estimate for the scan.</b> That "
                            "is the one thing this study tested directly, and the one thing it rules out.",
                        ]},
                        {"callout":
                            "The deferral argument rests on the low baseline risk, not on the estimate. "
                            "Those are different claims, and only the first survives the data."},
                        {"prose":
                            "This is also why the paper is written for a rural-health readership. The "
                            "practice itself is metropolitan \u2014 Kings County, New York, Rural-Urban "
                            "Continuum Code 1 \u2014 so the cohort is not a rural sample and does not "
                            "claim to be. What transfers is the shape of the problem: a guideline step "
                            "that requires equipment, in settings where that equipment is the binding "
                            "constraint on access. Whether the baseline risk holds in rural primary care "
                            "is the open question, and the paper says so."},
                    ],
                },
                {
                    "id": "limitations", "title": "Limitations", "nav": "Limitations",
                    "blocks": [
                        {"bullets": [
                            "<b>Urban, single centre.</b> Enrolment was at one metropolitan practice (Rural-Urban Continuum Code 1) and participants\u2019 own residences were never classified, so nothing here measures rural care directly. Comorbidity burden and access to follow-up may differ; the argument needs confirming in rural primary care before it is acted on there.",
                            "<b>The excluded women are the ones at risk.</b> Excluding prior catheterization "
                            "or documented incomplete emptying enriched the cohort toward low residuals by "
                            "design. The 1% and 0% figures describe women presenting with OAB symptoms "
                            "without that history — not population baselines.",
                            "<b>Ultrasound, not catheterization.</b> Straight catheterization is the "
                            "reference standard; bladder ultrasound was used as non-invasive and previously "
                            "shown not to differ significantly.",
                            "<b>One measurement, one moment.</b> Residual volume varies between voids and "
                            "over time; a cross-sectional design cannot capture that.",
                            "<b>Anchoring may have inflated estimates.</b> Reference balloons and stated "
                            "normal ranges were given to make estimates meaningful, and may have pushed "
                            "symptomatic women toward guessing high.",
                            "<b>Concurrent OAB medication was not recorded</b>, and it changes emptying "
                            "independently of underlying function.",
                            "<b>Women only.</b> A prostate creates an obstruction risk with no analogue "
                            "here, so none of this transfers to men.",
                        ]},
                    ],
                },
            ],
            "next": "A longitudinal design correlating symptoms with both measured and estimated residual "
                    "over time, and a low-risk rule tested prospectively against in-office evaluation — the "
                    "study that would turn a deferral argument into a pathway.",
            "sidefoot": "Colby Rondeau, MD · Henry M. Blair · Allison Polland, MD<br>Department of Urogynecology, Maimonides Medical Center<br>Brooklyn, NY · 2024–2025",
        },
    },

    {
        "slug": "oab-adi", "tab": "Deprivation & Access", "group": "current",
        "title": "Does neighborhood deprivation predict urogynecologic access in Brooklyn?",
        "kicker": "Cross-sectional study · Maimonides Medical Center · Nov 2024 – Aug 2025",
        "status": "Manuscript V3",
        "summary": "The Area Deprivation Index stands in for a patient's material circumstances across "
                   "American health services research. It was built where distance means a car. Brooklyn is "
                   "not that place — so does it measure what it claims to measure here?",
        "stats": [("120", "women enrolled"), ("30 vs 30 min", "travel time, disadvantaged vs advantaged"),
                  ("$5.00 vs $2.95", "travel cost"), ("91.5% vs 77.2%", "urge frequency (p = 0.033)")],
        "tags": ["Overactive bladder", "Health equity", "Area Deprivation Index", "Urban health", "Telehealth"],
        "page": {"kind": "auto"},
        "paper": {"pdf": "_source/manuscripts/ADI-and-Travel-Time-V3.pdf",
                  "label": "Manuscript V3",
                  "note": "Written for the Journal of Urban Health, with Colby Rondeau, MD and "
                          "Allison Polland, MD."},
        "hub": {
            "people": ["Colby Rondeau, MD", "Luke Jenusaitis, MD", "Elizabeth DeSellier",
                                    "Rebecca Bergmann", "Peace Deh", "Michael Silver",
                                    "Henry M. Blair", "Allison Polland, MD"],
            "lede": "Deprivation indices are used as a proxy for the barriers a patient faces, and the "
                    "barrier they most directly encode is travel: in most of the country, a poorer "
                    "neighborhood means a longer, costlier trip to specialty care. New York has a subway. "
                    "This study asks whether the index still tracks access where the transit system does "
                    "not care how wealthy your block is.",
            "status_detail": "Manuscript V3. Single-centre cross-sectional study, IRB approved, enrolling "
                             "November 2024 – August 2025. I am co-corresponding author.",
            "sections": [
                {
                    "id": "design", "title": "How the study was built", "nav": "How it was built",
                    "intro": "A survey study designed so that the null result would still say something — "
                             "by measuring travel burden directly rather than inferring it from the index.",
                    "blocks": [
                        {"h3": "Who was included"},
                        {"prose": "English-speaking women aged 18–85 presenting for evaluation of overactive "
                                  "bladder — urgency, frequency, perceived incomplete emptying, hesitancy or "
                                  "incontinence. Women with known incomplete emptying, prior catheterization "
                                  "or a current catheter were excluded, as were women over 85, to preserve "
                                  "deidentification. Of 144 approached, 120 met criteria."},
                        {"h3": "How deprivation was measured"},
                        {"prose": "Participants located their home on the Neighborhood Atlas — the "
                                  "University of Wisconsin's Area Deprivation Index map — and the ADI value "
                                  "for that block group was recorded, from 1 (least deprived) to 10 (most). "
                                  "Because the distribution in this population was so compressed, scores "
                                  "were dichotomized at advantaged (ADI ≤ 2) versus disadvantaged (ADI ≥ 3), "
                                  "following Gill et al. in a population with similarly limited variation."},
                        {"h3": "What was measured instead of assumed"},
                        {"prose": "Travel time, travel cost, mode of transport (public versus private) and "
                                  "whether the patient was accompanied — asked directly, rather than modelled "
                                  "from address. Symptom severity was captured by presenting complaint and by "
                                  "self-reported inter-void interval as a proxy."},
                        {"h3": "Powering and analysis"},
                        {"prose": "Sixty participants per group gives 80% power at α = 0.05 for an effect "
                                  "size of 0.65 on a two-sided Wilcoxon-Mann-Whitney test — that is, a 65% "
                                  "probability that a random observation from one group exceeds one from the "
                                  "other. Continuous variables were compared with Wilcoxon rank-sum and "
                                  "reported as medians with IQR; categorical variables with chi-square, or "
                                  "Fisher's exact where expected counts fell below five. Comparisons beyond "
                                  "the pre-specified travel-time and travel-cost outcomes were exploratory "
                                  "and not adjusted for multiple testing."},
                        {"callout": "<b>Why the powering matters for reading this study.</b> The design was "
                                    "sized to detect a moderate difference. It did not find one — which is a "
                                    "more informative null than an underpowered study failing to reject."},
                    ],
                },
                {
                    "id": "travel", "title": "Travel burden did not differ", "nav": "Travel burden",
                    "tag": "Table 2 · Figure 1",
                    "blocks": [
                        {"stats": [("30 vs 30 min", "median travel time", "IQR 23.5–45 vs 15–40; p = 0.085"),
                                   ("$5.00 vs $2.95", "median travel cost", "IQR 0.88–11.50 vs 0–7.00; p = 0.062"),
                                   ("31.7% vs 20%", "public transport use", "p = 0.144"),
                                   ("23.3% vs 31.7%", "accompanied to the visit", "p = 0.307")]},
                        {"prose": "Neither primary outcome differed significantly. Both showed a trend in the "
                                  "expected direction — disadvantaged women travelling somewhat longer and "
                                  "paying somewhat more — and both distributions overlapped substantially, "
                                  "with only modest upward shifts."},
                        {"figure": {"src": "fig1.jpg",
                                    "caption": "<b>Figure 1.</b> Distributions of travel time and travel cost "
                                               "by ADI group. The overlap is the finding."}},
                        {"callout": "<b>A trend worth naming honestly.</b> p = 0.062 on cost is not "
                                    "significance, and the paper does not claim it. But a recurring $2 "
                                    "difference each way, across a treatment course requiring repeated "
                                    "visits, can matter to a patient even when it does not reach α = 0.05."},
                        {"figure": {"src": "fig2.jpg",
                                    "caption": "<b>Figure 2.</b> Transport mode and visit accompaniment by "
                                               "ADI group."}},
                    ],
                },
                {
                    "id": "symptoms", "title": "One difference did appear", "nav": "Symptoms",
                    "tag": "Table 1",
                    "blocks": [
                        {"prose": "Disadvantaged women endorsed <b>urinary urge frequency</b> as a presenting "
                                  "complaint far more often — <span data-q=\"urge_dis\">91.5%</span> versus <span data-q=\"urge_adv\">77.2%</span> (p = <span data-q=\"urge_p\">0.033</span>). No other "
                                  "presenting complaint or comorbidity differed."},
                        {"table": {
                            "head": ["Measure", "Disadvantaged", "Advantaged", "p"],
                            "rows": [{"cls": "up", "cells": ["Urinary urge frequency", "91.5%", "77.2%", "0.033"]},
                                     ["Urinary frequency (without urge)", "76.7%", "75.0%", "0.831"],
                                     ["Inter-void interval, hours (median)", "2 (1–3)", "2 (1–3)", "0.753"],
                                     ["Median age, years", "61.5", "68.5", "0.331"],
                                     ["Travel time, minutes (median)", "30", "30", "0.085"],
                                     ["Travel cost, dollars (median)", "5.00", "2.95", "0.062"],
                                     ["Public transportation", "31.7%", "20.0%", "0.144"],
                                     ["Accompanied to visit", "23.3%", "31.7%", "0.307"]],
                            "note": "<b>Table 1–2, selected rows.</b> Wilcoxon rank-sum for continuous "
                                    "variables, chi-square or Fisher's exact for categorical."}},
                        {"prose": "The distinction between the two frequency items is the interesting part: "
                                  "plain frequency was identical between groups, while <i>urge</i> frequency "
                                  "— the more bothersome symptom — was not. That points at a difference in "
                                  "burden or in delay before presenting, rather than a difference in how far "
                                  "anyone had to travel."},
                        {"h3": "Everything else was null"},
                        {"prose": "Exploratory comparisons across the remaining survey items — leaking with "
                                  "urgency, leaking with Valsalva, urgency-related rushing, nocturia, "
                                  "prolapse symptoms, estimated and measured post-void residual, caffeine and "
                                  "non-caffeine intake, and telehealth experience and willingness — showed no "
                                  "significant differences by ADI group."},
                    ],
                },
                {
                    "id": "reading", "title": "How to read a null result", "nav": "Reading the null",
                    "blocks": [
                        {"callout": "<b>Two explanations fit the data, and they have opposite implications.</b> "
                                    "Either transit genuinely equalizes travel burden in New York, or the "
                                    "index failed to identify who is disadvantaged here."},
                        {"h3": "The transit explanation"},
                        {"prose": "A subway system that costs the same from every neighborhood removes the "
                                  "mechanism through which deprivation usually produces travel burden. If "
                                  "that is what happened, the finding is encouraging: dense transit narrows "
                                  "one specialty-care disparity, and attention should move to the barriers "
                                  "it does not touch."},
                        {"h3": "The instrument explanation"},
                        {"prose": "ADI weights home value heavily. In a city where a modest apartment costs "
                                  "what a comfortable house costs elsewhere, that weighting compresses and "
                                  "left-skews the deprivation distribution — which is exactly why scores had "
                                  "to be dichotomized at 2 rather than at the conventional midpoint. On this "
                                  "reading the null says the index is mis-calibrated for dense urban housing "
                                  "markets, and studies using it here may be measuring housing cost rather "
                                  "than deprivation."},
                        {"prose": "The urge-frequency difference slightly favours the second reading: the "
                                  "groups <i>did</i> differ in something clinically real, so the "
                                  "dichotomization was not pure noise — it simply did not track travel."},
                        {"h3": "Either way, telehealth looks acceptable"},
                        {"prose": "Willingness to use video visits was high in both groups (<span data-q=\"video_adv\">71.4%</span> and <span data-q=\"video_dis\">67.3%</span>), "
                                  "which makes remote care a plausible way to reduce travel burden regardless "
                                  "of which explanation holds."},
                    ],
                },
                {
                    "id": "limitations", "title": "Limitations", "nav": "Limitations",
                    "blocks": [
                        {"bullets": [
                            "<b>Single centre, one city.</b> Findings describe a Brooklyn urogynecology "
                            "clinic; the transit explanation is by construction not generalizable to "
                            "car-dependent settings.",
                            "<b>Compressed ADI distribution.</b> Dichotomizing at ADI 2 was forced by the "
                            "population's homogeneity and departs from conventional cut-points, which limits "
                            "comparison with other ADI literature.",
                            "<b>Self-reported travel.</b> Time and cost came from patients rather than from "
                            "routing data, and are subject to recall.",
                            "<b>Exploratory comparisons were not corrected</b> for multiple testing, so the "
                            "urge-frequency difference should be treated as hypothesis-generating.",
                            "<b>Everyone surveyed had already arrived.</b> The women who could not make the "
                            "trip at all are, by construction, absent from a clinic-based sample — the "
                            "hardest limitation for any access study to escape.",
                        ]},
                    ],
                },
            ],
            "next": "A larger multisite study across cities with different transit density would separate "
                    "the two explanations directly: if the null persists where transit is strong and "
                    "disappears where it is not, the mechanism is transit rather than the instrument.",
            "sidefoot": "Colby Rondeau, MD · Henry M. Blair · Allison Polland, MD<br>Maimonides Medical Center · SUNY Downstate<br>Brooklyn, NY · 2024–2025",
        },
    },

    {
        "slug": "nocturia-goals", "tab": "Nocturia Goals", "group": "current",
        "title": "What do patients with nocturia actually want treated?",
        "kicker": "EpiNP \u00b7 US population-based cross-sectional survey \u00b7 adults 30 and older",
        "status": "Manuscript V3 \u00b7 abstract submitted to the 2027 AUA Annual Meeting",
        "summary": "Nocturia trials judge success by one number: voids per night. We asked 7,539 adults "
                   "what they would actually like treated. Fewer voids was the most common single answer "
                   "\u2014 and a majority wanted something else.",
        "stats": [("7,539", "respondents"),
                  ("52.6%", "wanted something other than fewer voids"),
                  ("1", "void tolerated before seeking care"),
                  ("14.3%", "bothered enough to want treatment")],
        "tags": ["Nocturia", "Patient-reported outcomes", "Trial design", "EpiNP", "Endpoints"],
        "paper": {"pdf": "Maimo_Work/7_Nocturia/Henry - V3 - What Do Patients with Nocturia Want Treated_ Patient-Defined Goals and Tolerance Beyond Void Count.pdf",
                  "label": "Manuscript V3", "note": "With Oliver Menken."},
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Oliver B. Menken", "Benjamin H. Parker", "Henry M. Blair",
                       "Isabel X. Guan", "Jeffrey P. Weiss, MD, PhD"],
            "lede": "Nocturia trials are built on a countable outcome: voids per night. It is easy to "
                    "measure and easy to compare, and it may not be the thing patients are trying to "
                    "change. A treatment that removes one void from three may or may not be a treatment "
                    "that changes a life. So we asked.",
            "status_detail": "Manuscript V3 complete; abstract submitted to the 2027 AUA Annual Meeting. "
                             "Secondary analysis of the EpiNP baseline survey "
                             "(<a href=\'https://clinicaltrials.gov/study/NCT04125186\'>NCT04125186</a>).",
            "sections": [
                {"id": "question", "title": "The question", "nav": "The question",
                 "blocks": [
                     {"prose": [
                         "Guidelines and trials characterise nocturia treatment success almost entirely "
                         "through two numbers: the change in mean nocturnal voids per night, and the "
                         "proportion of patients reaching a 50% reduction. No minimal clinically "
                         "important difference has ever been established empirically \u2014 in its "
                         "absence, Cochrane reviewers adopted one fewer void per night as a working "
                         "threshold.",
                         "But bother does not rise linearly with void count. Patients with one nightly "
                         "episode can be meaningfully bothered, and the steepest rise in bother falls "
                         "across the second and third. A drop from four voids to three may be nothing "
                         "like a drop from two to one. And the count says nothing at all about which "
                         "part of the symptom \u2014 the waking, the sleep, the urgency, the leakage "
                         "\u2014 a patient most wants addressed."]},
                     {"callout": "How many nocturnal voids will patients tolerate before they want "
                                 "treatment, how much reduction has to happen before they would call a "
                                 "medication effective, and what do they want treated in the first "
                                 "place?"},
                 ]},
                {"id": "design", "title": "How it was done", "nav": "How it was done",
                 "blocks": [
                     {"prose":
                         "The Epidemiology of Nocturnal Polyuria study (EpiNP) is a US population-based "
                         "cross-sectional survey of community-dwelling adults aged 30 and over, recruited "
                         "to approximate the general population by age, sex and race. This is a secondary "
                         "analysis of its baseline web survey \u2014 specifically the nocturia "
                         "treatment-preference and medication items \u2014 and does not use the "
                         "three-day bladder diary component."},
                     {"h3": "What was asked"},
                     {"bullets": [
                         "<b>Desire for treatment.</b> Whether the respondent was bothered by nighttime "
                         "urination enough to want to reduce it. Yes or no.",
                         "<b>Tolerance threshold.</b> How many nighttime urinations they were willing to "
                         "live with without pursuing treatment.",
                         "<b>Primary treatment goal.</b> One of five mutually exclusive options: fewer "
                         "nighttime urinations, better sleep, less nighttime urgency, no nighttime "
                         "leakage, or other.",
                         "<b>Meaningful-improvement threshold.</b> How many fewer voids a night it would "
                         "take to recognise that a medication was working. Secondary endpoint.",
                     ]},
                     {"h3": "Cohort and analysis"},
                     {"prose":
                         "Of the 10,190 EpiNP baseline respondents, 7,539 had complete data on every core "
                         "preference variable and formed the primary complete-case cohort; records routed "
                         "past the preference items by skip logic, or carrying placeholder or "
                         "out-of-range values, were excluded before analysis. Counts are reported as "
                         "median [IQR] and proportions with Wilson score intervals. Goal distributions "
                         "were compared with Pearson chi-square tests, and two logistic models were "
                         "fitted \u2014 one for wanting treatment, one for choosing a goal other than "
                         "fewer voids. Analyses were run and independently validated in SPSS."},
                 ]},
                {"id": "cohort", "title": "Who answered", "nav": "Who answered",
                 "tag": "Table 1",
                 "blocks": [
                     {"table": {
                         "head": ["Characteristic", "Value"],
                         "rows": [
                             ["Primary complete-case cohort, n", "7,539"],
                             ["Age, years \u2014 median [IQR]", "57 [43\u201366]"],
                             ["Male sex, n (%)", "3,480 (46.2%)"],
                             ["Female sex, n (%)", "4,059 (53.8%)"],
                             ["Nocturnal voids tolerated without treatment \u2014 median [IQR]",
                              "1 [1\u20132]"],
                             ["Wanted treatment or reduction, n (%; 95% CI)",
                              "1,081 (14.3%; 13.6\u201315.2)"],
                             ["Secondary cohort with a valid meaningful-improvement answer, n", "1,082"],
                             ["Voids of reduction needed to perceive benefit \u2014 median [IQR]",
                              "1 [0\u20132]"],
                         ],
                         "note": "<b>Table 1.</b> Counts as median [interquartile range]; proportions "
                                 "with Wilson score 95% confidence intervals."}},
                     {"callout": "Most people were not asking for help. Only one in seven was bothered "
                                 "enough to want treatment at all, and the median respondent was "
                                 "prepared to live with one void a night. That is the backdrop against "
                                 "which a one-void reduction has to be judged."},
                 ]},
                {"id": "goals", "title": "What they want treated", "nav": "What they want",
                 "tag": "Table 2",
                 "blocks": [
                     {"prose":
                         "Fewer nighttime urinations was the most common single answer. It was also a "
                         "minority answer: 3,969 of 7,539 respondents \u2014 52.6% \u2014 named "
                         "something else as the thing they most wanted treated."},
                     {"table": {
                         "head": ["Primary treatment goal", "n / N", "% (95% CI)"],
                         "rows": [
                             ["Fewer nighttime urinations", "3,570 / 7,539", "47.4% (46.2\u201348.5)"],
                             ["Better or improved sleep", "2,185 / 7,539", "29.0% (28.0\u201330.0)"],
                             ["Less nighttime urgency", "1,003 / 7,539", "13.3% (12.6\u201314.1)"],
                             ["No nighttime leakage", "511 / 7,539", "6.8% (6.2\u20137.4)"],
                             ["Other", "270 / 7,539", "3.6% (3.2\u20134.0)"],
                             {"cls": "up", "cells": ["<b>Any non-void-count goal, combined</b>",
                                                     "<b>3,969 / 7,539</b>",
                                                     "<b>52.6% (51.5\u201353.8)</b>"]},
                         ],
                         "note": "<b>Table 2.</b> Wilson score 95% confidence intervals. The five goals "
                                 "were not chosen with equal frequency (chi-square goodness-of-fit, "
                                 "p &lt; 0.001)."}},
                     {"callout": "Sleep alone \u2014 29.0% \u2014 is chosen nearly twice as often as "
                                 "urgency and leakage combined. An endpoint that counts voids records "
                                 "none of it."},
                 ]},
                {"id": "threshold", "title": "What counts as better",
                 "nav": "What counts as better",
                 "blocks": [
                     {"prose":
                         "Among the 1,082 respondents who answered the secondary item, the median "
                         "reduction needed to recognise that a medication was working was one fewer void "
                         "per night [IQR 0\u20132]. That is the one number in this study that agrees "
                         "with current practice: Cochrane\u2019s working threshold of one void, adopted "
                         "for want of an empirical anchor, turns out to be roughly where patients put "
                         "it too."},
                     {"callout": "So the magnitude trials use is about right. What they measure is not."},
                 ]},
                {"id": "subgroups", "title": "Who wants what", "nav": "Who wants what",
                 "tag": "Table 3",
                 "blocks": [
                     {"table": {
                         "head": ["Comparison", "Goal emphasised", "Subgroup vs referent", "p"],
                         "rows": [
                             ["Female vs male", "Better or improved sleep", "31.1% vs 26.5%",
                              "&lt; 0.001"],
                             ["Female vs male", "Fewer nighttime urinations", "42.5% vs 53.0%",
                              "&lt; 0.001"],
                             ["Age &gt; 65 vs \u2264 65 years", "Better or improved sleep",
                              "32.2% vs 27.8%", "&lt; 0.001"],
                             ["Overactive bladder vs none", "Less nighttime urgency", "20.5% vs 12.9%",
                              "&lt; 0.001"],
                         ],
                         "note": "<b>Table 3.</b> Proportion within each subgroup selecting the "
                                 "indicated goal; p values are Pearson chi-square tests of the overall "
                                 "goal distribution within each comparison. Exploratory and "
                                 "hypothesis-generating."}},
                     {"prose":
                         "Men chose void count; women chose sleep. Older respondents chose sleep more "
                         "often than younger ones. Respondents with overactive bladder chose urgency "
                         "relief at nearly twice the rate of those without. A single endpoint applied "
                         "across all of them measures each group\u2019s priority with different "
                         "fidelity."},
                 ]},
                {"id": "models", "title": "What predicts each", "nav": "What predicts each",
                 "tag": "Tables 4\u20135",
                 "blocks": [
                     {"h3": "Who wants treatment at all"},
                     {"table": {
                         "head": ["Predictor", "aOR", "95% CI", "p"],
                         "rows": [
                             {"cls": "up", "cells": ["Overactive bladder", "4.95",
                                                     "3.93\u20136.22", "&lt; 0.001"]},
                             ["Insomnia or sleep difficulty", "1.68", "1.41\u20132.00", "&lt; 0.001"],
                             ["Mobility limitation", "1.58", "1.30\u20131.91", "&lt; 0.001"],
                             ["Diabetes", "1.40", "1.18\u20131.67", "&lt; 0.001"],
                             ["Diuretic use", "1.38", "1.15\u20131.66", "&lt; 0.001"],
                             ["Male sex", "1.24", "1.08\u20131.43", "0.002"],
                             ["Age, per year", "0.99", "0.98\u20130.99", "&lt; 0.001"],
                             ["Hypertension", "1.14", "0.97\u20131.32", "0.102"],
                             ["Sleep apnea requiring CPAP or device", "1.05", "0.86\u20131.29", "0.614"],
                             ["Heart disease or condition", "0.94", "0.74\u20131.19", "0.617"],
                         ],
                         "note": "<b>Table 4.</b> Outcome: bothered enough to want treatment or "
                                 "reduction (1,081 events among 7,539). All predictors mutually "
                                 "adjusted."}},
                     {"h3": "Who wants something other than fewer voids"},
                     {"table": {
                         "head": ["Predictor", "aOR", "95% CI", "p"],
                         "rows": [
                             {"cls": "up", "cells": ["Overactive bladder", "1.30",
                                                     "1.04\u20131.62", "0.023"]},
                             ["Insomnia or sleep difficulty", "1.29", "1.13\u20131.48", "&lt; 0.001"],
                             ["Age, per year", "1.01", "1.00\u20131.01", "0.002"],
                             ["Hypertension", "0.89", "0.81\u20130.99", "0.038"],
                             {"cls": "down", "cells": ["Male sex", "0.67", "0.61\u20130.73",
                                                       "&lt; 0.001"]},
                             ["Diuretic use", "1.12", "0.98\u20131.29", "0.107"],
                             ["Heart disease or condition", "1.12", "0.94\u20131.33", "0.197"],
                             ["Mobility limitation", "1.09", "0.94\u20131.28", "0.260"],
                             ["Sleep apnea requiring CPAP or device", "1.07", "0.92\u20131.25", "0.364"],
                             ["Diabetes", "1.01", "0.88\u20131.15", "0.924"],
                         ],
                         "note": "<b>Table 5.</b> Outcome: selecting any goal other than fewer "
                                 "nighttime urinations (3,969 events among 7,539). All predictors "
                                 "mutually adjusted."}},
                     {"callout": "The two models point the same way. Overactive bladder and insomnia "
                                 "\u2014 the phenotypes most likely to want treatment at all \u2014 "
                                 "are also the ones most likely to want something other than a lower "
                                 "count. The patients a trial is most likely to enrol are the patients "
                                 "its endpoint serves worst."},
                 ]},
                {"id": "limitations", "title": "What this cannot tell you",
                 "nav": "Limitations",
                 "blocks": [
                     {"bullets": [
                         "Cross-sectional and self-reported throughout, including every comorbidity: "
                         "these are conditions respondents say they were diagnosed with, not chart "
                         "diagnoses.",
                         "Respondents came from an online research panel, so internet access and panel "
                         "membership are built into the sample even though recruitment targeted the "
                         "general population by age, sex and race.",
                         "A single most-important goal was forced from five fixed options. Someone who "
                         "wants both fewer voids and better sleep had to discard one.",
                         "The complete-case restriction drops 2,651 of 10,190 respondents. Those routed "
                         "past the preference items by skip logic are not missing at random.",
                         "The subgroup comparisons are exploratory and were not corrected for multiple "
                         "testing.",
                         "Preferences stated on a survey are not the same as choices made in a clinic "
                         "with a prescription in front of you.",
                     ]},
                 ]},
            ],
            "next": "If what patients want treated is not what trials measure, the argument follows for "
                    "a goal-attainment endpoint \u2014 one that asks whether the outcome a patient "
                    "named actually improved \u2014 reported alongside void count rather than instead "
                    "of it.",
            "sidefoot": "Oliver B. Menken \u00b7 Henry M. Blair \u00b7 Jeffrey P. Weiss, MD, PhD<br>"
                        "Department of Urology, SUNY Downstate Health Sciences University",
            "footnote": "Every number on this page is read from the V3 manuscript tables.",
        },
    },

    {
        "slug": "retzius-retention", "tab": None, "group": "current",
        "title": "Urinary retention after Retzius-sparing prostatectomy",
        "kicker": "Retrospective cohort · Maimonides Medical Center",
        "status": "Manuscript V1 · IRB protocol in place for a prospective follow-on",
        "summary": "Retzius-sparing robotic prostatectomy gives men better early continence, but preserving "
                   "the anterior compartment may cost postoperative retention — and no study has examined "
                   "retention as a primary outcome or identified who is at risk.",
        "tags": ["Prostate cancer", "RARP", "Urinary retention", "Surgical outcomes"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Edward Wu, MD", "Henry M. Blair", "Ervin Teper, MD",
                                    "David Silver, MD"],
            "lede": "Retzius-sparing robotic prostatectomy is chosen for a reason: men regain continence "
                    "sooner. The anatomy that buys that advantage — an untouched anterior compartment — is "
                    "also the anatomy that could obstruct. Retention after the operation has been reported "
                    "in passing, never as the outcome of interest, and nobody has said which men are at risk.",
            "question": "What is the incidence of urinary retention after Retzius-sparing RARP, and which "
                        "preoperative measurements predict it?",
            "approach": [
                "A retrospective cohort of roughly 200 consecutive patients who underwent Retzius-sparing "
                "RARP, with retention as the primary outcome rather than an incidental complication.",
                "Anatomic predictors: membranous urethral length, intravesical prostatic protrusion and "
                "prostate volume.",
                "Clinical predictors: baseline LUTS, PSA, diabetes, prior retention, prior "
                "ureteral or urethral procedures, cardiovascular and cerebrovascular disease, and a "
                "modified frailty index.",
                "Pharmacologic exposure before and after surgery: alpha-blockers, 5-ARIs and ADT.",
            ],
            "status_detail": "Manuscript V1. An IRB protocol and a 48-reference literature review are in "
                             "place for a prospective follow-on study.",
            "next": "The prospective study, in which the candidate predictors are measured before surgery "
                    "rather than reconstructed from charts — the design that can turn an association into "
                    "a preoperative risk estimate a surgeon could act on.",
            "sidefoot": "Edward Wu, MD · Henry M. Blair · Ervin Teper, MD · David Silver, MD<br>Department of Urology, Maimonides Medical Center",
            "in_progress": True,
        },
    },

    {
        "slug": "focal-therapy-continence", "tab": None, "group": "current",
        "title": "Continence outcomes after focal therapy for prostate cancer",
        "kicker": "Chart review · Maimonides Medical Center",
        "status": "Early stage",
        "summary": "Urinary outcomes — incontinence and leakage — after HIFU and irreversible "
                   "electroporation, the ablative options offered in place of whole-gland treatment.",
        "tags": ["Prostate cancer", "Focal therapy", "HIFU", "Irreversible electroporation", "Continence"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Christopher Edwards, MD", "Henry M. Blair", "David Silver, MD"],
            "lede": "Focal therapy is offered on a continence argument: treat part of the gland, spare the "
                    "function. That argument deserves outcome data from the men who took it.",
            "question": "What are the urinary continence outcomes — incontinence, leakage — after HIFU and "
                        "irreversible electroporation for prostate cancer?",
            "approach": [
                "Chart review of patients treated with HIFU or irreversible electroporation.",
                "Continence and leakage as the primary outcomes, recorded against baseline function.",
            ],
            "status_detail": "Early stage — cohort assembly underway.",
            "sidefoot": "Christopher Edwards, MD · Henry M. Blair · David Silver, MD<br>Department of Urology, Maimonides Medical Center",
            "in_progress": True,
        },
    },

    {
        "slug": "ketamine-cystitis", "tab": None, "group": "current",
        "title": "Ketamine cystitis in the United States",
        "kicker": "National Inpatient Sample \u00b7 2016\u20132021",
        "status": "Abstract submitted \u2014 2027 AUA Annual Meeting",
        "summary": "Ketamine reaches patients two ways now \u2014 illicitly, and by prescription for "
                   "depression and chronic pain \u2014 and admissions for its bladder toxicity rose 140% "
                   "in six years. Where those admissions happened only partly matches where the drug "
                   "is seized, which points at medical access as an under-recognized contributor.",
        "stats": [("+140%", "rise in admissions, 2016\u20132021"),
                  ("4,020", "estimated admissions"),
                  ("41.5", "mean age, years"),
                  ("52.2%", "insured by Medicaid")],
        "tags": ["Ketamine cystitis", "Epidemiology", "Substance use", "National Inpatient Sample",
                 "Real-world data"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Marc Ganz, MD", "Michael West", "Yitzchak Katlowitz", "Henry M. Blair",
                       "Gina DeMeo", "Christopher Edwards, MD", "Arshia Sandozi, DO",
                       "Ariel Schulman, MD"],
            "lede": "Ketamine use has moved in a decade from club drug to prescribed treatment for "
                    "depression and chronic pain. Its bladder toxicity is well described in case "
                    "series and poorly described at national scale \u2014 which is a problem if "
                    "prescribing keeps rising.",
            "status_detail": "Abstract submitted to the 2027 AUA Annual Meeting.",
            "question": "How common is ketamine-associated cystitis in the United States, who "
                        "develops it, and does its geography follow illicit supply or medical access?",
            "approach": [
                "We analysed the 2016\u20132021 National Inpatient Sample. Suspected ketamine cystitis "
                "was defined by concurrent ICD-10-CM diagnoses of a hallucinogen-related disorder and "
                "lower urinary tract symptoms.",
                "NIS weights gave annual rates per 100,000 admissions and variation across Census "
                "divisions.",
                "Drug Enforcement Administration Forensic Laboratory Information System ketamine "
                "reports were mapped by division and standardised to Census populations \u2014 a "
                "proxy for illicit supply.",
                "Published retail-dispensing data and national ketamine-clinic counts were reviewed "
                "to put medical access beside it.",
            ],
            "findings": [
                "An estimated 4,020 admissions were identified. Rates rose 140%, from 1.22 per "
                "100,000 admissions in 2016 to 2.92 in 2021.",
                "Mean age was 41.5 years; 66.5% were male, 52.2% had Medicaid, and 80.3% were "
                "treated at urban teaching hospitals.",
                "Geographic admission patterns only partially overlapped those of 11,329 DEA "
                "ketamine reports from the same years.",
                "Over the same period published retail data showed a 350% increase in patients "
                "dispensed ketamine from 2018\u20132023, and over 300 ketamine-focused clinics were "
                "listed nationally.",
            ],
            "findings_note": "Admissions rose 140% with only partial geographic overlap with illicit "
                             "ketamine reports. Against rapidly expanding retail dispensing and clinic "
                             "access, illicit use alone may not explain the growing burden; medical "
                             "exposure may be an under-recognised contributor and warrants direct "
                             "investigation.",
            "materials": [{"label": "Read the abstract (passphrase)",
                           "url": "/downloads/abstract-ketamine-cystitis/"}],
            "sidefoot": "Marc Ganz, MD \u00b7 Henry M. Blair<br>Department of Urology, "
                        "Maimonides Medical Center",
        },
    },

    {
        "slug": "urogyn-perceptions",
        "tab": "Urogyn Survey",
        "group": "current",
        "title": "How urology residents see urogynecology",
        "kicker": "National survey \u00b7 US urology residency programs \u00b7 July\u2013August 2026",
        "status": "Three manuscripts drafted \u00b7 three abstracts submitted to the 2027 AUA Annual Meeting",
        "summary": "Urogynecology and reconstructive pelvic surgery takes fellows from both urology and gynaecology, but few come from urology. We surveyed 115 residents nationally about what they are exposed to, who mentors them, what they think the field is, and when they decide. Exposure and mentorship did not explain who was interested.",
        "stats": [
            ("115", "residents responded"),
            ("46.1%", "any fellowship interest"),
            ("28.7%", "have a URPS mentor"),
            ("90.4%", "say URPS belongs in urology"),
        ],
        "tags": [
            "Medical education",
            "Workforce",
            "Urogynecology",
            "Survey research",
            "Fellowship training",
        ],
        "page": {
            "kind": "auto",
        },
        "hub": {
            "people": [
                "Gina DeMeo",
                "Henry M. Blair",
                "Nina Robins",
                "Luke Jenusaitis",
                "Jubin Matloubieh",
            ],
            "lede": "Exposure and mentorship are the standard explanation for why residents do or do not choose a subspecialty. We asked 115 urology residents across the country, and neither one explained who was interested. What did was gender, structured teaching, what residents believed the operating was like \u2014 and, above all, whether they had already made up their minds.",
            "status_detail": "Three manuscripts drafted from one survey; three abstracts submitted to the 2027 AUA Annual Meeting. Approved by the Maimonides Medical Center IRB (2026-02-08-MMC) and funded by the Maimonides Research and Development Foundation.",
            "question": "Urogynecology and reconstructive pelvic surgery takes fellows from both urology and gynaecology, but few come from urology. Is that because residents never see the field, because they think it belongs to someone else, or because of something else entirely?",
            "approach": [
                "A 24-item REDCap survey emailed to program directors and coordinators at every ACGME-accredited US urology residency, July to August 2026, for forwarding to residents. Voluntary and anonymous; 116 returned, one blank, leaving 115.",
                "It asked about training year, age and gender; program type; whether the program had fellowship-trained URPS faculty and an institutional fellowship; seven separate kinds of clinical exposure; the year of first meaningful exposure; mentorship and its influence.",
                "Six perception statements on five-point Likert scales, eight predefined barriers, a free-text question on what would raise interest, and when the fellowship decision was made.",
                "Proportions with Wilson score intervals; two-proportion z-tests with Woolf odds ratios; Mann\u2013Whitney for timing; Cochran\u2013Armitage for the trend across training years; Benjamini\u2013Hochberg correction across the seven exposure types; then multivariable logistic regression, ordinal and dichotomised.",
            ],
            "sections": [
                {
                    "id": "who",
                    "title": "Who answered",
                    "nav": "Who answered",
                    "intro": "115 residents, every training year represented, mostly from academic programs.",
                    "blocks": [
                        {
                            "stats": [
                                ("115", "residents", "of 116 returned"),
                                ("30.1", "mean age", "SD 2.8, range 26\u201342"),
                                ("86.1%", "academic programs", "99 of 115"),
                            ],
                        },
                        {
                            "table": {
                                "head": [
                                    "Characteristic",
                                    "n",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "Women",
                                        "48",
                                        "41.7%",
                                    ],
                                    [
                                        "Men",
                                        "63",
                                        "54.8%",
                                    ],
                                    [
                                        "Non-binary",
                                        "3",
                                        "2.6%",
                                    ],
                                    [
                                        "Preferred not to say",
                                        "1",
                                        "0.9%",
                                    ],
                                    [
                                        "PGY-1",
                                        "25",
                                        "21.7%",
                                    ],
                                    [
                                        "PGY-2",
                                        "19",
                                        "16.5%",
                                    ],
                                    [
                                        "PGY-3",
                                        "27",
                                        "23.5%",
                                    ],
                                    [
                                        "PGY-4",
                                        "17",
                                        "14.8%",
                                    ],
                                    [
                                        "PGY-5",
                                        "22",
                                        "19.1%",
                                    ],
                                    [
                                        "PGY-6",
                                        "5",
                                        "4.3%",
                                    ],
                                ],
                            },
                        },
                    ],
                },
                {
                    "id": "environment",
                    "title": "What residents are actually trained in",
                    "nav": "The environment",
                    "intro": "Three quarters train alongside a fellowship-trained URPS urologist, and three quarters have meaningful exposure by PGY-3. On the face of it, the pipeline is not starved of exposure.",
                    "blocks": [
                        {
                            "table": {
                                "head": [
                                    "URPS educational environment",
                                    "n",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "Fellowship-trained URPS faculty in the department",
                                        "89",
                                        "77.4%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;No such faculty",
                                        "23",
                                        "20.0%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;Unsure",
                                        "3",
                                        "2.6%",
                                    ],
                                    [
                                        "Institutional URPS fellowship",
                                        "43",
                                        "37.4%",
                                    ],
                                    [
                                        "Formal URPS didactics or curriculum",
                                        "77",
                                        "67.0%",
                                    ],
                                    [
                                        "First meaningful exposure \u2014 PGY-1",
                                        "26",
                                        "22.6%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;PGY-2",
                                        "30",
                                        "26.1%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;PGY-3",
                                        "28",
                                        "24.3%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;PGY-4",
                                        "11",
                                        "9.6%",
                                    ],
                                    [
                                        "&nbsp;&nbsp;&nbsp;Never",
                                        "20",
                                        "17.4%",
                                    ],
                                ],
                            },
                        },
                        {
                            "callout": "<b>Faculty buy curriculum, not just contact.</b> Programs with a URPS-trained urologist were far likelier to run formal didactics \u2014 73.0% (65/89) versus 43.5% (10/23), p&nbsp;=&nbsp;0.007. That matters, because didactics is the only kind of exposure that tracked with interest.",
                        },
                    ],
                },
                {
                    "id": "mentorship",
                    "title": "The mentorship gap is not a supply problem",
                    "nav": "Mentorship",
                    "blocks": [
                        {
                            "table": {
                                "head": [
                                    "Mentorship",
                                    "n / N",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "Has a URPS mentor",
                                        "33 / 115",
                                        "28.7%",
                                    ],
                                    [
                                        "Mentor moderately or significantly influential",
                                        "21 / 32",
                                        "65.6%",
                                    ],
                                    [
                                        "Of those without one, said the program could easily provide one",
                                        "60 / 81",
                                        "74.1%",
                                    ],
                                ],
                            },
                        },
                        {
                            "prose": "Fewer than a third had a mentor, and three quarters of those who did not believed one was available for the asking. Mentorship was also independent of exposure: it predicted neither whether meaningful exposure happened (12.1% vs 19.5% reporting none; OR 1.76, 95% CI 0.54\u20135.72; p&nbsp;=&nbsp;0.34) nor when it happened (81.8% vs 69.5% by PGY-3; p&nbsp;=&nbsp;0.18; median PGY-2 in both groups).",
                        },
                        {
                            "callout": "The cheapest finding in the study: programs could pair residents with URPS faculty rather than waiting to be asked.",
                        },
                    ],
                },
                {
                    "id": "perceptions",
                    "title": "What residents think the field is",
                    "nav": "Perceptions",
                    "intro": "Agreement or strong agreement with each statement, among 115 residents.",
                    "blocks": [
                        {
                            "table": {
                                "head": [
                                    "Statement",
                                    "Agree",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "URPS has a clearly defined role within urology",
                                        "104",
                                        "90.4%",
                                    ],
                                    [
                                        "The surgical complexity of URPS is appealing",
                                        "75",
                                        "65.2%",
                                    ],
                                    [
                                        "Work\u2013life balance appears favourable",
                                        "73",
                                        "63.5%",
                                    ],
                                    [
                                        "My program encourages involvement in female pelvic medicine",
                                        "68",
                                        "59.1%",
                                    ],
                                    [
                                        "A career in URPS would be satisfying for me",
                                        "44",
                                        "38.3%",
                                    ],
                                    [
                                        "URPS should primarily be an OBGYN subspecialty",
                                        "3",
                                        "2.6%",
                                    ],
                                ],
                            },
                        },
                        {
                            "prose": "The identity question the field argues about internally is, for residents, settled: <span data-q=\"role_in_uro\">90.4%</span> say URPS belongs in urology and the same proportion reject the idea that it is really a gynaecology subspecialty. The soft spot is further down the list \u2014 only 38.3% expect the career itself to satisfy them, and a third actively disagree.",
                        },
                    ],
                },
                {
                    "id": "interest",
                    "title": "Who is interested, and who is not",
                    "nav": "Interest",
                    "blocks": [
                        {
                            "stats": [
                                ("46.1%", "any interest", "53 of 115; 95% CI 37.3\u201355.2%"),
                                ("60.0% \u2192 27.3%", "PGY-1 to PGY-5", "p = 0.007 for trend"),
                                ("31.7% vs 64.6%", "men vs women", "OR 0.26; p < 0.001"),
                            ],
                        },
                        {
                            "h3": "Interest falls across training",
                        },
                        {
                            "prose": "Interest ran from 60.0% in PGY-1 to 27.3% in PGY-5, with none of the five PGY-6 residents interested (Cochran\u2013Armitage z&nbsp;=&nbsp;\u22122.72, p&nbsp;=&nbsp;0.007). Residents in PGY-4 or later reported interest less often than PGY-1 to 3 (31.8% vs 54.9%; OR 0.38; p&nbsp;=&nbsp;0.016). Cross-sectionally this could be attrition or a cohort difference \u2014 either way the window is early.",
                        },
                        {
                            "h3": "Exposure and mentorship did not sort people",
                        },
                        {
                            "table": {
                                "head": [
                                    "Bivariate association with any interest",
                                    "With",
                                    "Without",
                                    "OR (95% CI)",
                                    "p",
                                ],
                                "rows": [
                                    [
                                        "Moderate or extensive clinical exposure",
                                        "46.6%",
                                        "44.4%",
                                        "1.09 (0.46\u20132.59)",
                                        "0.85",
                                    ],
                                    [
                                        "Didactics or formal curriculum",
                                        "53.2%",
                                        "31.6%",
                                        "2.47 (1.09\u20135.59)",
                                        "0.028*",
                                    ],
                                    [
                                        "Has a URPS mentor",
                                        "48.5%",
                                        "45.1%",
                                        "\u2014",
                                        "0.74",
                                    ],
                                    [
                                        "Male gender",
                                        "31.7%",
                                        "64.6%",
                                        "0.26 (0.12\u20130.56)",
                                        "&lt;0.001",
                                    ],
                                ],
                            },
                        },
                        {
                            "tblnote": "*Did not survive Benjamini\u2013Hochberg correction across the seven exposure types (p = 0.100). Of those seven, didactics was the only one that differed at all.",
                        },
                        {
                            "h3": "The gender gap is not an exposure gap",
                        },
                        {
                            "prose": "Men and women reported similar didactic exposure (69.8% vs 62.5%; p&nbsp;=&nbsp;0.42), similar clinical exposure (73.0% vs 79.2%; p&nbsp;=&nbsp;0.45) and similar mentorship (25.4% vs 35.4%; p&nbsp;=&nbsp;0.25). But didactics worked differently for each: among women, interest was 80.0% with didactics versus 38.9% without (OR 6.29, 1.71\u201323.14; p&nbsp;=&nbsp;0.004); among men, 34.1% versus 26.3% (OR 1.45; p&nbsp;=&nbsp;0.54). The gap was widest precisely where teaching was present.",
                        },
                        {
                            "h3": "Adjusted",
                        },
                        {
                            "table": {
                                "head": [
                                    "Multivariable model",
                                    "OR",
                                    "p",
                                ],
                                "rows": [
                                    [
                                        "Clinical exposure, per level (ordinal interest)",
                                        "1.96",
                                        "0.018",
                                    ],
                                    [
                                        "Male gender (ordinal)",
                                        "0.21",
                                        "&lt;0.001",
                                    ],
                                    [
                                        "Training year, per year (ordinal)",
                                        "0.62",
                                        "0.003",
                                    ],
                                    [
                                        "Strongly agrees surgery is complex and appealing (ordinal)",
                                        "19.93",
                                        "&lt;0.001",
                                    ],
                                    [
                                        "Formal didactic exposure (any interest)",
                                        "6.07",
                                        "0.020",
                                    ],
                                    [
                                        "Male gender (any interest)",
                                        "0.16",
                                        "0.018",
                                    ],
                                    [
                                        "Surgical complexity appeal (any interest)",
                                        "21.65",
                                        "0.043",
                                    ],
                                ],
                            },
                        },
                        {
                            "tblnote": "No mentorship measure was associated with interest in either model.",
                        },
                    ],
                },
                {
                    "id": "timing",
                    "title": "The decision window is the finding",
                    "nav": "Decision timing",
                    "blocks": [
                        {
                            "table": {
                                "head": [
                                    "When the fellowship decision was made",
                                    "n",
                                    "%",
                                    "Any interest",
                                ],
                                "rows": [
                                    [
                                        "Early \u2014 PGY-1 to 2",
                                        "46",
                                        "40.0%",
                                        "10.9%",
                                    ],
                                    [
                                        "Mid-residency \u2014 PGY-3 to 4",
                                        "32",
                                        "27.8%",
                                        "53.1%",
                                    ],
                                    [
                                        "Late \u2014 PGY-5 or later",
                                        "0",
                                        "0%",
                                        "\u2014",
                                    ],
                                    [
                                        "Not yet decided",
                                        "37",
                                        "32.2%",
                                        "83.8%",
                                    ],
                                ],
                            },
                        },
                        {
                            "prose": "Adjusted, mid-residency deciders (OR 23.26) and the undecided (OR 57.45) were far likelier than early deciders to report interest, both p&nbsp;&lt;&nbsp;0.001. Residents who named career uncertainty as a barrier were <i>more</i> interested, not less \u2014 79.3% versus 34.9%, adjusted OR 5.92, p&nbsp;=&nbsp;0.035.",
                        },
                        {
                            "callout": "Read carefully, those odds ratios are partly tautological: residents who have decided have mostly decided against. The honest version is descriptive \u2014 a third of residents are still undecided, and more than four in five of them are at least slightly interested. That is the group worth reaching.",
                        },
                    ],
                },
                {
                    "id": "barriers",
                    "title": "Why not, in residents\u2019 own words",
                    "nav": "Barriers",
                    "blocks": [
                        {
                            "table": {
                                "head": [
                                    "Barrier selected",
                                    "n",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "Preference for another subspecialty",
                                        "75",
                                        "65.2%",
                                    ],
                                    [
                                        "Narrowed scope of practice",
                                        "38",
                                        "33.0%",
                                    ],
                                    [
                                        "Limited exposure",
                                        "34",
                                        "29.6%",
                                    ],
                                    [
                                        "Uncertainty about career plans",
                                        "29",
                                        "25.2%",
                                    ],
                                    [
                                        "Scope overlaps with gynaecology",
                                        "29",
                                        "25.2%",
                                    ],
                                    [
                                        "Lack of mentorship",
                                        "16",
                                        "13.9%",
                                    ],
                                    [
                                        "Other",
                                        "15",
                                        "13.0%",
                                    ],
                                    [
                                        "Work\u2013life balance",
                                        "3",
                                        "2.6%",
                                    ],
                                ],
                            },
                        },
                        {
                            "tblnote": "Residents selected a median of 2 barriers; 39.1% chose one and 31.3% chose three or more.",
                        },
                        {
                            "h3": "The reachable group is smaller than it looks",
                        },
                        {
                            "table": {
                                "head": [
                                    "Among the 62 residents with no interest",
                                    "n",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "Cited only modifiable barriers",
                                        "8",
                                        "12.9%",
                                    ],
                                    [
                                        "Cited only fixed barriers",
                                        "23",
                                        "37.1%",
                                    ],
                                    [
                                        "Cited both",
                                        "26",
                                        "41.9%",
                                    ],
                                    [
                                        "Cited neither",
                                        "5",
                                        "8.1%",
                                    ],
                                ],
                            },
                        },
                        {
                            "prose": "So 49 of 62 uninterested residents (79.0%) named at least one barrier no program can change. Counting barrier frequencies alone would suggest a third of residents might be won over by fixing scope or exposure; counting each resident\u2019s whole set shows that most who name a modifiable barrier name a fixed one too.",
                        },
                        {
                            "h3": "What would change their minds",
                        },
                        {
                            "table": {
                                "head": [
                                    "Theme in 58 free-text answers",
                                    "%",
                                ],
                                "rows": [
                                    [
                                        "More or earlier exposure",
                                        "40%",
                                    ],
                                    [
                                        "Fellowship structure or duration",
                                        "21%",
                                    ],
                                    [
                                        "Broader scope of practice",
                                        "19%",
                                    ],
                                    [
                                        "Fixed disinterest or external constraints",
                                        "17%",
                                    ],
                                    [
                                        "Patient population",
                                        "7%",
                                    ],
                                    [
                                        "Work\u2013life balance",
                                        "2%",
                                    ],
                                ],
                            },
                        },
                        {
                            "prose": "\u201cEarlier surgical exposure in residency and more lectures on those topics earlier as well.\u201d \u00b7 \u201cIf we had more exposure to a Uro trained [URPS] faculty then I would be more interested.\u201d \u00b7 \u201cThe main thing preventing me from pursuing is that it is not a 1 year fellowship.\u201d \u00b7 \u201cBroader training to develop a skill set that equally prepares me for male reconstructive procedures as well.\u201d \u00b7 And, plainly: \u201cI am mainly disinterested due to the patient population. Nothing can really change that.\u201d",
                        },
                        {
                            "h3": "Having no URPS urologist changes what residents complain about",
                        },
                        {
                            "table": {
                                "head": [
                                    "Among the 112 residents who knew",
                                    "No URPS faculty (n=23)",
                                    "Has faculty (n=89)",
                                    "OR (95% CI)",
                                    "p",
                                ],
                                "rows": [
                                    [
                                        "Cited limited exposure",
                                        "52.2%",
                                        "23.6%",
                                        "3.53 (1.36\u20139.16)",
                                        "0.011",
                                    ],
                                    [
                                        "Cited lack of mentorship",
                                        "34.8%",
                                        "9.0%",
                                        "5.40 (1.75\u201316.62)",
                                        "0.004",
                                    ],
                                ],
                            },
                        },
                        {
                            "tblnote": "The other six barriers did not differ by faculty availability (all p \u2265 0.28).",
                        },
                    ],
                },
                {
                    "id": "limits",
                    "title": "What this cannot tell you",
                    "nav": "Limitations",
                    "blocks": [
                        {
                            "bullets": [
                                "Cross-sectional, so the fall in interest across training years could be attrition or a cohort difference, and nothing here establishes cause.",
                                "Distribution through program leadership means there is no exact response rate, and residents interested in URPS were likelier to answer \u2014 so 46.1% is probably an overestimate.",
                                "Women were over-represented (41.7% of respondents versus roughly a third of US urology residents), and women reported more interest, which pushes the same way.",
                                "Residents cluster within programs, and program identity was not collected, so that clustering could not be modelled.",
                                "The multivariable models carry few events per covariate, which is why some intervals are very wide \u2014 the complexity-appeal odds ratios especially.",
                                "Faculty and fellowship presence, exposure and interest were all self-reported; three residents were unsure about their own program.",
                                "Free text was coded by one investigator without an inter-rater measure, and classifying a barrier as modifiable or fixed is a judgment others might make differently.",
                            ],
                        },
                    ],
                },
            ],
            "materials": [
                {
                    "label": "Manuscript \u2014 Exposure isn\u2019t everything (passphrase)",
                    "url": "/downloads/urps-exposure-manuscript/",
                },
                {
                    "label": "Manuscript \u2014 Who owns URPS? (passphrase)",
                    "url": "/downloads/urps-who-owns-manuscript/",
                },
                {
                    "label": "Manuscript \u2014 Why not URPS? (passphrase)",
                    "url": "/downloads/urps-why-not-manuscript/",
                },
                {
                    "label": "Abstract \u2014 Exposure isn\u2019t everything (passphrase)",
                    "url": "/downloads/abstract-urps-exposure/",
                },
                {
                    "label": "Abstract \u2014 Who owns URPS? (passphrase)",
                    "url": "/downloads/abstract-urps-who-owns/",
                },
                {
                    "label": "Abstract \u2014 Why not URPS? (passphrase)",
                    "url": "/downloads/abstract-urps-why-not/",
                },
            ],
            "sidefoot": "Gina DeMeo \u00b7 Henry M. Blair \u00b7 Nina Robins \u00b7 Luke Jenusaitis \u00b7 Jubin Matloubieh<br>Department of Urology, Maimonides Medical Center<br>Survey fielded July\u2013August 2026",
        },
    },

    {
        "slug": "aua-core-videos", "tab": "AUA Core Videos", "group": "current",
        "title": "AUA Core Curriculum teaching videos",
        "kicker": "American Urological Association · Core Curriculum teaching video submission",
        "status": "Submitted — AUA Core Curriculum, 31 August 2026",
        "summary": "Two procedures residents mostly learn by standing next to someone doing them: "
                   "sacral neuromodulation lead placement and vaginal pessary fitting. Both were "
                   "scripted, filmed and cut as teaching videos and submitted to the AUA's Core "
                   "Curriculum.",
        "stats": [("2", "videos submitted"), ("15:07", "total runtime"),
                  ("6", "pessary types covered"), ],
        "tags": ["Medical education", "Surgical video", "Sacral neuromodulation",
                 "Pessary", "AUA Core Curriculum"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair", "Luke Jenusaitis, MD", "Allison Polland, MD"],
            "lede": "The AUA Core Curriculum is where urology's apprenticeship gets written down for "
                    "everyone. These are two entries built for it — a sacral neuromodulation lead "
                    "placement and a pessary fitting — scripted, filmed, narrated and cut, and "
                    "submitted on 31 August 2026.",
            "status_detail": "Both videos were submitted to the AUA Core Curriculum on "
                             "<b>31 August 2026</b>, each with its written abstract and a "
                             "non-exclusive license to AUA Education &amp; Research. Runtimes are "
                             "7:58 and 7:09 — both inside the AUA's hard eight-minute cap. Awaiting "
                             "the AUA's decision; the cuts will be linked here once released.",
            "question": "How do you teach a procedure whose difficulty is entirely in the hands — where "
                        "to stand, what to feel for, what the wrong answer looks like — to someone who "
                        "cannot be in the room?",
            "approach": [
                "Each video is scripted section by section against the AUA's teaching-video format, "
                "with every line of narration mapped to the specific footage, still or diagram it "
                "plays over.",
                "Anatomic and procedural diagrams were built from scratch rather than sourced, "
                "because the AUA submission requires clear rights to every element on screen.",
                "Filmed at 1080p and cut to sit under the AUA's eight-minute limit — long enough to "
                "show the judgment, short enough that a trainee will actually watch it.",
                "Each submission is a package: the video, a written abstract, and a signed "
                "non-exclusive license.",
            ],
            "sections": [
                {"id": "snm", "title": "Sacral neuromodulation placement", "nav": "SNM video",
                 "intro": "Runtime 7:58 · submitted 31 August 2026",
                 "blocks": [
                     {"prose": "Percutaneous placement of a peripheral nerve evaluation (PNE) lead for "
                               "sacral neuromodulation, using the Medtronic InterStim system in a "
                               "patient with refractory overactive bladder."},
                     {"h3": "What the video walks through"},
                     {"bullets": [
                         "Patient positioning",
                         "Fluoroscopic localization of the S3 foramen",
                         "Needle and lead placement guided by motor and sensory response",
                         "Securing the lead and connecting an external trial stimulator",
                     ]},
                     {"callout": "Sacral neuromodulation is a reversible, office-based option for "
                                 "patients who have failed conservative and pharmacologic therapy, and "
                                 "a successful trial predicts response to permanent implantation. The "
                                 "video is built around the anatomic landmarks and the troubleshooting "
                                 "points a trainee actually needs."},
                 ]},
                {"id": "pessary", "title": "Vaginal pessaries: types and fitting", "nav": "Pessary video",
                 "intro": "Runtime 7:09 · submitted 31 August 2026",
                 "blocks": [
                     {"prose": "Pessaries are a safe, effective, first-line, non-surgical option for "
                               "pelvic organ prolapse and stress incontinence — and many trainees never "
                               "see a fitting performed. That gap is the reason this video exists."},
                     {"h3": "What the video walks through"},
                     {"bullets": [
                         "The three pessary families — support, space-filling, and incontinence — and "
                         "the six most commonly used types",
                         "A live fitting encounter: positioning, antiseptic prep, and trial of two "
                         "device sizes",
                         "Anatomic predictors of a harder fit: enlarged genital hiatus, "
                         "posterior-predominant prolapse, short vaginal length, advanced-stage prolapse",
                         "Follow-up, self-management, and complication management for safe long-term use",
                     ]},
                 ]},
            ],
            "videos": [
                {"title": "Sacral neuromodulation placement",
                 "caption": "7:58 · submitted to the AUA Core Curriculum, 31 August 2026. The cut will "
                            "be posted here or linked to the AUA's release once a decision is made."},
                {"title": "Vaginal pessaries: types and fitting",
                 "caption": "7:09 · submitted to the AUA Core Curriculum, 31 August 2026. The cut will "
                            "be posted here or linked to the AUA's release once a decision is made."},
            ],
            "materials": [
                {"label": "Watch: sacral neuromodulation placement (passphrase)",
                 "url": "/watch/aua-snm-video/"},
                {"label": "Watch: vaginal pessaries, types and fitting (passphrase)",
                 "url": "/watch/aua-pessary-video/"},
            ],
            "next": "Awaiting the AUA's decision on both submissions. The license is non-exclusive, so "
                    "the cuts can be linked here regardless of the outcome.",
            "sidefoot": "Henry M. Blair · Luke Jenusaitis, MD · Allison Polland, MD<br>"
                        "Department of Urology, Maimonides Medical Center<br>Submitted Aug 31, 2026",
        },
    },

    {
        "slug": "maude-sealing-devices", "tab": "MAUDE Device Safety", "group": "current",
        "title": "Adverse events of two vessel-sealing devices in robotic urologic surgery",
        "kicker": "FDA MAUDE database analysis · Maimonides Medical Center · MSRE, summer 2024",
        "status": "Presented — Society of Urologic Robotic Surgeons Focal Therapy Conference, 2024",
        "summary": "In March 2022 the FDA warned that two widely used robotic vessel-sealing devices could "
                   "fail to seal when too much tissue sits in the jaws. This study went to the FDA's own "
                   "adverse-event database to ask what actually gets reported about them, and whether the "
                   "two devices fail differently.",
        "stats": [("67", "urologic adverse-event reports reviewed"),
                  ("p = 0.025", "severity difference between devices"),
                  ("22% / 19%", "sealing / cutting issues, SynchroSeal")],
        "tags": ["Robotic surgery", "Device safety", "MAUDE", "FDA", "Adverse events"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair", "Christopher Edwards", "Ariel Schulman, MD", "Jacob Khurgin, MD"],
            "lede": "Robotic vessel sealers cut and seal blood vessels in nearly every major urologic "
                    "operation. On 3 March 2022 the FDA issued a field safety notice about two of them — "
                    "SynchroSeal and Vessel Sealer Extend — warning that seals could fail when excessive "
                    "tissue is caught in the jaws. A safety notice says a failure mode is possible; the "
                    "FDA's adverse-event database says what has actually been reported.",
            "question": "What adverse events are reported for the SynchroSeal and Vessel Sealer Extend in "
                        "urologic surgery, do the two devices differ in the severity of what is reported, "
                        "and do the reports match the failure mode the FDA warned about?",
            "approach": [
                "The MAUDE database — the FDA's repository of mandatory manufacturer reports and voluntary "
                "reports from clinicians and patients — was queried for both devices across prostatectomy, "
                "nephrectomy, cystectomy, lymphadenectomy, nephroureterectomy and pyeloplasty.",
                "Every report was read and classified twice: by <b>severity</b>, and by whether the event "
                "was actually <b>related to device use</b> — the second axis matters because a device that "
                "attracts more unrelated reports looks worse than it is.",
                "Python scripts handled the classification and grouping of event descriptions into "
                "comparable categories.",
                "Chi-square analysis compared severity profiles between devices, then was repeated after "
                "excluding unrelated events — the comparison that answers the clinical question.",
                "37 SynchroSeal and 30 Vessel Sealer Extend urologic reports met criteria.",
            ],
            "findings": [
                "SynchroSeal drew more reports overall, but a higher share of them were unrelated to device "
                "use — the raw count is misleading on its own.",
                "After excluding unrelated events, SynchroSeal had significantly <b>fewer</b> severe and "
                "critical events than Vessel Sealer Extend (p = 0.025).",
                "The characteristic SynchroSeal failures were dislodged components, jaw-cover tears and "
                "thermal damage.",
                "Sealing issues appeared in 22% and cutting issues in 19% of urologic events — matching the "
                "failure mode the FDA's notice described, which is the finding that ties the database back "
                "to the warning.",
            ],
            "findings_note": "<b>Why the two-axis classification mattered.</b> Ranked by raw report count, "
                             "one device looks worse. Ranked by severity of events actually attributable to "
                             "the device, the ordering reverses. Reporting volume is not a safety signal.",
            "status_detail": "Conducted through the Medical Student Research Experience at Maimonides in "
                             "summer 2024 and presented at the Society of Urologic Robotic Surgeons Focal "
                             "Therapy Conference, 2024, and at regional surgical meetings.",
            "materials": [{"label": "Conference poster (PDF)", "url": "/downloads/2024-maude-msre-poster.pdf"}],
            "next": "The queries were restricted to urologic reports for time. Extending to all surgical "
                    "specialties would add the statistical power this analysis lacks and test whether the "
                    "severity difference holds outside urology.",
            "sidefoot": "Henry M. Blair · Ariel Schulman, MD · Jacob Khurgin, MD<br>MSRE · Maimonides Medical Center · 2024",
        },
    },

    {
        "slug": "this-site", "tab": None, "group": "other",
        "title": "This site",
        "kicker": "Static site generator \u00b7 Python \u00b7 henryblair.online",
        "status": "Live \u00b7 rebuilt on every change",
        "summary": "A research portfolio that reads its own numbers. Every statistic on every "
                   "project page is addressed by name in a Google Sheet and re-read in the "
                   "browser, so a page cannot drift from the workbook behind it. About seven "
                   "thousand lines of Python, no framework, no database, no CMS.",
        "stats": [("7,143", "lines of Python"), ("69", "pages built"),
                  ("11", "live workbooks"), ("26", "passphrase-gated files")],
        "tags": ["Static site generation", "Python", "Reproducibility",
                 "Google Sheets API", "Client-side encryption"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair"],
            "lede": "Most academic websites are a CV with pictures. The problem with that is "
                    "drift: the moment a number is typed into a page it stops being the number "
                    "in the analysis. This one was built so that cannot happen \u2014 the page "
                    "asks the workbook, at build time and again in the reader\u2019s browser.",
            "status_detail": "Live at henryblair.online, rebuilt by one command and published "
                             "from a public repository.",
            "sections": [
                {"id": "idea", "title": "The idea", "nav": "The idea", "blocks": [
                    {"prose":
                        "A project page carries perhaps fifty numbers \u2014 cohort sizes, "
                        "rates, risk ratios, confidence intervals. Every one of them exists "
                        "already, in a cell of the workbook where the analysis was done. "
                        "Copying them into HTML creates a second copy that is correct exactly "
                        "once, on the day it is pasted."},
                    {"prose":
                        "So no number on this site is typed. Each is written as a span that "
                        "names the row it comes from. At build time the generator fetches the "
                        "sheet and fills them in; when the page loads, a small script fetches "
                        "the same sheet again and overwrites what it finds. The page is right "
                        "before any JavaScript runs, and right again a minute after the "
                        "spreadsheet changes."},
                    {"callout":
                        "Eleven workbooks feed the site this way, across ADT, vaginal estrogen, "
                        "PVR, deprivation, the urogynaecology survey and six NSQIP studies. "
                        "Two cohort-derivation diagrams are drawn as SVG from the same source, "
                        "so even the figures move when the data does."},
                ]},
                {"id": "parts", "title": "How it is put together", "nav": "The parts",
                 "blocks": [
                    {"bullets": [
                        "<b>One config, one generator.</b> Every project is a dictionary in "
                        "<code>projects.py</code>; <code>build_site.py</code> turns the lot into "
                        "pages. 2,746 lines of config, 7,143 of Python in all, no framework.",
                        "<b>Live numbers.</b> <code>sheet_live.py</code> reads any workbook in "
                        "the shared layout and generates the browser-side refresher for it, so "
                        "the build and the page cannot disagree about what a number means.",
                        "<b>Encrypted downloads.</b> Unpublished manuscripts and abstracts sit "
                        "behind a passphrase \u2014 PBKDF2-SHA256 at 250,000 iterations, then "
                        "AES-256-CBC, decrypted in the browser. 26 gated files; the server "
                        "never holds a key.",
                        "<b>Figures from the data.</b> Generators read the live sheet and write "
                        "to each project\u2019s own folder, on one shared palette.",
                        "<b>No database, no CMS, no build server.</b> Static files on GitHub "
                        "Pages. The whole site is a folder.",
                    ]},
                ]},
                {"id": "why", "title": "Why it is built this way", "nav": "Why",
                 "blocks": [
                    {"prose":
                        "The honest reason is that I kept finding stale numbers. A figure would "
                        "be regenerated, a workbook corrected after a reviewer\u2019s comment, "
                        "and the page would quietly keep the old value. Making the page ask the "
                        "workbook every time is the only version of this that stays true "
                        "without discipline."},
                    {"prose":
                        "The second reason is that a reader should be able to check. Every page "
                        "says which workbook and which sheet a number came from, and the "
                        "derivation diagrams name the query behind each cohort. That is a "
                        "weaker claim than reproducibility, but it is a real one, and most "
                        "sites of this kind do not make it."},
                ]},
            ],
            "next": "A drift check that fails the build when a page\u2019s baked value and its "
                    "workbook disagree by more than rounding \u2014 so a stale number stops "
                    "being a thing a reader might notice first.",
            "sidefoot": "Henry M. Blair<br>henryblair.online",
            "footnote": "Counted at the last build.",
        },
    },

    {
        "slug": "nsqip-pipeline", "group": "other",
        "title": "A pipeline that turns the NSQIP files into a finished analysis",
        "kicker": "Research tooling \u00b7 ACS NSQIP Participant Use Files",
        "status": "In use \u2014 every NSQIP analysis on this site was built with it",
        "summary": "The ACS NSQIP public files are thirteen years of fixed-width text whose columns appear, "
                   "vanish and change name between years. This is the toolchain I wrote to go from no "
                   "research question at all to a cohort, a live workbook, publication figures and a "
                   "written guide \u2014 about eight thousand lines of Python that write sixteen thousand more of HTML, run by double-clicking one file.",
        "stats": [("8,258", "lines of Python"), ("16,280", "lines of HTML it writes"),
                  ("396", "columns mapped across years"),
                  ("13", "PUF years, 2012\u20132024"), ("14", "statistics as live formulas")],
        "tags": ["NSQIP", "Research tooling", "Reproducibility", "Python", "Health services research"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair"],
            "lede": "Most of the work in a database study happens before the analysis even starts: "
                    "figuring out what you want to ask, whether the data can actually answer it, and "
                    "inevitably redoing things when you realize you didn\u2019t account for something or "
                    "the data isn\u2019t equipped to do something. I built this pipeline to take care of "
                    "that stuff to make answering clinical research questions streamlined, intuitive, "
                    "and easy.",
            "status_detail": "In active use. Every NSQIP analysis on this site \u2014 bleeding after TURP, "
                             "PVP and HoLEP; open versus robotic simple prostatectomy; prostatectomy in "
                             "the elderly and frail; same-day discharge after robotic prostatectomy; "
                             "opioids at discharge; sacrocolpopexy versus sacrospinous fixation \u2014 was "
                             "produced by this pipeline.",
            "question": "Can the distance between a half-formed research question and a defensible, "
                        "reproducible analysis be made short enough that the question is the hard part again?",
            "approach": [
                "<b>Ask first, extract second.</b> A question builder walks from \u201cno idea yet\u201d to one "
                "specific, feasible question, checked against what the data actually contains, before a "
                "single patient row is read.",
                "<b>A catalog with no patients in it.</b> Every primary CPT code in every year is counted "
                "up front, so feasibility is judged from counts alone.",
                "<b>One map across twelve years.</b> 397 columns are tracked year by year, which is what "
                "makes a 2012\u20132023 cohort possible at all \u2014 the files do not agree with each other "
                "about what they contain.",
                "<b>Statistics that stay live.</b> Rather than pasting numbers, each workbook carries "
                "fourteen custom spreadsheet functions. Change the cohort and every result recalculates "
                "in place.",
                "<b>Figures and a guide, built with it.</b> Each project ends with 300 dpi greyscale "
                "figures and an HTML guide explaining how to read its own workbook.",
                "<b>Rebuild without fear.</b> One command brings every project up to the current pipeline, "
                "backing up first and restoring on failure.",
            ],
            "action": {"href": "https://nsqip.henryblair.online/",
                       "label": "Open the builder"},
            "sections": [
                {"id": "live", "title": "Run it in your browser", "nav": "Use the builder",
                 "intro": "The question builder is reachable at "
                          "<a href=\"https://nsqip.henryblair.online\">nsqip.henryblair.online</a>. "
                          "It is the same program described below, running where the data already sits \u2014 "
                          "so a collaborator needs no Participant Use Files, no add-on files and no "
                          "installation, only a browser.",
                 "blocks": [
                     {"callout": "<b>Access is granted, not requested through a form.</b> The address is "
                                 "behind a login: you enter your email, a one-time code arrives, and you "
                                 "are in only if that address is on the approved list. I add an address "
                                 "after someone shows me they hold the employment and the approvals that "
                                 "the ACS NSQIP Data Use Agreement requires, because a finished build "
                                 "hands its user patient-level rows. There is no public sign-up, and "
                                 "there will not be one."},
                     {"prose": "The data never leave the machine they are licensed to. No copy of the "
                               "Participant Use Files is made anywhere, and nothing is uploaded: the "
                               "browser is a window onto a program running beside the files, not a "
                               "service holding them. The builder is single-user by design \u2014 one "
                               "study at a time \u2014 and it is only up while the machine is awake, so "
                               "a 502 means the engine is off rather than that something broke."},
                     {"bullets": [
                        "<b>What you get.</b> The same twenty-one questions, the same live workbook with "
                        "statistics written as spreadsheet formulas, the same publication figures, "
                        "methods deck and written guide.",
                        "<b>What you need.</b> An email address I have approved, and a browser. Nothing else.",
                        "<b>What it costs you.</b> Nothing, and no account to create \u2014 the one-time "
                        "code is the whole sign-in.",
                     ]},
                 ]},
                {"id": "parts", "title": "What it is made of", "nav": "The parts",
                 "intro": "Nineteen Python modules, plus 247 lines of zsh that install the kit and "
                          "put a double-clickable launcher in the project folder.",
                 "blocks": [
                     {"table": {"head": ["Component", "Lines", "What it does"],
                                "rows": [
                        ["Question builder", "555", "From no idea to one specific, feasible question"],
                        ["Suggestion library", "622", "Procedure and diagnosis presets, variables, outcomes, "
                                                     "analyses; CPT short descriptors spelled back out"],
                        ["Catalog", "102", "Counts every primary CPT code in every year \u2014 no patient rows"],
                        ["Cohort extractor", "805", "Builds every requested cohort from the raw fixed-width "
                                                    "files, one pass per year"],
                        ["Pipeline", "1,681", "The run itself, end to end"],
                        ["Workbook writers", "1,741", "The analysis workbook, its sheets, and the named "
                                                      "functions pre-installed into it"],
                        ["Statistics and figures", "627", "The statistics mirror and the 300 dpi figures"],
                        ["Study designs", "365", "Multi-arm comparisons and gradients; single-cohort studies "
                                                 "where the outcome is the question"],
                        ["Guides and slides", "932", "A written guide and a methods deck per project, plus "
                                                     "guides for the pre-pipeline projects"],
                        ["Interfaces", "725", "The same questions, in a terminal or by clicking in Chrome"],
                        ["Maintenance", "275", "Rebuild everything; restyle an existing sheet in place"],
                     ]}},
                 ]},
                {"id": "run", "title": "How a project runs", "nav": "A run",
                 "intro": "One command, and the questions do the rest. Nothing is read from the patient "
                          "files until the question is settled.",
                 "blocks": [
                     {"bullets": [
                        "<b>Ask.</b> The builder reads the catalog\u2019s case and event counts and narrows "
                        "a vague idea to one question, with the numbers that say whether it is answerable.",
                        "<b>Extract.</b> Each yearly file is read once in chunks and every requested project "
                        "takes its rows from the same pass. The originals are never modified.",
                        "<b>Build.</b> A workbook is written in which every cell outside the data sheet is a "
                        "formula reading named ranges \u2014 so the Settings sheet, not a rerun, changes the "
                        "cohort.",
                        "<b>Draw.</b> Figures come out at 300 dpi, greyscale, one message each, with the "
                        "numbers printed beside the marks.",
                        "<b>Explain.</b> Each project ends with an HTML guide to its own workbook and a "
                        "methods deck written for that project\u2019s codes, exclusions and analyses.",
                     ]},
                     {"callout": "The question stage runs either in a terminal or in the browser. The browser "
                                 "front end is a server bound to 127.0.0.1 on that machine only; nothing "
                                 "leaves the Mac."},
                 ]},
                {"id": "repro", "title": "Answers are the artefact", "nav": "Reproducibility",
                 "intro": "Every answer given to the builder is written to the project as it is given, which "
                          "makes the run repeatable without the person who ran it.",
                 "blocks": [
{"bullets": [
                        "A saved answer file rebuilds the whole project with no questions asked.",
                        "Re-asking the questions starts from the previous answers, so an amendment is an "
                        "edit rather than a retype.",
                        "A replay walks today\u2019s questions using an old project\u2019s answers into a "
                        "<i>copy</i>, so a pipeline change can be inspected against the original before "
                        "anything replaces it.",
                        "One command rebuilds every project to the current pipeline, backing up first and "
                        "restoring on failure; published Google Sheets are left alone unless asked.",
                     ]},
                 ]},
                {"id": "produces", "title": "What a project looks like when it is done",
                 "nav": "What it produces",
                 "intro": "Every study built this way ships the same four things: a workbook "
                             "where each number is a formula, a figure set drawn from that "
                             "workbook, a methodology deck that explains the design to someone "
                             "who has never used NSQIP, and a Start Here guide. Nothing below "
                             "was hand-assembled \u2014 the pipeline wrote all of it.",
                 "blocks": [
                        {"h3": "The workbook is the source of truth"},
                        {"prose": "Ten tabs of one finished workbook. Every cell in an outcomes table results from my \u201cFLAGGING()\u201d formula which takes four numbers \u2014 two numerators and two denominators \u2014 and then computes Wilson intervals, a Katz risk ratio, a Woolf odds ratio and a Wald risk difference, Cohen\u2019s h, chi-squared test, z score, and p value. All the columns which spill rightward come from that formula. If you change a cohort\u2019s definition on the Settings sheet, every value computed in this formula will change with it."},
                        {"gallery": {"label": "Tabs of the HoLEP against TURP workbook",
                                     "caption": "<b>The workbook.</b> Opened in Google Sheets, where the named functions come across with the file. Nothing here was typed in by hand: the yellow cells on Settings are the only inputs.",
                                     "items": [
                                         {"src": "holep-wb-01-readme.jpg", "caption": "README \u2014 how the workbook works, and what every tab holds"},
                                         {"src": "holep-wb-02-settings.jpg", "caption": "Settings \u2014 the yellow cells are the only inputs"},
                                         {"src": "holep-wb-03-outcomes.jpg", "caption": "Outcomes \u2014 the main result, with the FLAGGING call in the formula bar"},
                                         {"src": "holep-wb-04-table1.jpg", "caption": "Table 1 \u2014 baseline characteristics, one FLAGGING row each"},
                                         {"src": "holep-wb-05-sentences.jpg", "caption": "Sentences \u2014 written from the results, several wordings per finding"},
                                         {"src": "holep-wb-06-ps-diagnostics.jpg", "caption": "PS_Diagnostics \u2014 overlap, weights and effective sample size"},
                                         {"src": "holep-wb-07-figs.jpg", "caption": "Figs \u2014 the live cells each figure is drawn from, figure beside them"},
                                         {"src": "holep-wb-08-data-master.jpg", "caption": "Data_Master \u2014 one row per patient, with every exclusion flag"},
                                         {"src": "holep-wb-09-methodology.jpg", "caption": "Methodology \u2014 the written methods for this project"},
                                         {"src": "holep-wb-10-methodology-citations.jpg", "caption": "Methodology, continued \u2014 the equations, and their citations"},
                                     ]}},
                        {"h3": "Figures are drawn from it, not typed into it"},
                        {"prose": "One study, every figure it produced. These are the twenty-two the pipeline drew for HoLEP against TURP \u2014 nobody asked for them one at a time, and nobody edited them afterwards. Click any of them to see it full size."},
                        {"gallery": {"label": "Figures from the HoLEP against TURP study",
                                     "caption": "<b>Figures.</b> All twenty-two, drawn by <em>pipe_figs.py</em> from the workbook and never typed into it. ACS NSQIP 2012\u20132024; 9,913 HoLEP against 82,020 TURP.",
                                     "items": [
                                         {"src": "holep-fig-01-forest.jpg", "caption": "Thirty-day outcomes, HoLEP against TURP"},
                                         {"src": "holep-fig-02-rates.jpg", "caption": "Outcome rates side by side"},
                                         {"src": "holep-fig-03-trends.jpg", "caption": "Rates by year"},
                                         {"src": "holep-fig-04-subgroups.jpg", "caption": "The primary outcome within each subgroup"},
                                         {"src": "holep-fig-05-flow.jpg", "caption": "The cohort funnel"},
                                         {"src": "holep-fig-06-risk-differences.jpg", "caption": "Risk differences with their intervals"},
                                         {"src": "holep-fig-07-love-plot.jpg", "caption": "Covariate balance before and after weighting"},
                                         {"src": "holep-fig-08-propensity.jpg", "caption": "The propensity-score distribution"},
                                         {"src": "holep-fig-09-observed-expected.jpg", "caption": "Observed against NSQIP-expected"},
                                         {"src": "holep-fig-10-yearly-rr.jpg", "caption": "The comparison repeated in every year"},
                                         {"src": "holep-fig-11-sensitivity.jpg", "caption": "The comparison under each alternative cohort"},
                                         {"src": "holep-fig-12-age-bands.jpg", "caption": "Outcomes within ten-year age bands"},
                                         {"src": "holep-fig-13-frailty-asa.jpg", "caption": "Outcomes by mFI-5 frailty and ASA class"},
                                         {"src": "holep-fig-14-predictors.jpg", "caption": "Who is at risk, with and without each characteristic"},
                                         {"src": "holep-fig-15-utilization.jpg", "caption": "Share of each group carrying each characteristic"},
                                         {"src": "holep-fig-16-length-of-stay.jpg", "caption": "Postoperative length of stay"},
                                         {"src": "holep-fig-17-readmission-by-day.jpg", "caption": "Cumulative readmission by postoperative day"},
                                         {"src": "holep-fig-18-reasons.jpg", "caption": "Readmission reasons and return-to-theatre procedures"},
                                         {"src": "holep-fig-19-after-discharge.jpg", "caption": "The share of each complication recorded after discharge"},
                                         {"src": "holep-fig-20-adjusted-odds.jpg", "caption": "Adjusted odds for every outcome"},
                                         {"src": "holep-fig-21-predictors-by-group.jpg", "caption": "Predictors, group by group"},
                                         {"src": "holep-fig-22-all-outcomes.jpg", "caption": "Every outcome at once (supplementary)"},
                                     ]}},
                        {"h3": "A deck that explains the method"},
                        {"prose": "The deck is generated with the project, so it cannot drift from it. It carries the cohort funnel, the covariate list, the outcome definitions and the equations behind every interval \u2014 which is what a co-author or a reviewer actually asks for. All twenty-five pages of one study\u2019s deck:"},
                        {"gallery": {"label": "Every page of the methods deck",
                                     "caption": "<b>The methods deck.</b> Twenty-five pages, written from the same answers that built the workbook, so the method described is the method run.",
                                     "items": [
                                         {"src": "holep-deck-01.jpg", "caption": "30-day outcomes: the question the deck answers"},
                                         {"src": "holep-deck-02.jpg", "caption": "Study overview"},
                                         {"src": "holep-deck-03.jpg", "caption": "Data source: ACS NSQIP"},
                                         {"src": "holep-deck-04.jpg", "caption": "Cohort construction"},
                                         {"src": "holep-deck-05.jpg", "caption": "Cohort funnel"},
                                         {"src": "holep-deck-06.jpg", "caption": "Exclusions"},
                                         {"src": "holep-deck-07.jpg", "caption": "How the groups are compared"},
                                         {"src": "holep-deck-08.jpg", "caption": "Baseline characteristics (Table 1)"},
                                         {"src": "holep-deck-09.jpg", "caption": "Geriatric variables (2021 onward)"},
                                         {"src": "holep-deck-10.jpg", "caption": "Outcomes within 30 days of surgery"},
                                         {"src": "holep-deck-11.jpg", "caption": "Two primary outcomes"},
                                         {"src": "holep-deck-12.jpg", "caption": "Textbook outcome"},
                                         {"src": "holep-deck-13.jpg", "caption": "Acute kidney injury, graded (2022 onward)"},
                                         {"src": "holep-deck-14.jpg", "caption": "Statistical methods"},
                                         {"src": "holep-deck-15.jpg", "caption": "Crude comparison"},
                                         {"src": "holep-deck-16.jpg", "caption": "Equations: risk ratio and risk difference"},
                                         {"src": "holep-deck-17.jpg", "caption": "Equations: tests and confidence intervals"},
                                         {"src": "holep-deck-18.jpg", "caption": "Adjustment: propensity score with overlap weights"},
                                         {"src": "holep-deck-19.jpg", "caption": "Sensitivity analyses"},
                                         {"src": "holep-deck-20.jpg", "caption": "E-values and numbers needed to treat"},
                                         {"src": "holep-deck-21.jpg", "caption": "Trends over time"},
                                         {"src": "holep-deck-22.jpg", "caption": "Subgroup analyses"},
                                         {"src": "holep-deck-23.jpg", "caption": "Observed against expected outcomes"},
                                         {"src": "holep-deck-24.jpg", "caption": "Missing data, software and reproducibility"},
                                         {"src": "holep-deck-25.jpg", "caption": "Summary"},
                                     ]}},
                        {"h3": "And a guide for whoever picks it up next"},
                        {"prose": "Thirteen sections written for someone who has never opened ACS NSQIP: what the project is, what is in the folder, every tab explained, how to change the analysis, and how to get from the sentences to an abstract."},
                        {"gallery": {"label": "Every section of the Start Here guide",
                                     "caption": "<b>Start Here.</b> The whole guide, section by section, as it ships beside the workbook.",
                                     "items": [
                                         {"src": "holep-guide-01.jpg", "caption": "Start Here — the title page"},
                                         {"src": "holep-guide-02.jpg", "caption": "1. What this project is"},
                                         {"src": "holep-guide-03.jpg", "caption": "2. What is in the project folder"},
                                         {"src": "holep-guide-04.jpg", "caption": "3. Opening the workbook in Google Sheets"},
                                         {"src": "holep-guide-05.jpg", "caption": "4. Every tab, explained"},
                                         {"src": "holep-guide-06.jpg", "caption": "5. How FLAGGING carries the workbook"},
                                         {"src": "holep-guide-07.jpg", "caption": "6. The main findings"},
                                         {"src": "holep-guide-08.jpg", "caption": "7. The figures"},
                                         {"src": "holep-guide-09.jpg", "caption": "8. Changing the analysis"},
                                         {"src": "holep-guide-10.jpg", "caption": "9. From sentences to an abstract"},
                                         {"src": "holep-guide-11.jpg", "caption": "10. Rebuilding and editing in Terminal"},
                                         {"src": "holep-guide-12.jpg", "caption": "11. Your answers"},
                                         {"src": "holep-guide-13.jpg", "caption": "12. Glossary"},
                                         {"src": "holep-guide-14.jpg", "caption": "13. Questions and troubleshooting"},
                                         {"src": "holep-guide-15.jpg", "caption": "Opening the outputs"},
                                     ]}},
                 ],
                },
                {"id": "stats", "title": "Statistics as spreadsheet formulas", "nav": "The statistics",
                 "intro": "A workbook of pasted results goes stale the moment the cohort changes. A "
                          "workbook of formulas cannot.",
                 "blocks": [
                     {"bullets": [
                        "Wilson score intervals for every proportion, rather than the normal "
                        "approximation that misbehaves at the small denominators subgroup analysis produces",
                        "Fisher\u2019s exact test, with chi-squared where that is appropriate",
                        "Katz confidence intervals for risk ratios",
                        "Propensity-matched comparison flags carrying the hazard ratio, its interval and "
                        "the proportional-hazards p",
                        "Formatting functions so counts, percentages, odds ratios and p-values read the "
                        "same way in every table",
                     ]},
                     {"callout": "Fourteen functions in total, installed into each workbook automatically "
                                 "\u2014 so a collaborator opening the sheet gets working statistics rather "
                                 "than a screenshot of mine."},
                 ]},
                {"id": "data", "title": "Data handling", "nav": "Data handling",
                 "blocks": [
                     {"prose": "The NSQIP Participant Use Files are governed by a data-use agreement. The "
                               "raw files, the derived cohorts and the workbook sheet holding "
                               "patient-level rows stay on approved machines and are never published, "
                               "shared or committed. Nothing on this page, and no figure anywhere on this "
                               "site, contains patient-level data."},
                 ]},
            ],
            "next": "Extending the same approach to the other national datasets these projects draw on, "
                    "so a question asked of one can be asked of another without rebuilding the machinery.",
            "sidefoot": "Henry M. Blair<br>Department of Urology, Maimonides Medical Center",
        },
    },
        {
        "slug": "trinetx-query-console", "tab": None, "group": "other",
        "title": "A command line interface for the TriNetX query browser",
        "kicker": "Research tooling \u00b7 TriNetX US Collaborative Network",
        "status": "In use \u2014 it maintains the workbooks behind the prostate cancer and "
                  "vaginal estrogen studies",
        "summary": "TriNetX is a browser. Every count is a card you click, every definition is a panel "
                   "you expand, and a study with eighty queries becomes eighty sessions of clicking that "
                   "nobody can reproduce. This drives that interface from the command line instead \u2014 "
                   "refreshing counts, dumping each query\u2019s full definition to text, and renaming in "
                   "bulk \u2014 so a cohort can be rebuilt by running a line rather than remembered.",
        "stats": [("4,007", "lines of zsh"), ("16", "command-line actions"),
                  ("2", "studies driven"), ("0", "counts typed by hand")],
        "tags": ["TriNetX", "Research tooling", "Reproducibility", "Selenium", "zsh"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair"],
            "lede": "A federated-network query tool gives you a browser and no API. The numbers it "
                    "returns are real, but the path to them lives in whoever did the clicking. The point "
                    "of this script is that the path becomes a file you can read, diff and run again.",
            "question": "If the analysis has to be defensible, can the query layer underneath it be made "
                        "reproducible when the vendor only offers a web interface?",
            "approach": [
                "<b>The study comes from the working directory.</b> Nothing is hardcoded \u2014 the script "
                "resolves which study it is operating on from where it was run, so the same command "
                "cannot quietly point at the wrong cohort.",
                "<b>Definitions are dumped, not transcribed.</b> Each query\u2019s full logic \u2014 every "
                "code, every date window, every include and exclude \u2014 is written to text, which is "
                "what makes a methods section checkable after the fact.",
                "<b>Already-dumped queries are skipped before the refresh,</b> so a second run costs "
                "nothing and no count is recomputed for the sake of it.",
                "<b>Bulk edits are a flag, not an afternoon.</b> Appending a suffix to every query name, "
                "or find-and-replacing inside the group titles, happens across the whole study at once, "
                "with a dry run that lists the changes before any of them are typed.",
                "<b>It drives a Chrome you already have open</b> over the DevTools protocol rather than "
                "launching its own, and deliberately does not steal focus \u2014 a long run leaves you "
                "working in whatever else you were doing.",
            ],
            "sections": [
                {"id": "why", "title": "Why the counts stopped being typed",
                 "nav": "The workbook link",
                 "intro": "The output of this tool is the input to everything downstream.",
                 "blocks": [
                     {"prose": "Each run writes a counts file and a folder of query definitions. Those "
                               "counts are what the master workbook reads, and the workbook is what the "
                               "cohort figure on this site reads \u2014 live, by query name. A number on "
                               "the prostate cancer page is therefore traceable back through the sheet, "
                               "through the dump, to the query definition that produced it, without any "
                               "step in that chain being a person retyping a figure."},
                 ]},
            ],
            "status_detail": "In active use on the prostate cancer and vaginal estrogen studies.",
            "next": "The same treatment for the parts still done by hand \u2014 chiefly turning a dumped "
                    "definition straight into the methods paragraph that describes it.",
            "sidefoot": "Henry M. Blair<br>Department of Urology, Maimonides Medical Center",
        },
    },
    {
        "slug": "deutsch-meistern", "tab": None, "group": "other",
        "title": "Deutsch dhe Shqip: German and Albanian, learned by speaking",
        "kicker": "alebani · personal project · language learning",
        "status": "Live on this site — two courses, runs in any browser",
        "summary": "alebani is a two-language course — German and Albanian, ten CEFR-shaped levels and "
                   "thirty units each — built as a single page with no server, no account and no build "
                   "step. It speaks each phrase, listens to you say it back, and colours every word by how "
                   "close you got. It is published here: henryblair.online/alebani.",
        "stats": [("2", "languages, 30 units each"), ("10", "levels, pre-A1 to C2"),
                  ("8", "exercise types"), ("676", "recorded Albanian clips")],
        "tags": ["Language learning", "Speech recognition", "German", "Albanian", "JavaScript"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair"],
            "lede": "Language apps are good at vocabulary and bad at the mouth. The drills that matter "
                    "most — hearing a sentence and producing it out loud — are the ones most "
                    "apps skip, because grading speech is harder than grading a tap. And the smaller the "
                    "language, the thinner the options: there is no serious Albanian course of this kind "
                    "at all.",
            "question": "Can the speaking half of language practice be built into something that runs "
                        "entirely in a browser, with no account and nothing sent anywhere — and can "
                        "the same engine carry a language the big apps do not teach?",
            "approach": [
                "<b>Two courses from one engine.</b> German and Albanian, ten levels each, roughly one "
                "per CEFR band, thirty units apiece; a unit is written once as data and the learner "
                "switches language from the header without losing either set of progress.",
                "<b>Eight exercise types generated from that one source</b> — flashcards, "
                "multiple choice, listening, fill-in-the-blank, matching, word order, dialogue and "
                "speaking — so adding a unit adds every drill at once.",
                "<b>It speaks and it listens.</b> Prompts are spoken aloud and speaking exercises are "
                "graded by the browser’s own speech recognition; Albanian, which browsers barely "
                "voice, ships with 676 pre-generated neural clips instead.",
                "<b>Pictures where they help, never where they give the answer.</b> Vocabulary can carry "
                "a small icon on flashcards and speaking cards, and it is deliberately withheld on graded "
                "questions.",
                "<b>Streaks, XP and badges,</b> because the hard problem in self-teaching is the "
                "fourteenth day, not the first.",
            ],
            "sections": [
                {"id": "open", "title": "It is live", "nav": "Open it",
                 "blocks": [
                     {"callout": "<b>Open it at <a href=\"/alebani/\">henryblair.online/alebani</a>.</b> "
                                 "It loads as plain files from this site and runs in your browser "
                                 "— nothing to install, nothing to sign in to, and no progress "
                                 "of yours stored anywhere but that browser."},
                 ]},
                {"id": "privacy", "title": "No accounts, and one very small server", "nav": "Where it runs",
                 "blocks": [
                     {"prose": "Profiles and progress are kept in the browser’s own storage. There is "
                               "no account to create, no password, and nothing is collected — the "
                               "course does not know who you are. The Progress tab exports a backup "
                               "file, and a transfer link carries a learner to another device by "
                               "packing the whole backup into a URL fragment, which browsers never "
                               "send to a server."},
                     {"prose": "Two people on four devices wanted more than that, so there is now one "
                               "very small server: a Cloudflare Worker of about 150 lines over a "
                               "key-value store, holding one document per learner name. It stores "
                               "progress and nothing else — no email, no password, no analytics "
                               "— and it is opt-in: the course works untouched with sync switched "
                               "off."},
                     {"prose": "Two things are worth saying plainly, because “no server” is "
                               "easy to overstate. Speech recognition in most browsers is a cloud "
                               "service: when you tap the mic, that clip goes to the browser vendor "
                               "to be transcribed. And where a browser has no voice for the language "
                               "and the app has no pre-recorded clip, it falls back to an online "
                               "text-to-speech URL. Everything the app itself keeps — profiles, "
                               "progress, word history — stays in the browser; the microphone and "
                               "the voices are the browser’s, on the browser’s own terms."},
                 ]},
            ],
            "sections_after": [
                {"id": "speech", "title": "Grading the half that is hard to grade", "nav": "Speaking",
                 "blocks": [
                     {"prose": "Tapping the right word out of four is easy to grade, so that is what "
                               "most apps drill. Hearing a sentence, holding it, and producing it aloud "
                               "is hard to grade, so it gets skipped — and it is the part that "
                               "decides whether you can hold a conversation. Every new word here is "
                               "shown, heard, and then said back by the learner before any quizzing "
                               "starts; speaking is front-loaded rather than saved for the end of a unit."},
                     {"prose": "Replies go through the browser’s speech recognition; what it heard "
                               "is compared to the target with a Levenshtein similarity score and aligned "
                               "word by word, so the feedback names the word that was off instead of "
                               "returning a single pass or fail."},
                     {"figure": {"src": "ab-05-speaking-colors.jpg",
                                 "alt": "Pronunciation feedback colouring each word by accuracy",
                                 "caption": "<b>Pronunciation feedback.</b> Each word you said is shaded "
                                            "by how close it was, with what the recogniser heard printed "
                                            "above and the legend beneath."}},
                     {"table": {
                         "head": ["Similarity to the target", "Shown as", "Reading"],
                         "rows": [["95–100%", "dark green", "Perfect"],
                                  ["85–95%", "light green", "Good"],
                                  ["65–85%", "yellow", "Fair"],
                                  ["50–65%", "orange", "Poor"],
                                  ["below 50%", "red", "Missed"]],
                         "note": "Browser speech recognition is imperfect, so the pass threshold is set "
                                 "generously and the per-word colours carry the detail. The point is to "
                                 "turn “try again” into something you can act on: you can see "
                                 "which word to fix."}},
                 ]},
                {"id": "twolangs", "title": "Two languages, one engine", "nav": "Two languages",
                 "blocks": [
                     {"prose": "German and Albanian are the same course twice: the same ten levels, the "
                               "same eight drills, the same progress model, each written once as data. "
                               "The header switches between them and each language keeps its own units, "
                               "streak-free word history and star ratings, so neither one overwrites the "
                               "other."},
                     {"figure": {"src": "ab-02-home-german.jpg",
                                 "alt": "The German course dashboard with level path, XP, streak and badges",
                                 "caption": "<b>German.</b> Up next, the level path, the daily goal, the "
                                            "week’s streak and the badge shelf. Shown with a seeded "
                                            "demo learner."}},
                     {"figure": {"src": "ab-03-home-albanian.jpg",
                                 "alt": "The same dashboard in the Albanian course, in the Albanian flag colours",
                                 "caption": "<b>Albanian.</b> The same learner, the same furniture, a "
                                            "separate course — the palette follows the flag so you "
                                            "always know which language you are in."}},
                     {"callout": "<b>Albanian is the reason the audio is pre-recorded.</b> Browsers ship "
                                 "good German voices and almost no Albanian ones, so every Albanian "
                                 "phrase was generated ahead of time as a neural-voice clip — 676 of "
                                 "them — and the app plays those first, falling back to a browser "
                                 "voice only when it has no clip."},
                 ]},
                {"id": "walkthrough", "title": "What a lesson looks like", "nav": "A lesson",
                 "blocks": [
                     {"prose": "Each unit is written once as data — words, phrases, grammar examples, "
                               "dialogue — and a small exercise engine turns that into all eight drill "
                               "types. Adding a unit adds every drill for it, which is what made sixty "
                               "units across two languages practical to write by hand."},
                     {"figure": {"src": "ab-04-new-word.jpg",
                                 "alt": "Flashcard with the taught word highlighted in German and English",
                                 "caption": "<b>A new word.</b> The word being taught is highlighted in "
                                            "both languages and the whole phrase is translated beneath, so "
                                            "a beginner is never left wondering what <em>wie</em> means."}},
                     {"figure": {"src": "ab-06-matching.jpg",
                                 "alt": "Matching exercise pairing German words with English",
                                 "caption": "<b>Matching.</b> One pair matched, one selected; tapping the "
                                            "left-hand word speaks it."}},
                     {"figure": {"src": "ab-07-word-order.jpg",
                                 "alt": "Word-order exercise built from shuffled chips",
                                 "caption": "<b>Word order.</b> The sentence is built from a shuffled word "
                                            "bank — the drill that teaches word order rather than "
                                            "vocabulary."}},
                     {"figure": {"src": "ab-08-fill-blank.jpg",
                                 "alt": "Fill-in-the-blank exercise with a word bank and the meaning shown",
                                 "caption": "<b>Fill in the blank.</b> The meaning stays on screen, so the "
                                            "drill tests the form rather than the memory of a translation."}},
                     {"figure": {"src": "ab-09-results.jpg",
                                 "alt": "Lesson results with stars, accuracy, XP, best combo and speaking reps",
                                 "caption": "<b>Results.</b> Stars, accuracy, XP earned, best combo and the "
                                            "speaking reps that lesson."}},
                 ]},
                {"id": "profiles", "title": "Profiles, streaks and getting to day fourteen", "nav": "Progress",
                 "blocks": [
                     {"figure": {"src": "ab-01-welcome.jpg",
                                 "alt": "Sign-in screen with a saved learner and an avatar picker",
                                 "caption": "<b>Sign-in.</b> Learners are local profiles with an avatar, "
                                            "not accounts — nothing is registered anywhere."}},
                     {"prose": "Profiles, XP, streaks and badges live in the browser’s local storage, "
                               "and an in-lesson autosave means a tab closed mid-lesson picks up where it "
                               "left off. The hard problem in teaching yourself a language is the "
                               "fourteenth day, not the first, so the game furniture is there to make "
                               "returning cheap."},
                 ]},
                {"id": "sync", "title": "Two people, four devices", "nav": "Sync",
                 "blocks": [
                     {"prose": "A browser keeps storage per origin and per device, so the obvious "
                               "second-device problem arrived the moment someone else wanted to learn "
                               "too: her phone and her laptop were two unrelated learners, and neither "
                               "could see the other. The answer is a Cloudflare Worker of about 150 "
                               "lines over a key-value store — one document per learner name, and "
                               "nothing else in it."},
                     {"callout": "<b>Every sync is a merge, never an overwrite.</b> The server keeps "
                                 "the better of each value rather than the newer one: the higher star "
                                 "rating and accuracy per unit, the higher right and wrong counts per "
                                 "word, the longer streak, the union of badges, the day-by-day XP "
                                 "history. Nothing a device knows is dropped, the order devices sync "
                                 "in stops mattering, and there is no conflict dialog to answer."},
                     {"prose": "That one property does most of the work. Because merging is "
                               "order-independent, a device that reads a slightly stale copy merges "
                               "onto it and pushes the union back, so the store’s eventual "
                               "consistency is harmless; and because push and pull are the same "
                               "request — send what you have, receive the union — there is no "
                               "ordering to get wrong. A device that is offline simply keeps its own "
                               "copy and tries again on the next save."},
                     {"prose": "The credential is the learner’s name and nothing else. For two "
                               "people learning Albanian that is the right trade: a PIN would be more "
                               "friction than the risk deserves. Every write keeps the previous "
                               "document for thirty days, which is the real safety net."},
                 ]},
                {"id": "reversals", "title": "Two decisions I reversed", "nav": "Reversals",
                 "blocks": [
                     {"callout": "<b>The hearts had to go.</b> I built a lives system, used it, and "
                                 "removed it. Losing lives punishes mistakes, and mistakes are how you "
                                 "learn a language — the mechanic was working against the thing the "
                                 "app is for."},
                     {"prose": "The other reversal was the alphabet. Read as bare letters, the synthesised "
                               "German was odd and taught nothing, so every letter became a full phrase "
                               "— <em>A wie Apfel</em> — printed with its English underneath. "
                               "The learner gets a word, not a sound."},
                 ]},
                {"id": "pitfalls", "title": "Problems I ran into", "nav": "Problems",
                 "blocks": [
                     {"bullets": [
                         "<b>The microphone permission kept re-prompting.</b> A browser treats a page "
                         "opened from a file as a new origin every time, so the grant never stuck. "
                         "Locally the fix was a small launcher that serves the folder on localhost; "
                         "publishing it here settles it for good, since the site is one https origin and "
                         "the permission is asked once.",
                         "<b>Browsers barely speak Albanian.</b> Rather than ship a course that sounds "
                         "wrong, every Albanian phrase is generated ahead of time with a neural voice and "
                         "looked up by a hash of its text, so re-running the generator only fills gaps.",
                         "<b>Unreadable text on the matching cards.</b> Buttons inherit a dark default "
                         "colour, which disappears on a dark theme. Explicit colours, and shorter English "
                         "labels, made the pairs readable.",
                         "<b>Buttons that behaved differently on hover.</b> Hover, focus and press were "
                         "defined per component and drifted apart; they are now one shared rule.",
                     ]},
                 ]},
                {"id": "learned", "title": "What I learned", "nav": "What I learned",
                 "blocks": [
                     {"prose": "Grading speech is the hard part, and it is also the reason to build the "
                               "thing: the drill nobody ships is the drill I wanted. Imperfect recognition "
                               "is workable if you are honest about it — a generous threshold and "
                               "per-word scores beat a harsh verdict from a model that mishears."},
                     {"prose": "The constraints helped. No server and no account forced simple, durable "
                               "choices, and a project with no build step is one I can still open in two "
                               "years — and one that publishes by being copied into a folder. "
                               "Building it in conversation with an AI assistant let me iterate on feel "
                               "— hover states, colours, pacing — in minutes, deciding each "
                               "change myself."},
                 ]},
            ],
            "materials": [{"label": "Open alebani →", "url": "/alebani/"}],
            "status_detail": "Live at henryblair.online/alebani, and in use by its author in both "
                             "languages.",
            "next": "Spacing the review of words you have already missed, rather than treating every "
                    "unit as equally due.",
            "sidefoot": "Henry M. Blair",
        },
    },
    {
        "slug": "dr-hank-med-ed-ai", "tab": None, "group": "other",
        "title": "Created a study assistant for medical students",
        "kicker": "Dr. Hank · medical education tooling · personal project",
        "status": "Working prototype",
        "summary": "A study assistant built on a language model that answers Step 1 questions in a fixed "
                   "high-yield structure and — the part that matters — points to the actual page in First "
                   "Aid, AMBOSS or Rx Bricks rather than reproducing it.",
        "tags": ["Medical education", "Language models", "Study tools", "Citations"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair"],
            "lede": "Students asking a language model a Step 1 question get a fluent answer with no way to "
                    "check it, and no path back to the resource they already pay for. The design goal here "
                    "was the opposite: answer in the structure students actually study in, and end every "
                    "answer at a citation they can open.",
            "question": "Can a language model be made genuinely useful for board study without becoming "
                        "either a plagiarism engine or a confident source of unverifiable claims?",
            "approach": [
                "Answers follow a fixed structure — a direct high-yield response, then, where relevant, a "
                "disease breakdown covering pathophysiology and clinical features.",
                "Every answer cites the relevant section of First Aid, AMBOSS or Rx Bricks and links out "
                "to it; content is pointed at rather than reproduced, which keeps the tool on the right "
                "side of both copyright and comprehension.",
                "Response length, format and detail are refined by A/B testing, with user preference on "
                "formatting sampled every ten to twenty interactions.",
            ],
            "status_detail": "Working prototype. Related work: I sit on the ScholarRx Student Advisory "
                             "Committee and assist its AI development team.",
            "next": "The intended direction is a tool that identifies where a student is weak and generates "
                    "against it — practice questions, spaced-repetition decks, case presentations and study "
                    "plans — rather than only answering what is asked.",
            "sidefoot": "Henry M. Blair<br>SUNY Downstate College of Medicine",
            "in_progress": True,
        },
    },

    # ============================================================ earlier work

    {
        "slug": "insula-autism-thesis", "tab": None, "group": "earlier",
        "title": "Altered functional connectivity of the anterior insula in attention networks of autistic individuals",
        "kicker": "Honors thesis · Neuroscience and Behavioral Biology, Emory University · 2023",
        "status": "Defended April 2023 · Emory ETD",
        "summary": "The anterior insula has been studied in autism for years with conflicting results. "
                   "Analyzing sex separately rather than adjusting it away, connectivity with the attention "
                   "networks moved in opposite directions in autistic girls and autistic boys.",
        "tags": ["Autism", "fMRI", "Functional connectivity", "Sex differences", "Anterior insula"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair", "Advisor: Opal Ousley, PhD",
                       "Committee: Gillian Hue, PhD · James Rilling, PhD"],
            "lede": "The anterior insula sits at the junction of the salience and ventral attention "
                    "networks — the machinery that decides what is worth attending to. It has been "
                    "implicated in autism for over a decade, with findings that contradict each other: "
                    "hyperconnectivity in some cohorts, hypoconnectivity in others. One explanation for "
                    "conflicting results is that a real effect is being averaged away.",
            "question": "Does anterior insula connectivity with the salience and ventral attention networks "
                        "differ in autism — and does it differ by sex, in a literature that has mostly "
                        "treated sex as a covariate?",
            "approach": [
                "ROI-to-ROI resting-state functional connectivity between the anterior insula and "
                "pre-specified regions of the salience and ventral attention networks.",
                "Males and females analyzed separately rather than pooled with sex as a covariate — the "
                "decision the whole thesis turns on.",
                "Standard preprocessing across all scans, with ROIs defined a priori and MNI coordinates "
                "reported.",
                "Connectivity matrices regressed against symptom instruments — SRS-2, SCQ and ADI-R — to "
                "test whether the differences carry behavioral meaning.",
            ],
            "findings": [
                "Connectivity differed significantly between autistic and non-autistic children, "
                "concentrated at the temporoparietal junction and supramarginal gyrus.",
                "The direction reversed by sex: <b>increased</b> connectivity in autistic females, "
                "<b>decreased</b> in autistic males — an effect that cancels toward null when the sexes "
                "are pooled.",
                "Preliminary regressions related resting-state connectivity in autistic females to symptom "
                "scores, suggesting connectivity may carry information about severity.",
            ],
            "findings_note": "<b>Why the conflicting literature may be conflicting.</b> If the effect runs "
                             "in opposite directions by sex, then cohorts differing in sex composition will "
                             "disagree — and averaging across sex will find less than either half contains.",
            "status_detail": "Bachelor of Science with Honors, Neuroscience and Behavioral Biology. "
                             "Defended April 2023; archived in the Emory Theses and Dissertations repository.",
            "materials": [
                {"label": "Read the thesis (PDF, 49 pp)", "url": "/downloads/2023-honors-thesis.pdf"},
                {"label": "Emory ETD record", "url": "https://etd.library.emory.edu/concern/etds/ms35tb215"},
            ],
            "next": "The sex-stratified result argues for replication in a larger cohort with enough "
                    "autistic girls to power the female analysis on its own — the sample constraint that "
                    "has shaped this literature from the start.",
            "sidefoot": "Henry M. Blair · Emory University<br>Advisor: Opal Ousley, PhD<br>Defended April 2023",
        },
    },

    {
        "slug": "varvel-ep2-status-epilepticus", "tab": None, "group": "earlier",
        "title": "Peripheral myeloid EP2 activation after status epilepticus",
        "kicker": "Varvel lab · Pharmacology and Chemical Biology, Emory University School of Medicine",
        "status": "Lab work · published as Varvel et al., J Neurosci 2021",
        "summary": "After status epilepticus a multi-part inflammatory response follows, driven partly by "
                   "COX-2 signalling through the EP2 receptor. This work isolated the contribution of "
                   "peripheral myeloid cells — the immune cells that arrive from outside the brain.",
        "tags": ["Epilepsy", "Neuroinflammation", "Status epilepticus", "Myeloid cells", "EP2"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Nicholas H. Varvel, PhD (principal investigator)", "Raymond Dingledine, PhD"],
            "lede": "Status epilepticus is followed by inflammation that does not simply accompany the "
                    "injury but contributes to it. The question this line of work asks is which cells are "
                    "responsible — brain-resident microglia, or myeloid cells recruited from the "
                    "periphery — because only one of those is reachable by a drug that does not cross "
                    "into the brain.",
            "question": "How much of the damaging inflammatory response after status epilepticus is driven "
                        "by EP2 activation on peripheral myeloid cells rather than on brain-resident cells?",
            "approach": [
                "Mouse models of status epilepticus with genetic and pharmacologic manipulation of EP2 "
                "signalling.",
                "Gene expression and PCR-based readouts of the inflammatory response.",
                "Separation of peripheral myeloid contribution from brain-resident microglial contribution.",
            ],
            "status_detail": "Work in Dr. Nicholas Varvel's laboratory at Emory. Published as Varvel NH, "
                             "Espinosa-Garcia C, Hunter-Chang S, et al., <i>Journal of Neuroscience</i> "
                             "2021;41(5):1105–1117.",
            "about": [
                      "I am not an author on the published paper; this page describes the laboratory "
                      "project I worked on, with the publication cited as its outcome."],
            "materials": [{"label": "Varvel et al., J Neurosci 2021 (DOI)",
                           "url": "https://doi.org/10.1523/JNEUROSCI.2040-20.2020"}],
            "sidefoot": "Varvel lab · Emory University School of Medicine",
            "in_progress": True,
        },
    },

    {
        "slug": "varvel-monocyte-engraftment", "tab": None, "group": "earlier",
        "title": "Brain-engrafted monocytes after microglia ablation",
        "kicker": "Varvel lab · Pharmacology and Chemical Biology, Emory University School of Medicine",
        "status": "Lab work · methods published in Methods Mol Biol 2019",
        "summary": "When brain-resident microglia are ablated, monocytes from the periphery move in and "
                   "take up residence. Whether those engrafted cells behave like the microglia they "
                   "replaced is the question the method was built to answer.",
        "tags": ["Neuroimmunology", "Microglia", "Monocytes", "Methods"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Nicholas H. Varvel, PhD (principal investigator)"],
            "lede": "Microglia can be depleted and the brain repopulated by monocytes recruited from the "
                    "blood. Those newcomers look like microglia and sit where microglia sat — but "
                    "functional equivalence is an assumption, not an observation, and it matters for every "
                    "therapy that proposes replacing brain immune cells.",
            "question": "Do peripherally derived monocytes that engraft in the brain after microglial "
                        "ablation function like the microglia they replace?",
            "approach": [
                "Microglial ablation in mouse models followed by engraftment of peripherally derived "
                "monocytes.",
                "Functional characterization of the engrafted population against resident microglia.",
            ],
            "status_detail": "Work in Dr. Nicholas Varvel's laboratory at Emory. Methods published as "
                             "Varvel NH, Ransohoff RM, Neher JJ, <i>Methods in Molecular Biology</i> "
                             "2019;2034:293–301.",
            "about": [
                      "I am not an author on the published methods chapter; this page describes the "
                      "laboratory project I worked on."],
            "materials": [{"label": "Methods Mol Biol 2019 (DOI)",
                           "url": "https://doi.org/10.1007/978-1-4939-9658-2_22"}],
            "sidefoot": "Varvel lab · Emory University School of Medicine",
            "in_progress": True,
        },
    },

    {
        "slug": "varvel-5xfad-inflammation", "tab": None, "group": "earlier",
        "title": "Sex-dependent inflammatory gene induction in prodromal Alzheimer's disease",
        "kicker": "Varvel lab · Pharmacology and Chemical Biology, Emory University School of Medicine",
        "status": "Lab work · published as Manji et al., J Alzheimers Dis 2019",
        "summary": "In the 5xFAD mouse, inflammatory gene induction during the prodromal stage — before "
                   "plaques dominate the picture — differs between males and females.",
        "tags": ["Alzheimer's disease", "Neuroinflammation", "Sex differences", "5xFAD"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Nicholas H. Varvel, PhD", "Thota Ganesh, PhD"],
            "lede": "Alzheimer's disease is roughly twice as common in women, and the inflammatory "
                    "component of the disease is one place that difference could originate. The prodromal "
                    "stage — before pathology is florid — is when a divergence would matter most and is "
                    "hardest to see in people.",
            "question": "Does inflammatory gene induction during the prodromal stage of Alzheimer's "
                        "pathology differ by sex in the 5xFAD mouse?",
            "approach": [
                "5xFAD transgenic mice examined at the prodromal stage rather than after established "
                "pathology.",
                "Inflammatory gene expression profiled and compared between males and females.",
            ],
            "status_detail": "Work in Dr. Nicholas Varvel's laboratory at Emory. Published as Manji Z, "
                             "Rojas A, Wang W, Dingledine R, Varvel NH, Ganesh T, <i>Journal of "
                             "Alzheimer's Disease</i> 2019;70(4):1259–1274.",
            "about": [
                      "I am not an author on the published paper; this page describes the laboratory "
                      "project I worked on."],
            "materials": [{"label": "J Alzheimers Dis 2019 (DOI)", "url": "https://doi.org/10.3233/JAD-180678"}],
            "sidefoot": "Varvel lab · Emory University School of Medicine",
            "in_progress": True,
        },
    },

    {
        "slug": "tbi-stress-pte", "tab": None, "group": "earlier",
        "title": "Traumatic stress at the moment of brain injury and the risk of post-traumatic epilepsy",
        "kicker": "Velíšková lab · Cell Biology & Anatomy, New York Medical College · STAR program · 2019",
        "status": "Presented as a poster, 2019",
        "summary": "Traumatic brain injury can set off epileptogenesis, and clinical data associate severe "
                   "stress at the moment of injury with worse outcomes — but preclinical work had studied "
                   "stress and injury only separately.",
        "tags": ["Epilepsy", "TBI", "Post-traumatic epilepsy", "Stress", "Epileptogenesis"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair", "Aakash Raav", "Aryan Malhotra", "Jana Velíšková, MD, PhD"],
            "lede": "Post-traumatic epilepsy arrives late. Between the injury and the first unprovoked "
                    "seizure lies epileptogenesis — neuronal loss, mossy-fiber sprouting, and a shift "
                    "toward excitation in the hippocampus. Clinically, TBI rarely happens calmly, and "
                    "severe stress at the time of injury is associated with worse progression. No one had "
                    "delivered both insults together in an animal and watched what happened.",
            "question": "Does a severe stress event at the moment of cortical contusion increase seizure "
                        "susceptibility during the epileptogenic period?",
            "approach": [
                "Adult male rats were submerged for 45 seconds — a life-threatening stressor — immediately "
                "before controlled cortical impact. Controls swam freely before the same impact.",
                "Open-field and elevated-plus-maze testing confirmed the stress manipulation had worked, "
                "rather than assuming it.",
                "Seizure susceptibility was measured in a flurothyl chamber at five and ten days after "
                "injury — two points inside the epileptogenic window.",
            ],
            "findings": [
                "At five days the two groups were indistinguishable.",
                "By ten days the stressed animals had a significantly lower threshold for tonic-clonic "
                "seizures (p = 0.02) and spent longer seizing.",
                "The interaction therefore emerges during epileptogenesis rather than at the moment of "
                "injury — consistent with stress acting on the process that builds epilepsy, not on the "
                "injury itself.",
            ],
            "status_detail": "Presented as a poster through the STAR program at New York Medical College, "
                             "2019, under Dr. Jana Velíšková.",
            "materials": [{"label": "Poster (PDF)", "url": "/downloads/2019-tbi-stress-pte-poster.pdf"}],
            "sidefoot": "Velíšková lab · New York Medical College<br>STAR program · 2019",
        },
    },

    {
        "slug": "estrogen-dentate-gyrus", "tab": None, "group": "earlier",
        "title": "Estrogen and the dentate gyrus: response to spatial and environmental novelty",
        "kicker": "Velíšková lab · New York Medical College · STAR program · 2018",
        "status": "Paper and poster · Junior Science and Humanities Symposium",
        "summary": "Around 200,000 oophorectomies are performed in the United States each year, each "
                   "producing an abrupt loss of estradiol. What that loss — and its replacement — does to "
                   "the dentate gyrus was the question of my first study.",
        "tags": ["Estrogen", "Dentate gyrus", "Pattern separation", "Learning and memory"],
        "page": {"kind": "auto"},
        "hub": {
            "people": ["Henry M. Blair", "Raissa Souza", "Sejal Schudasama", "Justin Garrel",
                       "Jana Velíšková, MD, PhD"],
            "lede": "Roughly 200,000 oophorectomies a year in the United States produce surgical menopause "
                    "and a sudden drop in estradiol; many of those women then take estrogen partly for "
                    "cognition. Estrogen receptors are dense in the dentate gyrus, the structure behind "
                    "pattern separation, and the lab had already shown estradiol altering long-term "
                    "potentiation there in vitro. What that did to behavior was open.",
            "question": "Does estradiol replacement after ovariectomy change how animals respond to spatial "
                        "and environmental novelty — the behavior the dentate gyrus is thought to support?",
            "approach": [
                "Eighteen ovariectomized Sprague-Dawley rats, replaced with β-estradiol (2 µg/day for four "
                "days) or oil vehicle, assigned at random.",
                "<b>Environmental change:</b> habituation across three trials in a circular arena with two "
                "objects 30 cm apart, then a single trial in a new square arena with the objects unmoved.",
                "<b>Metric change:</b> the same habituation, then the objects moved from 30 cm to 50 cm "
                "apart.",
                "Exploration scored from overhead video with ANY-maze, plus manual counts of rearing, "
                "object exploration and zone crossings.",
            ],
            "findings": [
                "Estradiol-replaced animals explored significantly less after the environmental change "
                "than oil-injected controls (p = 0.028).",
                "A similar direction followed the metric change.",
                "Together: estradiol modulates dentate-gyrus-mediated responses to novelty — the "
                "behavioral counterpart of the LTP differences the lab had recorded in vitro.",
            ],
            "findings_note": "<b>An honest limitation, noted at the time.</b> The metric change was run on "
                             "the same day as the environmental change, so the animals were no longer "
                             "meeting a novel environment when it began. The write-up called for repeating "
                             "it on its own day with new animals.",
            "status_detail": "Written up for the Junior Science and Humanities Symposium and presented as a "
                             "poster. My first study — run as a high-school student through the STAR "
                             "program at New York Medical College.",
            "materials": [
                {"label": "Paper (PDF, 20 pp)", "url": "/downloads/2018-estrogen-novelty-paper.pdf"},
                {"label": "Poster (PDF)", "url": "/downloads/2018-estrogen-novelty-poster.pdf"},
            ],
            "next": "Eight years later the same question — what estrogen does when it is taken away, and "
                    "what happens when it is given back — is the subject of the vaginal-estrogen study on "
                    "this site.",
            "sidefoot": "Velíšková lab · New York Medical College<br>STAR program · 2018",
        },
    },
]

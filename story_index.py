"""
Structured story index for the News Image entry dated 3 December 2026.

Purpose
-------
This module is the single structured index of the fifty-eight news
stories carried by the entry.  It exists so that every headline shown
in the image can be traced back to a numbered record with a section,
a region, a named source, a date, and a reporting status.

Sections
--------
Stories 1 to 13 are the scene stories.  They are the larger, visually
led items that anchor the layout.  Stories 14 to 58 are the brief
stories.  They are the shorter items that fill the supporting columns
around the scenes while still covering the day in breadth.

Fields
------
Each record is a dictionary with the following keys:

number
    The position of the story in the entry, from 1 to 58.
section
    Either "scene" for stories 1 to 13 or "brief" for 14 to 58.
headline
    The headline wording used for the story in the entry.
region
    The place or subject area the story belongs to.
source
    The news organisation or official body behind the report.
date
    The edition date shared by every story, "3 Dec 2026".
status
    The reporting status, such as confirmed, official, reported,
    or alleged, so uncertain items are never overstated.

Governance
----------
Numbers, dates, and names in the headlines are kept exactly as
reported for the 3 December 2026 edition.  An alleged claim stays
marked as alleged, and an official figure stays tied to the body
that published it.  Nothing in this index should be silently
updated to a later day's reporting.

Usage
-----
Import STORIES for the full list, or use the helper functions at
the end of the module: by_number(n) for one record, scenes() and
briefs() for the two sections, and sources() for the sorted list
of distinct sources.  Running the module prints the story count.
"""

STORIES = [
    # Story 1 -- scene
    # Russian drone strike on a Kyiv shopping mall.
    {
        "number": 1,
        "section": "scene",
        "headline": "Russian drone strikes Kyiv shopping mall killing five",
        "region": "Ukraine",
        "source": "Kyiv Post/KCMA",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 2 -- scene
    # November crosses the 2C heat mark for the first time.
    {
        "number": 2,
        "section": "scene",
        "headline": "November crosses 2C heat mark first time",
        "region": "Global climate",
        "source": "AFP/Guardian",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 3 -- scene
    # India upper house backs bill to enlarge parliament.
    {
        "number": 3,
        "section": "scene",
        "headline": "India upper house backs bill enlarge parliament 550 to 850",
        "region": "India",
        "source": "The Hindu/DD News",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 4 -- scene
    # US jobless claims fall to the lowest since 1969.
    {
        "number": 4,
        "section": "scene",
        "headline": "US jobless claims fall lowest since 1969 at 181,000",
        "region": "US economy",
        "source": "US Labor",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 5 -- scene
    # EU ministers agree to curb Russian visas.
    {
        "number": 5,
        "section": "scene",
        "headline": "EU ministers agree curb Russian visas",
        "region": "Europe",
        "source": "EU Council",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 6 -- scene
    # US Senate questions the Nvidia chief on chips.
    {
        "number": 6,
        "section": "scene",
        "headline": "US Senate questions Nvidia chief on chips",
        "region": "US tech",
        "source": "US Senate",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 7 -- scene
    # Winter storm floods Gaza tent camps.
    {
        "number": 7,
        "section": "scene",
        "headline": "Winter storm floods 67 Gaza tent camps, 4,902 families",
        "region": "Gaza",
        "source": "Anadolu",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 8 -- scene
    # Nepal lists flood missing as dead.
    {
        "number": 8,
        "section": "scene",
        "headline": "Nepal lists 3,915 flood missing as dead",
        "region": "Nepal",
        "source": "CNN/AP",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 9 -- scene
    # Kim Jong Un wraps a three-day China visit.
    {
        "number": 9,
        "section": "scene",
        "headline": "Kim Jong Un wraps three-day China visit",
        "region": "China/N Korea",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 10 -- scene
    # Rebels force people to flee in DR Congo.
    {
        "number": 10,
        "section": "scene",
        "headline": "Rebels force 1,725 flee DR Congo",
        "region": "Africa",
        "source": "IRC/ICRC",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 11 -- scene
    # Brazil enacts a sweeping security law.
    {
        "number": 11,
        "section": "scene",
        "headline": "Brazil enacts sweeping security law",
        "region": "Brazil",
        "source": "Wash Post",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 12 -- scene
    # Magnitude 5.3 quake shakes the Queensland coast.
    {
        "number": 12,
        "section": "scene",
        "headline": "M5.3 quake shakes Queensland coast",
        "region": "Australia",
        "source": "Geosci Aust",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 13 -- scene
    # NASA Europa Clipper completes an Earth flyby.
    {
        "number": 13,
        "section": "scene",
        "headline": "NASA Europa Clipper completes Earth flyby",
        "region": "Space",
        "source": "NASA",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 14 -- brief
    # UN climate warning on El Nino strength.
    {
        "number": 14,
        "section": "brief",
        "headline": "Climate: UN says El Nino strongest since 1950",
        "region": "Global climate",
        "source": "WMO",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 15 -- brief
    # Houthi debris hits Riyadh, four hurt.
    {
        "number": 15,
        "section": "brief",
        "headline": "Saudi: Houthi debris hits Riyadh, 4 hurt",
        "region": "Saudi Arabia",
        "source": "Al-Monitor",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 16 -- brief
    # EU faults Meta over AI scam ads.
    {
        "number": 16,
        "section": "brief",
        "headline": "EU faults Meta on AI scam ads",
        "region": "Europe",
        "source": "EU Comm",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 17 -- brief
    # Denmark joins the France nuclear pact.
    {
        "number": 17,
        "section": "brief",
        "headline": "Denmark joins France nuclear pact",
        "region": "Europe",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 18 -- brief
    # Haiti force retakes the Carrefour plant.
    {
        "number": 18,
        "section": "brief",
        "headline": "Haiti force retakes Carrefour plant",
        "region": "Haiti",
        "source": "Wash Post",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 19 -- brief
    # Trump signs a bipartisan bill.
    {
        "number": 19,
        "section": "brief",
        "headline": "US: Trump signs bipartisan bill",
        "region": "United States",
        "source": "Guardian",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 20 -- brief
    # BHP and Lundin approve an Argentina copper mine.
    {
        "number": 20,
        "section": "brief",
        "headline": "Argentina: BHP Lundin OK 8.78B copper mine",
        "region": "Argentina",
        "source": "BHP",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 21 -- brief
    # Brent oil falls 2.5 percent to 92.94.
    {
        "number": 21,
        "section": "brief",
        "headline": "Oil: Brent falls 2.5% to 92.94",
        "region": "Energy markets",
        "source": "Rigzone",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 22 -- brief
    # Nasdaq rises while the Dow slips.
    {
        "number": 22,
        "section": "brief",
        "headline": "Markets: Nasdaq +0.3%, Dow -0.2%",
        "region": "US markets",
        "source": "Nasdaq",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 23 -- brief
    # The yen breaches the 161 level.
    {
        "number": 23,
        "section": "brief",
        "headline": "Japan yen breaches 161",
        "region": "Japan",
        "source": "Treasury",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 24 -- brief
    # Six Israeli MPs back the Eisenkot bid.
    {
        "number": 24,
        "section": "brief",
        "headline": "Israel: six MPs back Eisenkot bid",
        "region": "Israel",
        "source": "Anadolu",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 25 -- brief
    # Hezbollah fans clash in Beirut.
    {
        "number": 25,
        "section": "brief",
        "headline": "Lebanon: Hezbollah fans clash in Beirut",
        "region": "Lebanon",
        "source": "Guardian",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 26 -- brief
    # Alleged Hormuz mine claim doubted by the US.
    {
        "number": 26,
        "section": "brief",
        "headline": "Iran: Hormuz mine alleged, US doubts CBS claim",
        "region": "Iran",
        "source": "CBS",
        "date": "3 Dec 2026",
        "status": "alleged",
    },

    # Story 27 -- brief
    # Malaysia court acquits ex-PM Muhyiddin.
    {
        "number": 27,
        "section": "brief",
        "headline": "Malaysia court acquits ex-PM Muhyiddin",
        "region": "Malaysia",
        "source": "The Star",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 28 -- brief
    # Ethiopia MPs ratify the presidency plan.
    {
        "number": 28,
        "section": "brief",
        "headline": "Ethiopia MPs ratify presidency plan",
        "region": "Ethiopia",
        "source": "Wash Post",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 29 -- brief
    # Chess Game 8 drawn, Sindarov still leads.
    {
        "number": 29,
        "section": "brief",
        "headline": "Chess Game 8 drawn, Sindarov leads 5-3",
        "region": "Sport",
        "source": "FIDE",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 30 -- brief
    # Kim Keon Hee five-year term becomes final.
    {
        "number": 30,
        "section": "brief",
        "headline": "Kim Keon Hee 5-year term final",
        "region": "South Korea",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 31 -- brief
    # Bitcoin sinks 14 percent to 50,800.
    {
        "number": 31,
        "section": "brief",
        "headline": "Bitcoin sinks 14% to 50,800",
        "region": "Cryptocurrency",
        "source": "Bloomberg",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 32 -- brief
    # Gonzalez flies home at 21:15.
    {
        "number": 32,
        "section": "brief",
        "headline": "Gonzalez flies home 21:15",
        "region": "International",
        "source": "EFE",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 33 -- brief
    # Trump signs 63 pardons.
    {
        "number": 33,
        "section": "brief",
        "headline": "Trump signs 63 pardons",
        "region": "United States",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 34 -- brief
    # Vatican reports 24,000 abuse reports.
    {
        "number": 34,
        "section": "brief",
        "headline": "Vatican: 24,000 abuse reports",
        "region": "Vatican",
        "source": "Vatican News",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 35 -- brief
    # France MPs vote 134-0 on Haiti debt.
    {
        "number": 35,
        "section": "brief",
        "headline": "France MPs 134-0 on Haiti debt",
        "region": "France/Haiti",
        "source": "Haitian Times",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 36 -- brief
    # Fifty-seven OSCE states split on Ukraine.
    {
        "number": 36,
        "section": "brief",
        "headline": "57 OSCE states split on Ukraine",
        "region": "Europe/Ukraine",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 37 -- brief
    # Drones hit the Taneco refinery.
    {
        "number": 37,
        "section": "brief",
        "headline": "Drones hit Taneco refinery",
        "region": "Russia",
        "source": "Kyiv Independent",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 38 -- brief
    # Serbia holds two in a 294M crypto case.
    {
        "number": 38,
        "section": "brief",
        "headline": "Serbia: 2 held in 294M crypto case",
        "region": "Serbia",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 39 -- brief
    # Soyuz carries the third Rassvet batch.
    {
        "number": 39,
        "section": "brief",
        "headline": "Soyuz: 3rd Rassvet batch",
        "region": "Space",
        "source": "TASS",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 40 -- brief
    # Syria navy chief among four killed.
    {
        "number": 40,
        "section": "brief",
        "headline": "Syria navy chief among 4 killed",
        "region": "Syria",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 41 -- brief
    # Flydubai resumes Israel flights.
    {
        "number": 41,
        "section": "brief",
        "headline": "Flydubai resumes Israel flights",
        "region": "Middle East",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 42 -- brief
    # Yemen: four children killed, reported 3 Dec.
    {
        "number": 42,
        "section": "brief",
        "headline": "Yemen reported 3 Dec: 4 children killed",
        "region": "Yemen",
        "source": "Al Jazeera",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 43 -- brief
    # South Africa funeral-fraud case, 122 bodies.
    {
        "number": 43,
        "section": "brief",
        "headline": "South Africa: 122 bodies in funeral-fraud case",
        "region": "South Africa",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 44 -- brief
    # Hasina return slips to 31 Dec.
    {
        "number": 44,
        "section": "brief",
        "headline": "Hasina return slips to 31 Dec",
        "region": "Bangladesh",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 45 -- brief
    # Sylhet mall fire kills one.
    {
        "number": 45,
        "section": "brief",
        "headline": "Sylhet mall fire kills 1",
        "region": "Bangladesh",
        "source": "Daily Star",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 46 -- brief
    # North Korea taekwondo, sixth UNESCO listing.
    {
        "number": 46,
        "section": "brief",
        "headline": "North Korea taekwondo UNESCO 6th",
        "region": "North Korea",
        "source": "AFP",
        "date": "3 Dec 2026",
        "status": "confirmed",
    },

    # Story 47 -- brief
    # Zhang sets a 400m record of 3:31.81.
    {
        "number": 47,
        "section": "brief",
        "headline": "Zhang 3:31.81 400m record",
        "region": "Sport",
        "source": "AP/CBC",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 48 -- brief
    # Papua toll at least 38.
    {
        "number": 48,
        "section": "brief",
        "headline": "Papua toll at least 38",
        "region": "Papua",
        "source": "Amnesty",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 49 -- brief
    # Prabowo and a 200B rare earth plan.
    {
        "number": 49,
        "section": "brief",
        "headline": "Prabowo 200B rare earth",
        "region": "Indonesia",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 50 -- brief
    # NSW heat reaches a 41.6C record.
    {
        "number": 50,
        "section": "brief",
        "headline": "NSW heat 41.6C record",
        "region": "Australia",
        "source": "ABC",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 51 -- brief
    # ASIO warns of copycat risk.
    {
        "number": 51,
        "section": "brief",
        "headline": "ASIO copycat risk warning",
        "region": "Australia",
        "source": "ABC",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 52 -- brief
    # Mexico: four mayors among thirteen held.
    {
        "number": 52,
        "section": "brief",
        "headline": "Mexico: 4 mayors among 13 held",
        "region": "Mexico",
        "source": "Reuters",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 53 -- brief
    # Canada to miss its 2030 target.
    {
        "number": 53,
        "section": "brief",
        "headline": "Canada miss 2030 target",
        "region": "Canada",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 54 -- brief
    # Sei whales rebound to 45,000.
    {
        "number": 54,
        "section": "brief",
        "headline": "Sei whales rebound 45,000",
        "region": "Oceans",
        "source": "IUCN",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 55 -- brief
    # Kremlin warns Poland on missiles.
    {
        "number": 55,
        "section": "brief",
        "headline": "Kremlin warns Poland on missiles",
        "region": "Russia/Poland",
        "source": "Interfax",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 56 -- brief
    # Sixty Patriots await sign-off, 3 Dec.
    {
        "number": 56,
        "section": "brief",
        "headline": "3 Dec: 60 Patriots await sign-off",
        "region": "Ukraine",
        "source": "Kyiv Independent",
        "date": "3 Dec 2026",
        "status": "reported",
    },

    # Story 57 -- brief
    # Ohio recount of 2,567 ballots.
    {
        "number": 57,
        "section": "brief",
        "headline": "Ohio recount 2,567 ballots",
        "region": "United States",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "official",
    },

    # Story 58 -- brief
    # Woods returns after 867 days, scores 77.
    {
        "number": 58,
        "section": "brief",
        "headline": "Woods returns after 867 days, score 77",
        "region": "Sport",
        "source": "AP",
        "date": "3 Dec 2026",
        "status": "reported",
    },
]


def by_number(n):
    """Return the story record with the given number, or None.

    The lookup scans the index in order, so the first matching
    record wins.  Numbers run from 1 to 58; anything outside that
    range simply returns None instead of raising an error.
    """
    for story in STORIES:
        if story["number"] == n:
            return story
    return None


def scenes():
    """Return the scene stories, numbers 1 to 13, in order.

    These are the visually led items that anchor the layout of
    the entry, kept in their original numbered order.
    """
    return [story for story in STORIES if story["section"] == "scene"]


def briefs():
    """Return the brief stories, numbers 14 to 58, in order.

    These are the shorter supporting items around the scenes,
    kept in their original numbered order.
    """
    return [story for story in STORIES if story["section"] == "brief"]


def sources():
    """Return the sorted list of distinct sources in the index.

    Combined credits such as a wire paired with an official body
    are kept as one entry, exactly as recorded per story.
    """
    return sorted({story["source"] for story in STORIES})


if __name__ == "__main__":
    print(len(STORIES))
    print(len(scenes()))
    print(len(briefs()))
    print(len(sources()))

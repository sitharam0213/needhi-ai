# ── Legal Tools for the AI Agent ──────────────────────────

# Traffic fines database
TRAFFIC_FINES = {
    "helmet": {
        "section": "Section 129, Motor Vehicles Act",
        "fine": "₹1,000 (first offence), ₹2,000 (repeat)",
        "points": "Community service possible",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Nearest RTO or Traffic Police Station",
        "tip": "Always carry helmet. Licence may be suspended for repeat offence."
    },
    "license": {
        "section": "Section 3 & 181, Motor Vehicles Act",
        "fine": "₹5,000",
        "points": "Vehicle may be seized",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Nearest RTO office",
        "tip": "Get learner's licence first at parivahan.gov.in"
    },
    "drunk_driving": {
        "section": "Section 185, Motor Vehicles Act",
        "fine": "₹10,000 (first), ₹15,000 (repeat)",
        "points": "Imprisonment up to 6 months possible",
        "pay_online": "Court only",
        "pay_offline": "Metropolitan Magistrate Court",
        "tip": "This is a criminal offence. Get a lawyer immediately."
    },
    "speeding": {
        "section": "Section 183, Motor Vehicles Act",
        "fine": "₹1,000 - ₹4,000 depending on vehicle type",
        "points": "Licence suspension possible",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Nearest Traffic Police Station",
        "tip": "Speed limits: 50kmph city, 100kmph highway for bikes"
    },
    "signal": {
        "section": "Section 177, Motor Vehicles Act",
        "fine": "₹1,000 - ₹5,000",
        "points": "Repeat offence leads to licence suspension",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Traffic Police Station",
        "tip": "Red light jumping is very serious. Always stop at signals."
    },
    "seatbelt": {
        "section": "Section 194B, Motor Vehicles Act",
        "fine": "₹1,000",
        "points": "Applies to driver and all passengers",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Nearest Traffic Police Station",
        "tip": "All passengers must wear seatbelt including back seat."
    },
    "phone": {
        "section": "Section 184, Motor Vehicles Act",
        "fine": "₹5,000",
        "points": "Licence suspension possible",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "Traffic Police Station",
        "tip": "Use hands-free or pull over before using phone."
    },
    "insurance": {
        "section": "Section 196, Motor Vehicles Act",
        "fine": "₹2,000 (first), ₹4,000 (repeat)",
        "points": "Vehicle seizure possible",
        "pay_online": "https://echallan.parivahan.gov.in",
        "pay_offline": "RTO office",
        "tip": "Third party insurance is mandatory. Get it renewed on time."
    },
}

# Complaint portals
COMPLAINT_PORTALS = {
    "consumer": {
        "name": "Consumer Helpline",
        "website": "https://consumerhelpline.gov.in",
        "phone": "1800-11-4000",
        "app": "Consumer App (Play Store)"
    },
    "cyber": {
        "name": "Cyber Crime Portal",
        "website": "https://cybercrime.gov.in",
        "phone": "1930",
        "app": "Report cyber crime online"
    },
    "labour": {
        "name": "Shram Suvidha Portal",
        "website": "https://shramsuvidha.gov.in",
        "phone": "1800-11-6090",
        "app": "Contact nearest Labour Commissioner"
    },
    "police": {
        "name": "Police Complaint",
        "website": "https://pgportal.gov.in",
        "phone": "100",
        "app": "Contact nearest police station"
    },
    "traffic": {
        "name": "E-Challan Portal",
        "website": "https://echallan.parivahan.gov.in",
        "phone": "1800-120-1553",
        "app": "mParivahan App"
    }
}

# Step by step guides
LEGAL_GUIDES = {
    "file_fir": [
        "1. Go to nearest police station",
        "2. Ask for the duty officer",
        "3. Give written complaint with all details",
        "4. Police MUST register FIR — it is your right",
        "5. Get a copy of FIR with FIR number",
        "6. If police refuses, complain to SP/DSP",
        "7. You can also file online FIR on state police website"
    ],
    "pay_challan": [
        "1. Visit https://echallan.parivahan.gov.in",
        "2. Click 'Check Challan Status'",
        "3. Enter vehicle number or challan number",
        "4. View fine details and amount",
        "5. Click 'Pay Now'",
        "6. Pay by UPI, card or net banking",
        "7. Download receipt as proof"
    ],
    "consumer_complaint": [
        "1. First send written complaint to company",
        "2. Wait 15-30 days for response",
        "3. If no response, go to consumerhelpline.gov.in",
        "4. Register complaint online",
        "5. District Forum for claims up to ₹1 crore",
        "6. State Forum for ₹1-10 crore",
        "7. National Forum for above ₹10 crore"
    ],
    "cyber_complaint": [
        "1. Call 1930 immediately for financial fraud",
        "2. Go to cybercrime.gov.in",
        "3. Click 'File a Complaint'",
        "4. Select crime type",
        "5. Fill all details with evidence",
        "6. Note your complaint number",
        "7. Visit nearest cyber crime police station if needed"
    ],
    "labour_complaint": [
        "1. Document all evidence (salary slips, messages)",
        "2. Send written complaint to employer first",
        "3. Visit nearest Labour Commissioner office",
        "4. File complaint on shramsuvidha.gov.in",
        "5. Labour court will issue notice to employer",
        "6. Conciliation process will begin",
        "7. Get a lawyer if case goes to court"
    ]
}

def get_traffic_fine(violation_keyword: str) -> dict:
    """Get fine details for a traffic violation"""
    violation_keyword = violation_keyword.lower()
    for key, data in TRAFFIC_FINES.items():
        if key in violation_keyword:
            return data
    return None

def get_complaint_portal(category: str) -> dict:
    """Get complaint portal for a legal category"""
    return COMPLAINT_PORTALS.get(category, COMPLAINT_PORTALS["police"])

def get_legal_guide(guide_type: str) -> list:
    """Get step by step legal guide"""
    return LEGAL_GUIDES.get(guide_type, [])

def detect_legal_category(question: str) -> str:
    """Detect which legal area the question belongs to"""
    question = question.lower()
    if any(w in question for w in ["helmet", "license", "driving", "vehicle",
                                    "traffic", "challan", "rto", "bike",
                                    "car", "speed", "signal", "drunk"]):
        return "traffic"
    elif any(w in question for w in ["cheat", "fraud", "hack", "online",
                                      "cyber", "phishing", "otp", "scam"]):
        return "cyber"
    elif any(w in question for w in ["product", "refund", "company",
                                      "consumer", "amazon", "flipkart",
                                      "service", "defective"]):
        return "consumer"
    elif any(w in question for w in ["salary", "job", "employer", "employee",
                                      "fired", "pf", "esi", "labour", "work"]):
        return "labour"
    elif any(w in question for w in ["rent", "landlord", "tenant", "house",
                                      "evict", "deposit", "flat"]):
        return "tenant"
    elif any(w in question for w in ["arrested", "fir", "police", "bail",
                                      "crime", "ipc", "court", "case"]):
        return "criminal"
    else:
        return "general"
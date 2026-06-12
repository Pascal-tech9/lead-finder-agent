"""
Lead Finder Agent - Kenya Edition
Run: python lead_finder.py
Usage:
  python lead_finder.py car_dealer
  python lead_finder.py supermarket 2
  python lead_finder.py restaurant 5
"""
import json
import random
import sys

NICHE_TEMPLATES = {
    "car_dealer": {
        "solutions": ["loan calculator", "WhatsApp lead capture", "360 car views", "import tracker", "video walkthroughs"],
        "template": "Hi! I'm a web developer helping car dealerships. {name} could add {s1}, {s2}, {s3}. These help close more deals online. Affordable packages. Free audit?"
    },
    "supermarket": {
        "solutions": ["online ordering", "inventory app", "loyalty points", "WhatsApp ordering", "branch locator"],
        "template": "Hello! I help local businesses go digital. {name} could use {s1}, {s2}, {s3}. I work with small businesses at affordable rates. Free consultation!"
    },
    "restaurant": {
        "solutions": ["online booking", "food ordering app", "QR menu", "delivery integration", "loyalty program"],
        "template": "Hi! I help restaurants get more orders online. {name} could add {s1}, {s2}, {s3}. Many restaurants see 30% more orders after going digital. Interested?"
    },
    "hotel": {
        "solutions": ["booking engine", "online payment", "channel manager", "review system", "promo tools"],
        "template": "Hello! I help hotels get more direct bookings. {name} could use {s1}, {s2}, {s3}. Direct bookings = more profit (no OTA commissions). Interested in a demo?"
    },
    "salon": {
        "solutions": ["online booking", "SMS reminders", "customer database", "product shop", "loyalty points"],
        "template": "Hey! I help salons get more appointments. {name} needs {s1}, {s2}, {s3}. No more missed appointments. Customers can book 24/7. Affordable setup!"
    },
    "gym": {
        "solutions": ["online membership signup", "attendance app", "class scheduler", "payment integration", "member portal"],
        "template": "Hi! I help gyms go digital. {name} could add {s1}, {s2}, {s3}. More members, less paperwork. Let me show you what's possible. Free demo?"
    }
}

SAMPLE_LEADS = {
    "car_dealer": [
        {"name":"CarSoko","loc":"Nairobi","web":"carsoko.co.ke"},
        {"name":"Kai and Karo","loc":"Nairobi","web":"kaiandkaro.com"},
        {"name":"Nairobi Drive","loc":"Nairobi","web":"nairobidrive.com"},
        {"name":"Khushi Motors","loc":"Nairobi","web":"khushimotors.com"},
        {"name":"Topcar Kenya","loc":"Nairobi","web":"topcar.co.ke"},
        {"name":"Roskyways 4x4","loc":"Nairobi","web":"roskyways.com"},
        {"name":"Apex Automotive","loc":"Nairobi","web":"apexautomotiveke.com"},
        {"name":"Brill Motors","loc":"Garden City","web":"brillmotors.com","phone":"+254 758 243 058"},
        {"name":"Executive Super Rides","loc":"Ngong Road","web":"esr.co.ke"},
        {"name":"Magariland","loc":"Nairobi","web":"magariland.com"},
    ],
    "supermarket": [
        {"name":"Quickmart Kenya","loc":"66 branches","web":"quickmart.co.ke","phone":"0782904904"},
        {"name":"Uchumi","loc":"Nationwide","web":"uchumicorporate.co.ke"},
        {"name":"Yolo Mart","loc":"Nairobi","web":"yolomart.co.ke"},
        {"name":"Magunas","loc":"Nairobi","web":""},
        {"name":"Khetias","loc":"Nairobi","web":"khetiasupermarket.com"},
        {"name":"Makro","loc":"Nairobi","web":"","phone":"+254 203 10737"},
    ],
    "restaurant": [
        {"name":"Celsius Cafe","loc":"Nairobi","web":""},
        {"name":"The Artisan","loc":"Nairobi","web":""},
        {"name":"Malt & Honey","loc":"Nairobi","web":""},
        {"name":"Carbs & Coffee","loc":"Nairobi","web":""},
    ],
    "hotel": [
        {"name":"Safari Park Hotel","loc":"Nairobi","web":"safaripark.co.ke"},
        {"name":"Nairobi Serena","loc":"Nairobi","web":"serenahotels.com"},
        {"name":"Villa Rosa Kempinski","loc":"Nairobi","web":"kempinski.com"},
    ],
    "salon": [
        {"name":"Saffron Salon","loc":"Nairobi","web":""},
        {"name":"Flair Beauty","loc":"Nairobi","web":""},
        {"name":"Beauty Plus","loc":"Nairobi","web":""},
    ],
    "gym": [
        {"name":"Fit24 Kenya","loc":"Nairobi","web":""},
        {"name":"Gym Society","loc":"Nairobi","web":""},
        {"name":"CrossFit Nairobi","loc":"Nairobi","web":""},
    ]
}

def gen_msg(name, niche):
    sols = random.sample(NICHE_TEMPLATES[niche]["solutions"], 3)
    t = NICHE_TEMPLATES[niche]["template"]
    return t.format(name=name, s1=sols[0], s2=sols[1], s3=sols[2])

def run(niche="car_dealer", limit=10):
    if niche not in NICHE_TEMPLATES:
        print(f"Unknown niche: {niche}")
        print(f"Available: {', '.join(NICHE_TEMPLATES.keys())}")
        return
    
    results = []
    for b in SAMPLE_LEADS.get(niche, [])[:limit]:
        results.append({
            "name": b["name"],
            "location": b.get("loc","Kenya"),
            "website": b.get("web","N/A"),
            "phone": b.get("phone","N/A"),
            "message": gen_msg(b["name"], niche)
        })
    
    print("\n" + "="*50)
    print(f"FOUND {len(results)} BUSINESSES - {niche.upper()}")
    print("="*50)
    
    for i,r in enumerate(results,1):
        print(f"\n{i}. {r['name']}")
        print(f"   Location: {r['location']}")
        print(f"   Website: {r['website']}")
        print(f"   Phone: {r['phone']}")
        print(f"   MESSAGE: {r['message']}")
    
    with open(f"{niche}_leads.json","w") as f:
        json.dump(results,f,indent=2)
    print(f"\nSaved to {niche}_leads.json\n")

def main():
    print("\n" + "="*50)
    print(" LEAD FINDER AGENT - KENYA ")
    print("="*50)
    
    # CLI mode
    if len(sys.argv) > 1:
        niche = sys.argv[1].lower()
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        run(niche, limit)
        return
    
    # Interactive mode
    niches = list(NICHE_TEMPLATES.keys())
    print("\nNICHES:")
    for i,n in enumerate(niches,1):
        print(f"  {i}. {n.replace('_',' ').title()}")
    
    try:
        c = int(input("\nChoose (1-6): "))-1
        niche = niches[c]
    except:
        niche = "car_dealer"
    
    run(niche)

if __name__ == "__main__":
    main()

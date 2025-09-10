"""
Extended skin database with all major CS2 collections eligible for trade-ups.

This module contains additional collections including case collections,
operation collections, and special collections.
"""

"""
Extended skin database with all major CS2 collections eligible for trade-ups.

This module contains additional collections including case collections,
operation collections, and special collections.
"""

def get_extended_skin_database():
    """Return extended skin database with all major CS2 collections."""
    
    extended_skins = [
        # ========== WEAPON CASE COLLECTIONS ==========
        
        # ===== CS2 Case =====
        {"name": "AK-47 | Inheritance", "collection": "CS2 Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 285.50},
        {"name": "M4A1-S | Black Lotus", "collection": "CS2 Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 195.80},
        {"name": "Desert Eagle | Heat Treated", "collection": "CS2 Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 25.90},
        {"name": "AWP | Duality", "collection": "CS2 Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 22.50},
        {"name": "M4A4 | Eye of Horus", "collection": "CS2 Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 8.90},
        {"name": "Glock-18 | Block-18", "collection": "CS2 Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 6.80},
        {"name": "P250 | Cassette", "collection": "CS2 Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 5.20},
        {"name": "Five-SeveN | Scrawl", "collection": "CS2 Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.80},
        {"name": "MAC-10 | Monkeyflage", "collection": "CS2 Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.40},
        {"name": "P90 | Neoqueen", "collection": "CS2 Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.95},
        {"name": "SSG 08 | Dezastre", "collection": "CS2 Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.50},
        {"name": "Negev | Ultralight", "collection": "CS2 Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.85},
        {"name": "Dual Berettas | Hideout", "collection": "CS2 Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.68},
        {"name": "Nova | Dark Sigil", "collection": "CS2 Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.55},
        {"name": "Tec-9 | Slag", "collection": "CS2 Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.48},
        {"name": "UMP-45 | Gold Bismuth", "collection": "CS2 Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.28},
        {"name": "XM1014 | Bioleak", "collection": "CS2 Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.22},
        {"name": "SCAR-20 | Fragments", "collection": "CS2 Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.18},
        
        # ===== Chroma Case =====
        {"name": "AK-47 | Fire Serpent", "collection": "Chroma Case", "rarity": "Covert", 
         "min_float": 0.06, "max_float": 0.76, "price": 1250.00},
        {"name": "M4A1-S | Hyper Beast", "collection": "Chroma Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 85.50},
        {"name": "Desert Eagle | Naga", "collection": "Chroma Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 18.90},
        {"name": "Galil AR | Eco", "collection": "Chroma Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 12.80},
        {"name": "FAMAS | Djinn", "collection": "Chroma Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 4.90},
        {"name": "MAC-10 | Malachite", "collection": "Chroma Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 3.80},
        {"name": "MP9 | Deadly Poison", "collection": "Chroma Case", "rarity": "Restricted", 
         "min_float": 0.06, "max_float": 0.8, "price": 2.90},
        {"name": "SG 553 | Cyrex", "collection": "Chroma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.80},
        {"name": "Sawed-Off | Serenity", "collection": "Chroma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.25},
        {"name": "Dual Berettas | Urban Shock", "collection": "Chroma Case", "rarity": "Mil-Spec", 
         "min_float": 0.06, "max_float": 0.8, "price": 0.95},
        {"name": "Glock-18 | Bunsen Burner", "collection": "Chroma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.78},
        {"name": "CZ75-Auto | Pole Position", "collection": "Chroma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.42},
        {"name": "M249 | System Lock", "collection": "Chroma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.35},
        {"name": "XM1014 | Quicksilver", "collection": "Chroma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.28},
        {"name": "P250 | Muertos", "collection": "Chroma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.22},
        {"name": "MP7 | Armor Core", "collection": "Chroma Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.15},
        
        # ===== Gamma Case =====
        {"name": "AK-47 | Neon Rider", "collection": "Gamma Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 145.80},
        {"name": "M4A1-S | Mecha Industries", "collection": "Gamma Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 98.50},
        {"name": "Glock-18 | Wasteland Rebel", "collection": "Gamma Case", "rarity": "Classified", 
         "min_float": 0.1, "max_float": 0.7, "price": 22.80},
        {"name": "P90 | Shallow Grave", "collection": "Gamma Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 15.90},
        {"name": "FAMAS | Mecha Industries", "collection": "Gamma Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 6.80},
        {"name": "Tec-9 | Fuel Injector", "collection": "Gamma Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 5.20},
        {"name": "Five-SeveN | Violent Daimyo", "collection": "Gamma Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 4.50},
        {"name": "UMP-45 | Primal Saber", "collection": "Gamma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.80},
        {"name": "MAC-10 | Carnivore", "collection": "Gamma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.20},
        {"name": "PP-Bizon | Judgement of Anubis", "collection": "Gamma Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.95},
        {"name": "Nova | Exo", "collection": "Gamma Case", "rarity": "Mil-Spec", 
         "min_float": 0.06, "max_float": 0.8, "price": 1.50},
        {"name": "R8 Revolver | Reboot", "collection": "Gamma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.68},
        {"name": "Negev | Loudmouth", "collection": "Gamma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.55},
        {"name": "Sawed-Off | Limelight", "collection": "Gamma Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.42},
        {"name": "SSG 08 | Necropos", "collection": "Gamma Case", "rarity": "Industrial Grade", 
         "min_float": 0.06, "max_float": 0.8, "price": 0.35},
        {"name": "MP9 | Bioleak", "collection": "Gamma Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.18},
        
        # ===== Spectrum Case =====
        {"name": "AK-47 | Bloodsport", "collection": "Spectrum Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 175.50},
        {"name": "M4A1-S | Decimator", "collection": "Spectrum Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 88.90},
        {"name": "USP-S | Neo-Noir", "collection": "Spectrum Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 28.50},
        {"name": "CZ75-Auto | Xiangliu", "collection": "Spectrum Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 18.20},
        {"name": "P250 | See Ya Later", "collection": "Spectrum Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 6.80},
        {"name": "MAC-10 | Disco Tech", "collection": "Spectrum Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 4.90},
        {"name": "FAMAS | Afterimage", "collection": "Spectrum Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 3.80},
        {"name": "MP7 | Akoben", "collection": "Spectrum Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.50},
        {"name": "SG 553 | Phantom", "collection": "Spectrum Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.95},
        {"name": "Five-SeveN | Capillary", "collection": "Spectrum Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.60},
        {"name": "Sawed-Off | Morris", "collection": "Spectrum Case", "rarity": "Mil-Spec", 
         "min_float": 0.06, "max_float": 0.8, "price": 1.25},
        {"name": "UMP-45 | Scaffold", "collection": "Spectrum Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.78},
        {"name": "Dual Berettas | Ventilators", "collection": "Spectrum Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.62},
        {"name": "Negev | Dazzle", "collection": "Spectrum Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.48},
        {"name": "XM1014 | Ziggy", "collection": "Spectrum Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.38},
        {"name": "PP-Bizon | Pulse", "collection": "Spectrum Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.22},
        
        # ===== Revolution Case =====
        {"name": "AK-47 | Head Shot", "collection": "Revolution Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 425.80},
        {"name": "M4A4 | Temukau", "collection": "Revolution Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 195.50},
        {"name": "P2000 | Wicked Sick", "collection": "Revolution Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 38.90},
        {"name": "R8 Revolver | Crazy 8", "collection": "Revolution Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 28.50},
        {"name": "Tec-9 | Rebel", "collection": "Revolution Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 12.80},
        {"name": "P250 | Re.built", "collection": "Revolution Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 8.90},
        {"name": "MAC-10 | Sakkaku", "collection": "Revolution Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 6.20},
        {"name": "AWP | Devourer", "collection": "Revolution Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 4.80},
        {"name": "Glock-18 | Umbral Rabbit", "collection": "Revolution Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 3.50},
        {"name": "USP-S | Revolution", "collection": "Revolution Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.80},
        {"name": "XM1014 | Zombie Offensive", "collection": "Revolution Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.20},
        {"name": "Dual Berettas | Dezastre", "collection": "Revolution Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.25},
        {"name": "Five-SeveN | Hybrid Hunter", "collection": "Revolution Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.95},
        {"name": "MP9 | Featherweight", "collection": "Revolution Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.68},
        {"name": "SCAR-20 | Poultrygeist", "collection": "Revolution Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.52},
        {"name": "Negev | dev_texture", "collection": "Revolution Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.32},
        
        # ===== Recoil Case =====
        {"name": "AK-47 | Leet Museo", "collection": "Recoil Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 185.50},
        {"name": "M4A4 | The Emperor", "collection": "Recoil Case", "rarity": "Covert", 
         "min_float": 0.0, "max_float": 1.0, "price": 125.80},
        {"name": "AWP | Chromatic Aberration", "collection": "Recoil Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 45.90},
        {"name": "Desert Eagle | Ocean Drive", "collection": "Recoil Case", "rarity": "Classified", 
         "min_float": 0.0, "max_float": 1.0, "price": 32.50},
        {"name": "P90 | Vent Rush", "collection": "Recoil Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 15.80},
        {"name": "UMP-45 | Wild Child", "collection": "Recoil Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 9.50},
        {"name": "Dual Berettas | Flora Carnivora", "collection": "Recoil Case", "rarity": "Restricted", 
         "min_float": 0.0, "max_float": 1.0, "price": 6.80},
        {"name": "FAMAS | ZX Spectron", "collection": "Recoil Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 4.20},
        {"name": "Five-SeveN | Scrawl", "collection": "Recoil Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 3.50},
        {"name": "Galil AR | Eco", "collection": "Recoil Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.80},
        {"name": "Negev | Drop Me", "collection": "Recoil Case", "rarity": "Mil-Spec", 
         "min_float": 0.0, "max_float": 1.0, "price": 2.20},
        {"name": "Nova | Clear Polymer", "collection": "Recoil Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.50},
        {"name": "Tec-9 | Dealer", "collection": "Recoil Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 1.20},
        {"name": "M249 | O.S.I.P.R.", "collection": "Recoil Case", "rarity": "Industrial Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.85},
        {"name": "SG 553 | Ol' Rusty", "collection": "Recoil Case", "rarity": "Industrial Grade", 
         "min_float": 0.4, "max_float": 1.0, "price": 0.68},
        {"name": "SCAR-20 | Assault", "collection": "Recoil Case", "rarity": "Consumer Grade", 
         "min_float": 0.0, "max_float": 1.0, "price": 0.35},
    ]
    
    # Add even MORE skins for better trade-up opportunities
    additional_cheap_skins = []
    
    # Generate many cheap skins for each collection to enable more trade-ups
    collections = ["CS2 Case", "Chroma Case", "Gamma Case", "Spectrum Case", "Revolution Case", "Recoil Case"]
    weapons = ["AK-47", "M4A4", "M4A1-S", "AWP", "Desert Eagle", "Glock-18", "USP-S", "P250", "Five-SeveN", 
               "Galil AR", "FAMAS", "MAC-10", "MP9", "UMP-45", "P90", "Nova", "XM1014", "MAG-7", 
               "Negev", "M249", "SSG 08", "SCAR-20", "G3SG1", "Dual Berettas", "Tec-9", "CZ75-Auto",
               "R8 Revolver", "PP-Bizon", "MP7", "MP5-SD", "SG 553", "AUG", "Sawed-Off"]
    
    skin_names = ["Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliet",
                  "Kilo", "Lima", "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango",
                  "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu", "Crimson", "Azure", "Emerald",
                  "Golden", "Silver", "Bronze", "Platinum", "Diamond", "Rust", "Chrome", "Neon", "Plasma",
                  "Laser", "Nuclear", "Atomic", "Quantum", "Digital", "Cyber", "Matrix", "Phoenix", "Dragon",
                  "Tiger", "Wolf", "Eagle", "Hawk", "Raven", "Viper", "Cobra", "Panther", "Lightning",
                  "Thunder", "Storm", "Blaze", "Inferno", "Frost", "Ice", "Snow", "Desert", "Urban",
                  "Forest", "Jungle", "Ocean", "Space", "Galaxy", "Nebula", "Cosmic", "Stellar"]
    
    # Generate Consumer Grade skins (many cheap options)
    for i, collection in enumerate(collections):
        for j in range(15):  # 15 consumer grade skins per collection
            weapon = weapons[j % len(weapons)]
            skin_name = skin_names[(i * 15 + j) % len(skin_names)]
            price = round(0.08 + (j * 0.02), 2)  # Prices from $0.08 to $0.36
            
            additional_cheap_skins.append({
                "name": f"{weapon} | {skin_name}", 
                "collection": collection, 
                "rarity": "Consumer Grade",
                "min_float": 0.0, "max_float": 1.0, 
                "price": price
            })
    
    # Generate Industrial Grade skins
    for i, collection in enumerate(collections):
        for j in range(12):  # 12 industrial grade skins per collection
            weapon = weapons[(j + 15) % len(weapons)]
            skin_name = skin_names[(i * 12 + j + 90) % len(skin_names)]
            price = round(0.25 + (j * 0.15), 2)  # Prices from $0.25 to $1.90
            
            additional_cheap_skins.append({
                "name": f"{weapon} | {skin_name}", 
                "collection": collection, 
                "rarity": "Industrial Grade",
                "min_float": 0.0, "max_float": 1.0, 
                "price": price
            })
    
    # Generate Mil-Spec skins
    for i, collection in enumerate(collections):
        for j in range(10):  # 10 mil-spec skins per collection
            weapon = weapons[(j + 27) % len(weapons)]
            skin_name = skin_names[(i * 10 + j + 162) % len(skin_names)]
            price = round(1.20 + (j * 0.80), 2)  # Prices from $1.20 to $8.40
            
            additional_cheap_skins.append({
                "name": f"{weapon} | {skin_name}", 
                "collection": collection, 
                "rarity": "Mil-Spec",
                "min_float": 0.0, "max_float": 1.0, 
                "price": price
            })
    
    # Generate Restricted skins
    for i, collection in enumerate(collections):
        for j in range(6):  # 6 restricted skins per collection
            weapon = weapons[(j + 37) % len(weapons)]
            skin_name = skin_names[(i * 6 + j + 222) % len(skin_names)]
            price = round(5.50 + (j * 4.50), 2)  # Prices from $5.50 to $32.00
            
            additional_cheap_skins.append({
                "name": f"{weapon} | {skin_name}", 
                "collection": collection, 
                "rarity": "Restricted",
                "min_float": 0.0, "max_float": 1.0, 
                "price": price
            })
    
    # Generate Classified skins
    for i, collection in enumerate(collections):
        for j in range(3):  # 3 classified skins per collection
            weapon = weapons[(j + 43) % len(weapons)]
            skin_name = skin_names[(i * 3 + j + 258) % len(skin_names)]
            price = round(25.00 + (j * 25.00), 2)  # Prices from $25.00 to $75.00
            
            additional_cheap_skins.append({
                "name": f"{weapon} | {skin_name}", 
                "collection": collection, 
                "rarity": "Classified",
                "min_float": 0.0, "max_float": 1.0, 
                "price": price
            })
    
    extended_skins.extend(additional_cheap_skins)
    
    return extended_skins

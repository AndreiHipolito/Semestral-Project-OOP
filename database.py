# database.py
import sqlite3

class Database:
    def __init__(self, db_name='hardware_sales.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.init_database()
    
    def connect(self):
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
    
    def close(self):
        if self.conn:
            self.conn.close()
    
    def init_database(self):
        self.connect()
        
        # Drop existing tables to recreate with correct structure
        self.cursor.execute('DROP TABLE IF EXISTS sales')
        self.cursor.execute('DROP TABLE IF EXISTS product_variants')
        self.cursor.execute('DROP TABLE IF EXISTS products')
        
        # Products table
        self.cursor.execute('''
            CREATE TABLE products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                department TEXT NOT NULL,
                category TEXT NOT NULL,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')
        
        # Product variants table
        self.cursor.execute('''
            CREATE TABLE product_variants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                variant_name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL,
                FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
            )
        ''')
        
        # Sales table
        self.cursor.execute('''
            CREATE TABLE sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                receipt_no TEXT NOT NULL,
                customer_name TEXT,
                total_amount REAL NOT NULL,
                payment_amount REAL NOT NULL,
                change_amount REAL NOT NULL,
                date TEXT NOT NULL,
                items TEXT NOT NULL
            )
        ''')
        
        self.conn.commit()
        self.add_sample_data()
    
    def add_sample_data(self):
        # COMPLETE PRODUCTS LIST
        products = [
            # HARDWARE DEPARTMENT [List]
            ('Hardware', 'Tools', 'Hammer', 'Various types of hammers for construction'),
            ('Hardware', 'Tools', 'Power Drill', 'Cordless and corded power drills'),
            ('Hardware', 'Tools', 'Screwdriver Set', '10-piece screwdriver set with case'),
            ('Hardware', 'Tools', 'Wrench Set', 'Complete wrench set 10-24mm'),
            ('Hardware', 'Tools', 'Pliers', 'Various types of pliers for electrical work'),
            ('Hardware', 'Tools', 'Socket Set', 'Complete socket set with ratchet'),
            ('Hardware', 'Tools', 'Measuring Tape', '25ft steel measuring tape'),
            ('Hardware', 'Tools', 'Level', '48-inch aluminum level'),
            ('Hardware', 'Tools', 'Utility Knife', 'Retractable utility knife'),
            ('Hardware', 'Tools', 'Hand Saw', 'Hand saw for wood cutting'),
            
            ('Hardware', 'Electrical', 'Electrical Wire', 'Different gauges of electrical wires'),
            ('Hardware', 'Electrical', 'Circuit Breaker', 'Various amp circuit breakers'),
            ('Hardware', 'Electrical', 'Electrical Outlet', 'Standard electrical outlets'),
            ('Hardware', 'Electrical', 'Light Switch', 'Light switches and dimmers'),
            ('Hardware', 'Electrical', 'LED Bulb', 'Energy efficient LED bulbs'),
            ('Hardware', 'Electrical', 'Extension Cord', 'Heavy duty extension cords'),
            ('Hardware', 'Electrical', 'Electrical Tape', 'Vinyl electrical tape'),
            ('Hardware', 'Electrical', 'Wire Connectors', 'Various size wire nuts'),
            ('Hardware', 'Electrical', 'Battery', 'AA, AAA, 9V batteries'),
            ('Hardware', 'Electrical', 'Flashlight', 'LED flashlights various sizes'),
            
            ('Hardware', 'Paint', 'Paint Brush Set', 'Professional paint brush set'),
            ('Hardware', 'Paint', 'Paint Roller', 'Paint rollers with frames'),
            ('Hardware', 'Paint', 'Paint Tray', 'Paint trays and liners'),
            ('Hardware', 'Paint', 'Drop Cloth', 'Canvas and plastic drop cloths'),
            ('Hardware', 'Paint', 'Painters Tape', 'Blue painters masking tape'),
            ('Hardware', 'Paint', 'Paint Can', 'Various size paint cans'),
            ('Hardware', 'Paint', 'Spray Paint', 'Spray paint various colors'),
            ('Hardware', 'Paint', 'Paint Thinner', 'Paint thinner and cleaners'),
            ('Hardware', 'Paint', 'Primer', 'Interior/exterior primer'),
            ('Hardware', 'Paint', 'Caulk', 'Silicone and acrylic caulk'),
            
            ('Hardware', 'Plumbing', 'Pipe Wrench', 'Heavy duty pipe wrench'),
            ('Hardware', 'Plumbing', 'Plunger', 'Standard and toilet plungers'),
            ('Hardware', 'Plumbing', 'Pipe Cutter', 'Copper and PVC pipe cutters'),
            ('Hardware', 'Plumbing', 'Pipe Fitting', 'Various pipe fittings and elbows'),
            ('Hardware', 'Plumbing', 'Teflon Tape', 'Thread seal tape'),
            ('Hardware', 'Plumbing', 'Drain Cleaner', 'Chemical drain cleaners'),
            ('Hardware', 'Plumbing', 'Water Heater', 'Electric and gas water heaters'),
            ('Hardware', 'Plumbing', 'Toilet', 'Complete toilet sets'),
            ('Hardware', 'Plumbing', 'Faucet', 'Kitchen and bathroom faucets'),
            ('Hardware', 'Plumbing', 'Pipe Insulation', 'Foam pipe insulation'),
            
            ('Hardware', 'Hardware', 'Nails', 'Various sizes and types of nails'),
            ('Hardware', 'Hardware', 'Screws', 'Wood screws and drywall screws'),
            ('Hardware', 'Hardware', 'Bolts', 'Various size bolts and nuts'),
            ('Hardware', 'Hardware', 'Anchors', 'Wall anchors and toggle bolts'),
            ('Hardware', 'Hardware', 'Hooks', 'Picture hooks and utility hooks'),
            ('Hardware', 'Hardware', 'Chain', 'Various size chains'),
            ('Hardware', 'Hardware', 'Padlock', 'Key and combination padlocks'),
            ('Hardware', 'Hardware', 'Hinge', 'Door and cabinet hinges'),
            ('Hardware', 'Hardware', 'Handle', 'Door and drawer handles'),
            ('Hardware', 'Hardware', 'Bracket', 'Shelf and angle brackets'),
            
            # CONSTRUCTION DEPARTMENT
            ('Construction', 'Materials', 'Lumber', 'Various size lumber 2x4, 2x6 etc'),
            ('Construction', 'Materials', 'Plywood', 'Various thickness plywood sheets'),
            ('Construction', 'Materials', 'Drywall', '4x8 drywall sheets'),
            ('Construction', 'Materials', 'Insulation', 'Fiberglass batt insulation'),
            ('Construction', 'Materials', 'Concrete', 'Concrete mix and bags'),
            ('Construction', 'Materials', 'Rebar', 'Steel rebar various diameters'),
            ('Construction', 'Materials', 'Roofing', 'Roofing shingles and materials'),
            ('Construction', 'Materials', 'Siding', 'Vinyl and wood siding'),
            ('Construction', 'Materials', 'Bricks', 'Red clay bricks'),
            ('Construction', 'Materials', 'Blocks', 'Concrete blocks'),
            
            ('Construction', 'Equipment', 'Wheelbarrow', 'Heavy duty contractor wheelbarrow'),
            ('Construction', 'Equipment', 'Ladder', 'Various size extension ladders'),
            ('Construction', 'Equipment', 'Scaffolding', 'Metal scaffolding sets'),
            ('Construction', 'Equipment', 'Concrete Mixer', 'Electric concrete mixer'),
            ('Construction', 'Equipment', 'Compactor', 'Plate compactor for soil'),
            ('Construction', 'Equipment', 'Generator', 'Portable power generators'),
            ('Construction', 'Equipment', 'Air Compressor', 'Various size air compressors'),
            ('Construction', 'Equipment', 'Jackhammer', 'Electric demolition hammer'),
            ('Construction', 'Equipment', 'Cement Mixer', 'Portable cement mixer'),
            ('Construction', 'Equipment', 'Trencher', 'Ditch digging machine'),
            
            ('Construction', 'Safety', 'Hard Hat', 'Safety hard hat with adjustable strap'),
            ('Construction', 'Safety', 'Safety Glasses', 'Impact resistant safety glasses'),
            ('Construction', 'Safety', 'Work Gloves', 'Leather and fabric work gloves'),
            ('Construction', 'Safety', 'Safety Vest', 'High visibility safety vest'),
            ('Construction', 'Safety', 'Ear Protection', 'Ear muffs and ear plugs'),
            ('Construction', 'Safety', 'Dust Mask', 'Respirators and dust masks'),
            ('Construction', 'Safety', 'Safety Harness', 'Fall protection harness'),
            ('Construction', 'Safety', 'Work Boots', 'Steel toe work boots'),
            ('Construction', 'Safety', 'First Aid Kit', 'Complete first aid kit'),
            ('Construction', 'Safety', 'Fire Extinguisher', 'ABC type fire extinguisher'),
            
            ('Construction', 'Finishing', 'Trim', 'Wood trim and molding'),
            ('Construction', 'Finishing', 'Baseboard', 'Various style baseboards'),
            ('Construction', 'Finishing', 'Crown Molding', 'Decorative crown molding'),
            ('Construction', 'Finishing', 'Flooring', 'Hardwood and laminate flooring'),
            ('Construction', 'Finishing', 'Tile', 'Ceramic and porcelain tiles'),
            ('Construction', 'Finishing', 'Grout', 'Tile grout various colors'),
            ('Construction', 'Finishing', 'Adhesive', 'Construction adhesives'),
            ('Construction', 'Finishing', 'Sealant', 'Silicone and polyurethane sealants'),
            ('Construction', 'Finishing', 'Stain', 'Wood stain various colors'),
            ('Construction', 'Finishing', 'Varnish', 'Polyurethane varnish'),
            
            ('Construction', 'Heavy Equipment', 'Excavator', 'Mini excavator for digging'),
            ('Construction', 'Heavy Equipment', 'Bulldozer', 'Heavy duty bulldozer'),
            ('Construction', 'Heavy Equipment', 'Backhoe', 'Backhoe loader'),
            ('Construction', 'Heavy Equipment', 'Forklift', 'Industrial forklift'),
            ('Construction', 'Heavy Equipment', 'Crane', 'Mobile hydraulic crane'),
            ('Construction', 'Heavy Equipment', 'Loader', 'Front end loader'),
            ('Construction', 'Heavy Equipment', 'Grader', 'Motor grader'),
            ('Construction', 'Heavy Equipment', 'Compactor', 'Vibratory roller compactor'),
            ('Construction', 'Heavy Equipment', 'Dump Truck', 'Heavy duty dump truck'),
            ('Construction', 'Heavy Equipment', 'Concrete Pump', 'Concrete pumping truck'),
        ]
        
        self.cursor.executemany('''
            INSERT INTO products (department, category, name, description)
            VALUES (?, ?, ?, ?)
        ''', products)
        
        # COMPLETE VARIANTS DATA
        variants_data = {
            # HARDWARE - TOOLS (Product ID 1-10) [(Tuples)]
            1: [('Claw Hammer 16oz', 450.00, 25), ('Sledge Hammer 10lb', 850.00, 15), ('Dead Blow Hammer', 650.00, 20)],
            2: [('Cordless Drill 18V', 1200.00, 12), ('Hammer Drill 1/2"', 1800.00, 8), ('Impact Driver Kit', 1500.00, 10)],
            3: [('10-Piece Screwdriver Set', 350.00, 30), ('Magnetic Screwdriver Set', 450.00, 20), ('Precision Screwdriver Set', 280.00, 25)],
            4: [('Combination Wrench Set', 600.00, 18), ('Adjustable Wrench Set', 450.00, 22), ('Ratchet Wrench Set', 750.00, 15)],
            5: [('Slip Joint Pliers', 220.00, 35), ('Needle Nose Pliers', 180.00, 40), ('Locking Pliers', 280.00, 25)],
            6: [('1/4" Drive Socket Set', 550.00, 20), ('1/2" Drive Socket Set', 850.00, 15), ('Metric Socket Set', 680.00, 18)],
            7: [('25ft Steel Tape Measure', 280.00, 30), ('100ft Long Tape', 450.00, 12), ('Laser Distance Meter', 1200.00, 8)],
            8: [('48" Aluminum Level', 380.00, 20), ('24" Torpedo Level', 220.00, 25), ('Digital Level', 550.00, 15)],
            9: [('Retractable Utility Knife', 120.00, 50), ('Heavy Duty Knife', 180.00, 30), ('Safety Cutter', 95.00, 40)],
            10: [('Crosscut Hand Saw', 320.00, 22), ('Hacksaw', 280.00, 25), ('Coping Saw', 190.00, 30)],
            
            # HARDWARE - ELECTRICAL (Product ID 11-20)
            11: [('Copper Wire 2.0mm²', 150.00, 50), ('THHN Wire 12 AWG', 220.00, 35), ('UF Cable 10/2', 380.00, 20)],
            12: [('20A Circuit Breaker', 180.00, 40), ('30A Double Pole Breaker', 250.00, 30), ('50A GFCI Breaker', 450.00, 15)],
            13: [('Duplex Outlet White', 85.00, 60), ('GFCI Outlet', 220.00, 25), ('Weatherproof Outlet', 150.00, 35)],
            14: [('Single Pole Switch', 75.00, 55), ('3-Way Switch', 95.00, 40), ('Dimmer Switch', 180.00, 30)],
            15: [('LED Bulb 9W Warm White', 120.00, 40), ('LED Bulb 12W Cool White', 150.00, 30), ('LED Flood Light 20W', 280.00, 15)],
            16: [('50ft Outdoor Extension Cord', 450.00, 20), ('25ft Heavy Duty Cord', 280.00, 30), ('100ft Contractor Cord', 850.00, 12)],
            17: [('3/4" Electrical Tape', 45.00, 80), ('1" High Voltage Tape', 65.00, 60), ('Rubber Electrical Tape', 85.00, 40)],
            18: [('Wire Connector Assortment', 120.00, 35), ('Weatherproof Connectors', 95.00, 45), ('Large Wire Nuts', 65.00, 55)],
            19: [('AA Batteries 8-pack', 180.00, 50), ('9V Batteries 4-pack', 220.00, 35), ('AAA Batteries 12-pack', 250.00, 40)],
            20: [('LED Flashlight 1000lm', 350.00, 25), ('Headlamp 500lm', 280.00, 30), ('Tactical Flashlight', 450.00, 20)],
            
            # HARDWARE - PAINT (Product ID 21-30)
            21: [('5-Piece Brush Set', 280.00, 30), ('3" Angled Sash Brush', 120.00, 40), ('4" Wall Brush', 150.00, 35)],
            22: [('9" Roller Frame', 85.00, 50), ('18" Extension Pole', 180.00, 25), ('Roller Cover 3/8"', 45.00, 60)],
            23: [('Standard Paint Tray', 65.00, 45), ('Professional Tray', 120.00, 30), ('Disposable Tray Liners', 35.00, 80)],
            24: [('Canvas Drop Cloth 9x12', 280.00, 25), ('Plastic Drop Cloth', 120.00, 40), ('Furniture Cover', 85.00, 35)],
            25: [('Blue Painters Tape 1"', 45.00, 100), ('Green Painters Tape', 55.00, 80), ('Delicate Surface Tape', 65.00, 60)],
            26: [('1-Gallon Paint Can', 450.00, 40), ('5-Gallon Paint Bucket', 1800.00, 15), ('Quart Paint Can', 280.00, 50)],
            27: [('Flat Black Spray Paint', 120.00, 60), ('Gloss White Spray Paint', 120.00, 55), ('Metallic Silver Spray', 150.00, 40)],
            28: [('Paint Thinner 1L', 85.00, 45), ('Mineral Spirits', 95.00, 40), ('Brush Cleaner', 65.00, 50)],
            29: [('White Primer 1-Gallon', 380.00, 30), ('Stain Blocking Primer', 450.00, 25), ('Shellac Primer', 520.00, 20)],
            30: [('Silicone Caulk', 120.00, 60), ('Acrylic Caulk', 95.00, 70), ('Painter\'s Caulk', 85.00, 65)],
            
            # HARDWARE - PLUMBING (Product ID 31-40)
            31: [('14" Pipe Wrench', 850.00, 15), ('18" Pipe Wrench', 1200.00, 12), ('24" Pipe Wrench', 1500.00, 8)],
            32: [('Standard Plunger', 180.00, 40), ('Toilet Plunger', 220.00, 35), ('Force Cup Plunger', 280.00, 25)],
            33: [('Copper Pipe Cutter', 450.00, 20), ('PVC Pipe Cutter', 380.00, 25), ('Tubing Cutter', 320.00, 30)],
            34: [('90° Elbow Fitting', 25.00, 200), ('Tee Fitting', 35.00, 150), ('Coupling Fitting', 20.00, 250)],
            35: [('1/2" Teflon Tape', 25.00, 120), ('3/4" Teflon Tape', 30.00, 100), ('1" Teflon Tape', 35.00, 80)],
            36: [('Liquid Drain Cleaner', 120.00, 45), ('Enzyme Drain Cleaner', 150.00, 35), ('Acid Drain Cleaner', 180.00, 25)],
            37: [('40-Gallon Water Heater', 8500.00, 8), ('50-Gallon Water Heater', 12000.00, 6), ('Tankless Water Heater', 15000.00, 4)],
            38: [('One-Piece Toilet', 4500.00, 10), ('Two-Piece Toilet', 3800.00, 15), ('Smart Toilet', 8500.00, 5)],
            39: [('Kitchen Faucet', 1200.00, 20), ('Bathroom Faucet', 850.00, 25), ('Commercial Faucet', 1800.00, 12)],
            40: [('1/2" Pipe Insulation', 45.00, 100), ('3/4" Pipe Insulation', 55.00, 80), ('1" Pipe Insulation', 65.00, 70)],
            
            # HARDWARE - HARDWARE (Product ID 41-50)
            41: [('Common Nails 2"', 85.00, 200), ('Finish Nails 1-1/2"', 95.00, 180), ('Roofing Nails', 120.00, 150)],
            42: [('Wood Screws #8', 120.00, 180), ('Drywall Screws', 95.00, 200), ('Deck Screws', 150.00, 160)],
            43: [('Hex Bolts 1/4"', 65.00, 220), ('Carriage Bolts', 85.00, 180), ('Lag Bolts', 120.00, 150)],
            44: [('Plastic Wall Anchor', 45.00, 300), ('Toggle Bolt', 65.00, 200), ('Molly Bolt', 85.00, 180)],
            45: [('Picture Hooks', 35.00, 250), ('Utility Hooks', 45.00, 200), ('Heavy Duty Hooks', 65.00, 150)],
            46: [('Proof Coil Chain', 180.00, 80), ('Welded Chain', 220.00, 60), ('Decorative Chain', 280.00, 40)],
            47: [('Combination Padlock', 280.00, 45), ('Keyed Padlock', 220.00, 55), ('Weatherproof Padlock', 350.00, 35)],
            48: [('Butt Hinge 3"', 85.00, 120), ('Piano Hinge', 180.00, 80), ('Concealed Hinge', 120.00, 100)],
            49: [('Door Handle Set', 450.00, 25), ('Drawer Pull', 65.00, 150), ('Cabinet Knob', 45.00, 200)],
            50: [('L-Bracket 3"', 35.00, 180), ('Shelf Bracket', 45.00, 160), ('Angle Bracket', 55.00, 140)],
            
            # CONSTRUCTION - MATERIALS (Product ID 51-60)
            51: [('2x4 Lumber 8ft', 180.00, 100), ('2x6 Lumber 10ft', 280.00, 80), ('4x4 Post 8ft', 320.00, 60)],
            52: [('Plywood 4x8x1/2"', 650.00, 40), ('Plywood 4x8x3/4"', 850.00, 30), ('Marine Plywood 4x8', 1200.00, 20)],
            53: [('Drywall 4x8x1/2"', 320.00, 50), ('Drywall 4x8x5/8" Fire Rated', 450.00, 35), ('Moisture Resistant Drywall', 520.00, 25)],
            54: [('Fiberglass Batt R13', 280.00, 60), ('Fiberglass Batt R19', 380.00, 45), ('Spray Foam Kit', 1200.00, 15)],
            55: [('Portland Cement 40kg', 240.00, 80), ('Quick Setting Cement', 320.00, 50), ('High Strength Concrete Mix', 380.00, 40)],
            56: [('Rebar #3 (10mm)', 180.00, 200), ('Rebar #4 (12mm)', 220.00, 150), ('Rebar #5 (16mm)', 280.00, 100)],
            57: [('Asphalt Shingles 3-tab', 850.00, 30), ('Architectural Shingles', 1200.00, 20), ('Roofing Felt', 280.00, 45)],
            58: [('Vinyl Siding White', 450.00, 35), ('Cedar Siding', 850.00, 25), ('Fiber Cement Siding', 680.00, 30)],
            59: [('Red Clay Brick', 25.00, 500), ('Concrete Brick', 20.00, 600), ('Face Brick', 35.00, 300)],
            60: [('8x8x16 Concrete Block', 45.00, 400), ('4x8x16 Concrete Block', 35.00, 500), ('Lightweight Block', 55.00, 250)],
            
            # CONSTRUCTION - EQUIPMENT (Product ID 61-70)
            61: [('Contractor Wheelbarrow 6cu.ft', 2800.00, 15), ('Masonry Wheelbarrow', 3200.00, 10), ('Poly Wheelbarrow', 2200.00, 20)],
            62: [('Extension Ladder 24ft', 4500.00, 12), ('Step Ladder 6ft', 1200.00, 25), ('Multi-position Ladder', 3800.00, 15)],
            63: [('Frame Scaffolding Set', 18500.00, 8), ('Tube Scaffolding', 22500.00, 6), ('Mobile Scaffold', 12500.00, 10)],
            64: [('Electric Concrete Mixer 5cu.ft', 8500.00, 8), ('Gas Concrete Mixer', 12000.00, 6), ('Portable Mixer', 4500.00, 12)],
            65: [('Plate Compactor', 18500.00, 5), ('Jumping Jack Compactor', 22000.00, 4), ('Vibratory Roller', 45000.00, 3)],
            66: [('Portable Generator 5000W', 18500.00, 10), ('Generator 8000W', 28000.00, 6), ('Inverter Generator', 22000.00, 8)],
            67: [('Air Compressor 20Gal', 8500.00, 12), ('Air Compressor 60Gal', 18500.00, 6), ('Pancake Compressor', 4500.00, 15)],
            68: [('Electric Jackhammer', 12500.00, 8), ('Demolition Hammer', 18500.00, 5), ('Pneumatic Jackhammer', 22000.00, 4)],
            69: [('Portable Cement Mixer', 6800.00, 10), ('Mortar Mixer', 8500.00, 8), ('Twin Shaft Mixer', 25000.00, 3)],
            70: [('Walk-behind Trencher', 45000.00, 4), ('Ride-on Trencher', 85000.00, 2), ('Mini Trencher', 22000.00, 6)],
            
            # CONSTRUCTION - SAFETY (Product ID 71-80)
            71: [('Full Brim Hard Hat', 450.00, 40), ('Standard Hard Hat', 280.00, 60), ('Carbon Fiber Hard Hat', 680.00, 20)],
            72: [('Anti-Fog Safety Glasses', 120.00, 80), ('Wraparound Safety Glasses', 95.00, 100), ('Prescription Safety Glasses', 450.00, 25)],
            73: [('Leather Work Gloves', 180.00, 70), ('Cut Resistant Gloves', 220.00, 45), ('Welding Gloves', 280.00, 35)],
            74: [('Class 2 Safety Vest', 150.00, 60), ('Class 3 Safety Vest', 220.00, 40), ('Surveyor Vest', 180.00, 50)],
            75: [('Electronic Ear Muffs', 450.00, 25), ('Standard Ear Muffs', 220.00, 40), ('Disposable Ear Plugs', 85.00, 100)],
            76: [('N95 Dust Mask', 45.00, 200), ('Half Face Respirator', 680.00, 20), ('P100 Filter', 120.00, 50)],
            77: [('Full Body Harness', 2800.00, 15), ('Construction Harness', 2200.00, 20), ('Roofing Harness', 1800.00, 25)],
            78: [('Steel Toe Work Boots', 1200.00, 30), ('Waterproof Work Boots', 1500.00, 25), ('Composite Toe Boots', 950.00, 35)],
            79: [('50-Piece First Aid Kit', 850.00, 20), ('Vehicle First Aid Kit', 450.00, 30), ('Industrial First Aid Kit', 1200.00, 15)],
            80: [('5lb ABC Fire Extinguisher', 680.00, 25), ('10lb Fire Extinguisher', 950.00, 18), ('20lb Fire Extinguisher', 1500.00, 12)],
            
            # CONSTRUCTION - FINISHING (Product ID 81-90)
            81: [('Pine Trim 1x4', 85.00, 200), ('MDF Trim', 65.00, 250), ('PVC Trim', 95.00, 150)],
            82: [('Pine Baseboard 3-1/4"', 95.00, 180), ('Oak Baseboard', 180.00, 100), ('MDF Baseboard', 75.00, 220)],
            83: [('Crown Molding 3-1/2"', 120.00, 150), ('Polyurethane Crown', 180.00, 100), ('Plaster Crown', 280.00, 60)],
            84: [('Oak Flooring', 850.00, 40), ('Laminate Flooring', 450.00, 60), ('Vinyl Plank Flooring', 380.00, 70)],
            85: [('Ceramic Tile 12x12', 280.00, 120), ('Porcelain Tile', 380.00, 80), ('Mosaic Tile', 450.00, 60)],
            86: [('Sanded Grout', 120.00, 90), ('Unsanded Grout', 95.00, 110), ('Epoxy Grout', 280.00, 45)],
            87: [('Construction Adhesive', 180.00, 70), ('Subfloor Adhesive', 220.00, 50), ('Panel Adhesive', 150.00, 80)],
            88: [('Silicone Sealant', 120.00, 100), ('Polyurethane Sealant', 180.00, 70), ('Acrylic Sealant', 95.00, 120)],
            89: [('Wood Stain Golden Oak', 150.00, 60), ('Dark Walnut Stain', 150.00, 55), ('Natural Stain', 150.00, 65)],
            90: [('Polyurethane Varnish Gloss', 220.00, 45), ('Satin Varnish', 220.00, 50), ('Matte Varnish', 220.00, 48)],
            
            # CONSTRUCTION - HEAVY EQUIPMENT (Product ID 91-100)
            91: [('Mini Excavator 1.5Ton', 850000.00, 2), ('Excavator 8Ton', 1850000.00, 1), ('Compact Excavator', 650000.00, 3)],
            92: [('Crawler Dozer', 2500000.00, 1), ('Wheel Dozer', 2800000.00, 1), ('Mini Dozer', 1200000.00, 2)],
            93: [('Backhoe Loader', 1850000.00, 2), ('Compact Backhoe', 950000.00, 3), ('Industrial Backhoe', 2200000.00, 1)],
            94: [('Forklift 3Ton', 850000.00, 3), ('Rough Terrain Forklift', 1200000.00, 2), ('Electric Forklift', 950000.00, 2)],
            95: [('Mobile Crane 25Ton', 4500000.00, 1), ('Truck Crane', 3800000.00, 1), ('Crawler Crane', 5500000.00, 1)],
            96: [('Wheel Loader', 2200000.00, 2), ('Skid Steer Loader', 850000.00, 4), ('Compact Loader', 650000.00, 3)],
            97: [('Motor Grader', 3500000.00, 1), ('Auto Grader', 4200000.00, 1), ('Compact Grader', 1800000.00, 2)],
            98: [('Vibratory Roller', 1850000.00, 2), ('Pneumatic Roller', 2200000.00, 1), ('Single Drum Roller', 1500000.00, 2)],
            99: [('Dump Truck 10Ton', 2800000.00, 2), ('Articulated Dump Truck', 3500000.00, 1), ('Mini Dump Truck', 1200000.00, 3)],
            100: [('Concrete Pump Truck', 8500000.00, 1), ('Trailer Mounted Pump', 4500000.00, 2), ('Boom Pump', 6500000.00, 1)],
        }
        
        variants = []
        for product_id in range(1, 101):
            if product_id in variants_data:
                for variant_name, price, stock in variants_data[product_id]:
                    variants.append((product_id, variant_name, price, stock))
        
        self.cursor.executemany('''
            INSERT INTO product_variants (product_id, variant_name, price, stock)
            VALUES (?, ?, ?, ?)
        ''', variants)
        
        self.conn.commit()
        print("Database initialized with 100 products and 300 variants!")
    
    def get_products_by_department(self, department):
        self.connect()
        if department == "All":
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                GROUP BY p.id 
                ORDER BY p.department, p.category, p.name
            ''')
        else:
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                WHERE p.department=? 
                GROUP BY p.id 
                ORDER BY p.category, p.name
            ''', (department,))
        return self.cursor.fetchall()
    
    def get_categories_by_department(self, department):
        self.connect()
        if department == "All":
            self.cursor.execute("SELECT DISTINCT category FROM products")
        else:
            self.cursor.execute("SELECT DISTINCT category FROM products WHERE department=?", (department,))
        return [row[0] for row in self.cursor.fetchall()]
    
    def search_products(self, term, department="All"):
        self.connect()
        if department != "All":
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                WHERE (p.name LIKE ? OR p.category LIKE ?) AND p.department=?
                GROUP BY p.id 
                ORDER BY p.category, p.name
            ''', (f'%{term}%', f'%{term}%', department))
        else:
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                WHERE p.name LIKE ? OR p.category LIKE ?
                GROUP BY p.id 
                ORDER BY p.department, p.category, p.name
            ''', (f'%{term}%', f'%{term}%'))
        return self.cursor.fetchall()
    
    def get_products_by_category(self, category, department="All"):
        self.connect()
        if department == "All":
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                WHERE p.category=?
                GROUP BY p.id 
                ORDER BY p.department, p.name
            ''', (category,))
        else:
            self.cursor.execute('''
                SELECT p.*, COUNT(pv.id) as variant_count 
                FROM products p 
                LEFT JOIN product_variants pv ON p.id = pv.product_id 
                WHERE p.department=? AND p.category=?
                GROUP BY p.id 
                ORDER BY p.name
            ''', (department, category))
        return self.cursor.fetchall()
    
    def get_product_variants(self, product_id):
        self.connect()
        self.cursor.execute('SELECT * FROM product_variants WHERE product_id = ? ORDER BY variant_name', (product_id,))
        return self.cursor.fetchall()
    
    def add_sale(self, receipt_no, customer_name, total_amount, payment_amount, change_amount, date, items):
        self.connect()
        self.cursor.execute('INSERT INTO sales VALUES (NULL,?,?,?,?,?,?,?)', 
        (receipt_no, customer_name, total_amount, payment_amount, change_amount, date, items))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def update_stock(self, variant_id, quantity):
        self.connect()
        self.cursor.execute('UPDATE product_variants SET stock = stock - ? WHERE id = ?', 
        (quantity, variant_id))
        self.conn.commit()
    
    def get_all_products_admin(self):
        self.connect()
        self.cursor.execute('''
            SELECT p.id, p.department, p.category, p.name, p.description, 
                   COUNT(pv.id) as variant_count 
            FROM products p 
            LEFT JOIN product_variants pv ON p.id = pv.product_id 
            GROUP BY p.id 
            ORDER BY p.department, p.category, p.name
        ''')
        return self.cursor.fetchall()
    
    def add_product(self, department, category, name, description):
        self.connect()
        self.cursor.execute('INSERT INTO products (department, category, name, description) VALUES (?, ?, ?, ?)', 
        (department, category, name, description))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def add_variant(self, product_id, variant_name, price, stock):
        self.connect()
        self.cursor.execute('INSERT INTO product_variants (product_id, variant_name, price, stock) VALUES (?, ?, ?, ?)',
        (product_id, variant_name, price, stock))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def update_variant(self, variant_id, variant_name, price, stock):
        self.connect()
        self.cursor.execute('UPDATE product_variants SET variant_name=?, price=?, stock=? WHERE id=?',
        (variant_name, price, stock, variant_id))
        self.conn.commit()
    
    def delete_variant(self, variant_id):
        self.connect()
        self.cursor.execute('DELETE FROM product_variants WHERE id = ?', (variant_id,))
        self.conn.commit()
    
    def delete_product(self, product_id):
        self.connect()
        self.cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
        self.conn.commit()
    
    def get_sales_history(self):
        self.connect()
        self.cursor.execute('SELECT id, receipt_no, customer_name, total_amount, date FROM sales ORDER BY date DESC')
        return self.cursor.fetchall()
    
    def get_sale_by_receipt(self, receipt_no):
        self.connect()
        self.cursor.execute('SELECT * FROM sales WHERE receipt_no = ?', (receipt_no,))
        return self.cursor.fetchone()
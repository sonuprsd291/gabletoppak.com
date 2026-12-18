"""Three water portfolio pages under /water-in-gabletop-pak/: packaged drinking, natural mineral, alkaline.

Facts come from the live site (plants, sizes, carton make-up, lead time). Anything the client has not
confirmed yet (licence numbers, mineral source, alkaline plant, pH report) is a TODO() placeholder.
build.py lists every placeholder after each build; none may go live.
"""

IMG = "/assets/img/cartons/"
PARENT = {"name": "Water in Gable Top Pak", "url": "/water-in-gabletop-pak/"}
CARTON = "74% FSC-certified paperboard, 21% polyethylene, 5% aluminium. BPA-free."
LEAD = "Typically 3 to 5 weeks from artwork approval"


# False = live-safe: each placeholder shows its neutral public text instead of a yellow mark.
# True = review mode: shows [TO CONFIRM: ...] marks (owner's preview). build.py lists PENDING either way.
SHOW_TODO = False
PENDING = []


def TODO(what, public="Shared with your quote"):
    PENDING.append(what)
    return f'<mark class="todo">[TO CONFIRM: {what}]</mark>' if SHOW_TODO else public


def facts(title_id, heading, rows, note=""):
    body = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)
    note_html = f'<p class="lede" style="max-width:40em;margin-top:clamp(14px,1.6vw,22px)">{note}</p>' if note else ""
    return f"""
  <section class="band band--paper2" aria-labelledby="{title_id}">
    <p class="eyebrow">At a glance</p>
    <h2 id="{title_id}" data-split>{heading}</h2>
    <div class="tablewrap" data-reveal>
      <table class="compare compare--plain">
        <tbody>{body}</tbody>
      </table>
    </div>{note_html}
  </section>"""


PACKAGED = {
    'slug': '/packaged-water-in-carton/',
    'parent': PARENT,
    'title': 'Customised Packaged Drinking Water in Cartons | Gable Top Pak',
    'desc': 'Customised packaged drinking water: IS 14543 water filled at our own plants into cartons printed '
            'with your brand. 250 to 750 ml, from 10,000 cartons.',
    'name': 'Packaged drinking water',
    'crumb': 'Packaged water in carton',
    'flood': '#0e9fd8', 'flood2': '#0a7eb0', 'ink': '#ffffff',
    'cartons': 'aqua,restaurant,fest',
    'kicker': 'Water / Packaged drinking water',
    'h1': 'Customised packaged drinking water, in your carton',
    'word': 'Packaged',
    'lede': 'Packaged drinking water in carton bottles printed with your brand, for hotels, offices, events '
            'and retail. Purified water, filled at our plants in Hyderabad, Bangalore and Coimbatore, in '
            '250, 330, 500 and 750 ml.',
    'answer_q': 'What is packaged drinking water in a carton?',
    'answer': 'Packaged drinking water in a carton is purified water, treated through filtration and '
              'mineralisation stages, filled into a paperboard gable top carton bottle with a resealable '
              'cap. In India, packaged drinking water is made to the BIS standard IS 14543 and sold under '
              'an FSSAI licence. As a packaged drinking water supplier we fill it at our own plants, print '
              'your brand on all four panels and plan delivery to your sites. To serve it under your own '
              'name, see our <a href="/white-label-carton-water/">white label water service</a>.',
    'image': IMG + 'aqua-veda-packaged-drinking-water-carton.webp',
    'range_title': 'Where packaged drinking water in carton works best',
    'range': [('Hotel rooms and banquets',
               'Room water, minibar and banquet tables, with the hotel name on every carton.',
               IMG + 'banquet-water-carton.webp', 'Hotel banquet packaged drinking water carton', '#2f6e5f',
               '/white-label-carton-water-for-hotels/'),
              ('Offices and meetings',
               'Packaged drinking water for the office, conference rooms and client visits, carrying your logo.',
               IMG + 'conference-water-carton.webp', 'Conference packaged drinking water carton', '#2c4592',
               '/white-label-carton-water-for-corporate/'),
              ('Events and sport',
               'Packaged drinking water for events, races and expos, with the event name and a QR code.',
               IMG + 'fest-water-carton.webp', 'Festival packaged drinking water carton', '#ff9cc6',
               '/white-label-carton-water-for-events/'),
              ('Your own water brand',
               'Launch branded packaged drinking water for retail without building a plant.',
               IMG + 'aqua-veda-packaged-drinking-water-carton.webp', 'Branded packaged drinking water carton', '#0e9fd8',
               '/contract-manufacturing/')],
    'steps_title': 'How a packaged drinking water order runs',
    'steps': [['Share the use and volume',
               'Tell us where the water will be served or sold, the carton size, the quantity and the delivery '
               'city. For recurring supply, share the expected monthly usage.'],
              ['Approve the artwork and pack text',
               'Check your brand, the product information and any QR links on the print proof before printing.'],
              ['Confirm filling and delivery',
               'We name the plant that fills your order and agree the delivery schedule. Bulk and repeat orders '
               'are planned against confirmed quantities.']],
    'sizes': [250, 330, 500, 750],
    'sizes_title': 'Packaged drinking water carton sizes',
    'pre_extra': facts('facts-title', 'Packaged drinking water <em>specification</em>', [
        ('Water', 'Packaged drinking water, purified through filtration and mineralisation stages'),
        ('Indian standard', 'IS 14543 (BIS)'),
        ('BIS licence', TODO('BIS CM/L licence number for IS 14543, per plant')),
        ('FSSAI licence', TODO('FSSAI licence number, per plant')),
        ('Filled in', 'Hyderabad (Telangana), Bangalore (Karnataka), Coimbatore (Tamil Nadu)'),
        ('Carton sizes', '250, 330, 500 and 750 ml'),
        ('Carton', CARTON),
        ('First delivery', LEAD),
    ]),
    'extra': 'water_map',
    'no_stat': True,
    'closing': 'Packaged drinking water, <em>with your name on it.</em>',
    'faq': [['Are you a packaged drinking water supplier or a manufacturer?',
             'Both. We fill packaged drinking water at our own plants and supply it in cartons printed with your '
             'brand. If you want to sell your own water brand, see <a href="/contract-manufacturing/">water '
             'contract manufacturing</a>.'],
            ['Is packaged drinking water safe to drink?',
             'Packaged drinking water sold in India must meet the BIS standard IS 14543 and be produced under an '
             'FSSAI licence. Ask for the licence details of the plant that fills your order with your quote.'],
            ['How is water packaged in paper cartons?',
             'The carton is a layered pack: printed paperboard outside, with polyethylene and aluminium barrier '
             'layers inside that hold the water and protect it from light. The water is filled, the gable top is '
             'sealed and a screw cap closes the spout.'],
            ['Is packaged drinking water in a carton eco friendly?',
             'Our cartons are mostly paperboard (74% FSC-certified), with 21% polyethylene and 5% aluminium. They '
             'are designed for recycling where carton collection exists. They are not plastic-free or '
             'biodegradable, and we do not describe them that way.'],
            ['What is the packaged drinking water price per carton?',
             'The price depends on carton size, quantity, number of artworks and delivery location. Larger runs per '
             'design lower the cost per carton. Send your numbers and your <a href="/get-a-quote/">quote</a> gives '
             'the price for your order.'],
            ['Can I place a bulk order for an office or an event?',
             'Yes. Share the quantity, size, delivery address and date. See <a href="/white-label-carton-water-for-'
             'corporate/">office water</a> and <a href="/white-label-carton-water-for-events/">event water</a> for '
             'what to print on the carton.'],
            ['Do you supply packaged drinking water near me?',
             'We fill in Hyderabad, Bangalore and Coimbatore and deliver beyond those cities. See our <a href="/'
             'white-label-water-bottles-bengaluru/">Bengaluru</a> and <a href="/white-label-water-bottles-hyderabad/">'
             'Hyderabad</a> pages, or tell us your city in the quote.'],
            ['What is the minimum order for customised packaged drinking water?',
             'Orders start at 10,000 cartons per design for hotels, offices and events. A retail water brand of '
             'your own starts at 1,00,000 cartons; see <a href="/contract-manufacturing/">contract '
             'manufacturing</a>. Your quote confirms the exact minimum for the size and number of artworks.'],
            ['How long does the first order take?',
             'First delivery typically takes 3 to 5 weeks from artwork approval, depending on the quantity and the '
             'delivery plan.']],
    'product_desc': 'Packaged drinking water (IS 14543) filled in resealable paperboard gable top cartons printed '
                    'with your brand, in 250, 330, 500 and 750 ml.',
}

MINERAL = {
    'slug': '/natural-mineral-water-in-carton/',
    'parent': PARENT,
    'title': 'Private Label Natural Mineral Water in Cartons | Gable Top Pak',
    'desc': 'Private label natural mineral water from the Himalayan foothills, filled at our Panchkula plant '
            'into cartons printed with your brand. 250 to 600 ml.',
    'name': 'Natural mineral water',
    'crumb': 'Natural mineral water in carton',
    'flood': '#4f97c4', 'flood2': '#2f6f99', 'ink': '#ffffff',
    'cartons': 'nice,baMin,hotel',
    'kicker': 'Water / Natural mineral water',
    'h1': 'Private label natural mineral water. <em>Filled for your brand.</em>',
    'word': 'Mineral',
    'lede': 'Natural mineral water from the foothills of the Himalayas, filled at our Panchkula plant into '
            'carton bottles printed with your name. For hotels, weddings, corporate gifting and premium '
            'retail, in 250, 330, 500 and 600 ml.',
    'answer_q': 'How is private label mineral water different from a mineral water brand?',
    'answer': 'Most mineral water companies sell their own brand in PET bottles. We fill natural mineral water '
              'into gable top cartons printed with <em>your</em> brand, so the water carries your name and the '
              'carton gives you four panels to print. Natural mineral water in India is made to the BIS '
              'standard IS 13428: it comes from a recognised underground source and keeps its natural mineral '
              'content. Ours is filled at our plant in Panchkula, Haryana. For a branded supply programme, see '
              'our <a href="/white-label-carton-water/">white label water service</a>.',
    'image': IMG + 'boxed-aqua-mineral-water-carton.webp',
    'range_title': 'Who orders natural mineral water in carton',
    'range': [('Hotels and resorts',
               'Mineral water for hotels: rooms, restaurants and spas, printed with the property name.',
               IMG + 'hotel-water-carton-v2.webp', 'Hotel natural mineral water carton', '#9cc1ae',
               '/white-label-carton-water-for-hotels/'),
              ('Weddings',
               'A 250 ml mineral water carton with the couple\'s names, monogram and date.',
               IMG + 'welcome-water-carton.webp', 'Wedding welcome mineral water carton', '#c8ad7c',
               '/white-label-carton-water-for-weddings/'),
              ('Corporate gifting',
               'Branded mineral water for offices, conferences and client gifting.',
               IMG + 'corporate-water-carton-v2.webp', 'Corporate mineral water carton', '#8fa3d9',
               '/white-label-carton-water-for-corporate/'),
              ('Your own mineral water brand',
               'Launch a premium mineral water brand in a carton, filled at our plant.',
               IMG + 'private-label-water-carton.webp', 'Natural mineral water carton for a new brand',
               '#7cc3d3', '/contract-manufacturing/')],
    'steps_title': 'How a natural mineral water order runs',
    'steps': [['Share the use and volume',
               'Tell us where the water will be served or sold, the carton size, quantity and delivery city.'],
              ['Approve the artwork and label text',
               'Check your brand, the mineral composition panel and QR links on the print proof.'],
              ['Confirm filling and delivery',
               'The water is filled in Panchkula, Haryana. We agree the dispatch date and delivery plan with you.']],
    'sizes': [250, 330, 500, 600],
    'sizes_title': 'Mineral water carton sizes',
    'pre_extra': facts('facts-title', 'Natural mineral water <em>specification</em>', [
        ('Water', 'Natural mineral water from the foothills of the Himalayas'),
        ('Source', TODO('name and location of the mineral water source')),
        ('Mineral composition', TODO('typical mineral analysis (TDS, calcium, magnesium, pH) from the lab report')),
        ('Indian standard', 'IS 13428 (BIS)'),
        ('BIS licence', TODO('BIS CM/L licence number for IS 13428')),
        ('FSSAI licence', TODO('FSSAI licence number for the Panchkula plant')),
        ('Filled in', 'Panchkula, Haryana'),
        ('Carton sizes', '250, 330, 500 and 600 ml'),
        ('Carton', CARTON),
        ('First delivery', LEAD),
    ]),
    'extra': 'water_map',
    'no_stat': True,
    'closing': 'Himalayan mineral water. <em>Your carton.</em>',
    'faq': [['Is carton mineral water real natural mineral water?',
             'Yes. It is natural mineral water made to IS 13428, filled at our Panchkula plant. The carton changes '
             'the pack, not the water.'],
            ['Where does your natural mineral water come from?',
             'From the foothills of the Himalayas, filled in Panchkula, Haryana.'
             + TODO('source name and location', '').join([' Source: ', '.'] if SHOW_TODO else ['', ''])],
            ['What is the mineral water carton price?',
             'The price depends on carton size, quantity, number of artworks and delivery location. Larger runs per '
             'design lower the cost per carton. Send your numbers and your <a href="/get-a-quote/">quote</a> gives '
             'the price for your order.'],
            ['Do you make a 250 ml mineral water carton?',
             'Yes. Natural mineral water comes in 250, 330, 500 and 600 ml cartons. The 250 ml size suits weddings, '
             'events and meeting tables.'],
            ['Is a mineral water box the same as a carton?',
             'People often say "mineral water box" for a case of bottles. Our carton is the bottle itself: a '
             'paperboard gable top pack with a screw cap. Cartons are packed in shipper cases for delivery.'],
            ['Do you supply mineral water for hotels in bulk?',
             'Yes. Hotels order natural mineral water in cartons printed with the property name for rooms, '
             'restaurants and banquets. See <a href="/white-label-carton-water-for-hotels/">hotel water</a>.'],
            ['Can I start my own mineral water brand?',
             'Yes. We fill the water and print your design, so you need no plant of your own. See <a href="/'
             'contract-manufacturing/">water contract manufacturing</a>.'],
            ['How long does the first order take?',
             'First delivery typically takes 3 to 5 weeks from artwork approval, depending on the quantity and the '
             'delivery plan.']],
    'product_desc': 'Natural mineral water (IS 13428) from the Himalayan foothills, filled in Panchkula into '
                    'resealable paperboard gable top cartons printed with your brand, in 250, 330, 500 and 600 ml.',
}

ALKALINE = {
    'slug': '/alkaline-water-in-carton/',
    'parent': PARENT,
    'title': 'Private Label Alkaline Water Supplier | Gable Top Pak',
    'desc': 'Private label alkaline water in cartons printed with your brand, for retail, gyms, spas and '
            'resorts. 250 to 750 ml, from 10,000 cartons. Request a quote.',
    'name': 'Alkaline water',
    'crumb': 'Alkaline water in carton',
    'flood': '#6b5b95', 'flood2': '#4e4173', 'ink': '#ffffff',
    'cartons': 'akPurple,akPh,spa',
    'kicker': 'Water / Alkaline water',
    'h1': 'Private label alkaline water for your brand',
    'word': 'Alkaline',
    'lede': 'Alkaline water in carton bottles printed with your brand, for premium retail, gyms, spas and '
            'resorts. Choose alkaline or naturally alkaline water, in 250, 330, 500 and 750 ml.',
    'answer_q': 'What is alkaline water, and what is naturally alkaline water?',
    'answer': 'Alkaline water has a pH above 7. Most alkaline water is purified water with minerals added to '
              'lift the pH. Naturally alkaline water is alkaline at the source, from the minerals it gathers '
              'underground, with nothing added or adjusted. We supply either in gable top cartons printed with '
              'your name, filled at a licensed plant that your quote names. To serve it under your brand, see '
              'our <a href="/white-label-carton-water/">white label water service</a>.',
    'image': IMG + 'alkind-lavender-alkaline-water-carton.webp',
    'range_title': 'Alkaline or naturally alkaline: choose your water',
    'range': [('Alkaline water',
               'Purified water with minerals added to lift the pH above neutral. A consistent pH, batch to batch.',
               IMG + 'alkind-lavender-alkaline-water-carton.webp', 'Alkaline water carton', '#9b8fc4', ''),
              ('Naturally alkaline water',
               'Alkaline at the source, from the minerals it gathers underground. Nothing added, nothing adjusted.',
               IMG + 'alkind-naturally-alkaline-water-carton.webp', 'Naturally alkaline water carton', '#2c2433', ''),
              ('Spas and resorts',
               'Alkaline water for spas, wellness rooms and resort villas, printed with the property name.',
               IMG + 'spa-water-carton.webp', 'Spa alkaline water carton', '#5a8f86',
               '/white-label-carton-water-for-hotels/'),
              ('Your own alkaline water brand',
               'Private label alkaline water for retail and gyms, without building a plant.',
               IMG + 'klyn-naturally-alkaline-water-carton.webp', 'Private label alkaline water carton', '#2c2433',
               '/white-label-carton-water/')],
    'steps_title': 'How an alkaline water order runs',
    'steps': [['Choose the water and size',
               'Tell us alkaline or naturally alkaline, the carton size, quantity and the market you sell or serve in.'],
              ['Approve the artwork and label text',
               'Check your brand, the pH line and QR links on the print proof. Print only claims your lab report and '
               'FSSAI labelling rules allow.'],
              ['Confirm filling and delivery',
               'We name the plant nearest your market and agree the delivery schedule.']],
    'sizes': [250, 330, 500, 750],
    'sizes_title': 'Alkaline water carton sizes',
    'pre_extra': facts('facts-title', 'Alkaline water <em>specification</em>', [
        ('Water', 'Alkaline water (minerals added) or naturally alkaline water (alkaline at the source)'),
        ('pH', TODO('pH range for each water, from the lab report')),
        ('Naturally alkaline source', TODO('source name and location, plus lab pH report')),
        ('Filled in', TODO('plant that fills alkaline water', 'Ask us for the plant nearest your market')),
        ('FSSAI licence', TODO('FSSAI licence number for the alkaline plant')),
        ('Carton sizes', '250, 330, 500 and 750 ml'),
        ('Carton', CARTON),
        ('First delivery', LEAD),
    ]),
    'extra': 'water_map',
    'no_stat': True,
    'closing': 'Alkaline water. <em>Your brand.</em>',
    'faq': [['Are you an alkaline water manufacturer?',
             'We make the cartons and supply private label alkaline water for other brands. Your quote names the '
             'licensed plant that fills your order, with its FSSAI licence and a lab pH report. To drink our own water, try <a href="https://kevalaniru.com/">Kevala Niru</a>.'],
            ['Can I launch a private label alkaline water brand?',
             'Yes. We arrange the filling and print your design, so you need no plant of your own. See <a href="/'
             'white-label-carton-water/">white label water</a> to serve it, or <a href="/contract-manufacturing/">'
             'contract manufacturing</a> to sell it.'],
            ['What is the alkaline water bottle price?',
             'The price depends on the water (alkaline or naturally alkaline), carton size, quantity, number of '
             'artworks and delivery location. Send your numbers and your <a href="/get-a-quote/">quote</a> gives '
             'the price for your order.'],
            ['What is the difference between alkaline and naturally alkaline water?',
             'Alkaline water has minerals added to raise the pH. Naturally alkaline water is alkaline at the '
             'source, with nothing added. Both have a pH above 7; the pack states the pH from the lab report.'],
            ['Which alkaline water sizes do you fill?',
             'Alkaline water comes in 250, 330, 500 and 750 ml cartons. Larger sizes suit gyms and retail; 250 ml '
             'suits spa rooms and events.'],
            ['Where is alkaline water filled?',
             'At the plant nearest your market. Your quote names the filling site for your order.'],
            ['Can I print health claims on alkaline water?',
             'Print only what your lab report supports and FSSAI labelling rules allow. We check the pack text with '
             'you before printing.'],
            ['How long does the first order take?',
             'First delivery typically takes 3 to 5 weeks from artwork approval, depending on the quantity and the '
             'delivery plan.']],
    'product_desc': 'Alkaline and naturally alkaline water filled in resealable paperboard gable top cartons printed '
                    'with your brand, in 250, 330, 500 and 750 ml.',
}

WATER_TYPES = [PACKAGED, MINERAL, ALKALINE]

"""Data and template for the application pages and the three water-type pages (src/water_types.py). Facts come from the existing gabletoppak.com pages."""

APPLICATIONS = [{'slug': '/water-in-gabletop-pak/',
  'title': 'Paper Water Bottle & Gable Top Carton Water | Gable Top Pak',
  'desc': 'Paper water bottles filled with mineral, drinking or alkaline water under your brand. '
          '250 to 750 ml cartons, filled in India. See what drives the price.',
  'name': 'Water',
  'crumb': 'Water in Gable Top Pak',
  'flood': '#0e9fd8',
  'flood2': '#0a7eb0',
  'ink': '#ffffff',
  'cartons': 'hotel,wedding,corporate',
  'kicker': 'Application 01 / Water',
  'h1': 'Paper water bottles: gable top carton water for your brand',
  'word': 'Water',
  'lede': 'Mineral, drinking or alkaline water in resealable paper carton bottles for '
          'hotels, restaurants, events and retail brands. Choose the water type and size, then put your identity across '
          'four printable panels.',
  'answer_q': 'What is a paper water bottle?',
  'answer': 'A paper water bottle is gable top carton water: drinking water packed in a paperboard bottle with a folded, '
            'roof-shaped top and a resealable cap. Our carton bottles contain 74% FSC-certified '
            'paperboard, 21% polyethylene and 5% aluminium. The inner and barrier layers hold the '
            'water and help protect it from light and moisture. Explore the range below, then use '
            'our <a href="/white-label-carton-water/">white label water service</a> for design, '
            'sourcing, filling and delivery under your own brand.',
  'image': '/assets/img/cartons/hotel-water-carton-v2.webp',
  'range_title': 'Gable top carton water: choose the water, then the pack',
  'range': [('Natural mineral water',
             'Natural mineral water from the foothills of the Himalayas. Compare the specification '
             'and filling site of each water before you choose one for your brand.',
             '/assets/img/cartons/nice-water-natural-mineral-water-carton.webp',
             'Nice Water natural mineral water carton',
             '#4f97c4', '/natural-mineral-water-in-carton/'),
            ('Packaged drinking water',
             'Water purified through filtration and mineralisation stages. We confirm the product '
             'specification and production plan for your market.',
             '/assets/img/cartons/aqua-veda-packaged-drinking-water-carton.webp',
             'Aqua Veda packaged drinking water carton',
             '#0e9fd8', '/packaged-water-in-carton/'),
            ('Alkaline water',
             'Purified water with minerals added to lift the pH above neutral, for gyms, spas, '
             'resorts and premium retail.',
             '/assets/img/cartons/spa-water-carton.webp',
             'Alkaline water in a printed gable top carton',
             '#5a8f86', '/alkaline-water-in-carton/'),
            ('Naturally alkaline water',
             'Alkaline at the source, from the minerals it gathers underground. Nothing added, '
             'nothing adjusted.',
             '/assets/img/cartons/klyn-naturally-alkaline-water-carton.webp',
             'Klyn naturally alkaline water carton',
             '#2c2433', '/alkaline-water-in-carton/')],
  'steps_title': 'Plan your branded carton bottle water',
  'steps': [['Define the use',
             'Tell us whether the cartons are for hotel rooms, restaurant tables, events or '
             'retail. Share the size, quantity and required delivery city.'],
            ['Approve water and artwork',
             'Review the available water specifications, carton bottle format and design. Check '
             'your brand details, QR links and product information before printing.'],
            ['Confirm filling and supply',
             'Agree the production site, order quantity and receiving arrangements. For a defined '
             'production brief, explore our <a href="/contract-manufacturing/">water contract '
             'manufacturing service</a>.']],
  'sizes': [250, 330, 500, 600, 750],
  'pre_extra': (
      '<section class="qa" aria-labelledby="tetra-title">'
      '<h2 id="tetra-title" data-split>Looking for water in tetra pack? Here is how our carton compares</h2>'
      '<p class="answer" data-reveal>Many people call any drinking-water carton a &ldquo;tetra pack&rdquo;. '
      'Tetra Pak is the brand name of cartons made by the Tetra Pak company. Gable Top Pak cartons are our own: '
      'gable top paper cartons of 74% FSC-certified paperboard with a resealable cap, which we make and fill with '
      'mineral, drinking or alkaline water at our own plants. If you searched for water in a tetra pack for your '
      'hotel, event or brand, this is the same kind of pack, a paperboard-based carton in place of a plastic bottle, '
      'printed with your name. For the technical differences, read our guide to '
      '<a href="/aseptic-tetra-pak-vs-non-aseptic-gable-top-choosing-the-right-carton-for-your-needs/">aseptic '
      'brick cartons and gable top cartons</a>.</p>'
      '<p class="mono" style="opacity:.7;font-size:12px;margin-top:12px">Tetra Pak is a registered trademark of '
      'Tetra Laval. Gable Top Pak is not connected with Tetra Pak.</p>'
      '</section>'),
  'range_after': ('<p class="lede" style="margin-top:28px" data-reveal>Explore our water portfolio: '
                  '<a href="/packaged-water-in-carton/">packaged drinking water in carton</a>, '
                  '<a href="/natural-mineral-water-in-carton/">natural mineral water in carton</a> and '
                  '<a href="/alkaline-water-in-carton/">alkaline water in carton</a>. Each page shows the '
                  'specification, filling plant and sizes.</p>'),
  'extra': 'water_map',
  'stat': ('9.3 Mt',
           'India emits about 9.3 million tonnes of plastic pollution a year, around a fifth of '
           'the global total.',
           'Cottom et al., Nature, 2024',
           'https://www.nature.com/articles/s41586-024-07758-6'),
  'closing': 'Your water. Your brand. <em>Your carton bottle.</em>',
  'faq': [['What is a paper carton bottle for water?',
           'A paper carton bottle is a paperboard gable top pack with a resealable cap. The carton '
           'panels carry the print, while the inner and barrier layers hold and protect the water. '
           'It is not made entirely from paper.'],
          ['Which water types can I choose?',
           'Our range includes <a href="/natural-mineral-water-in-carton/">natural mineral water</a>, '
           '<a href="/packaged-water-in-carton/">packaged drinking water</a>, and '
           '<a href="/alkaline-water-in-carton/">alkaline and naturally alkaline water</a>. '
           'Your quote confirms the water specification and filling site for your size and order.'],
          ['Which sizes are shown on this page?',
           'Packaged drinking water comes in 250, 330, 500 and 750 ml, and natural mineral water in 250, 330, 500 and 600 ml. Pick '
           'the size by how the water will be served, then lock the water and pack combination '
           'before ordering.'],
          ['Can I sell or serve carton water under my own brand?',
           'Yes. Use our <a href="/white-label-carton-water/">white label water service</a> for '
           'branded hospitality or event supply, or <a href="/contract-manufacturing/">start your '
           'own water brand</a> to sell.'],
          ['What information helps me choose the water packaging?',
           'Share the intended use, water type, preferred size, expected quantity, artwork status '
           'and delivery location. For an event, include the serving date; for recurring supply, '
           'include the expected usage.'],
          ['Are paper carton bottles recyclable or plastic-free?',
           'Our cartons contain 74% FSC-certified paperboard, 21% polyethylene and 5% aluminium, '
           'and are BPA-free. They are designed for recycling where carton collection and '
           'processing are available. They should not be described as entirely plastic-free or '
           'biodegradable.'],
          ['What affects the price of a paper water bottle?',
           'Five things set the price: water type, carton size, quantity, number of artworks and '
           'delivery location. Larger runs per design lower the cost per carton. Share your numbers '
           'and your <a href="/get-a-quote/">quote</a> gives the price for your order.'],
          ['Can I launch my own paper water bottle brand?',
           'Yes. We print your design on the carton and fill it with the water you choose, so you '
           'need no plant of your own. See <a href="/white-label-carton-water/">white label water '
           'bottles</a> to serve it, or <a href="/contract-manufacturing/">contract manufacturing</a> '
           'to sell it.'],
          ['Is your water in a tetra pack?',
           'Not in a Tetra Pak-brand carton. &ldquo;Tetra pack&rdquo; is often used for any drinking-water '
           'carton. Ours is a Gable Top Pak: a gable top paper carton with a resealable cap that we make and fill '
           'at our own plants, printed with your brand. Tetra Pak is a trademark of Tetra Laval and is not '
           'connected with Gable Top Pak.'],
          ['Who makes water in paper cartons in India?',
           'Gable Top Pak fills natural mineral, packaged drinking and alkaline water in gable top '
           'paper cartons, filled at four plants in India: Panchkula, Hyderabad, Bangalore and Coimbatore. '
           'The cartons carry your brand on all four sides, for hotels, restaurants, events and new '
           'water brands. Our own drinking water brand, Kevala Niru, is filled in the same cartons.'],
          ['Do hotels in India use carton water?',
           'Yes. Hotels use branded carton water in rooms, banquets, spas and meetings, with the '
           'hotel name and design printed on the carton instead of a generic plastic bottle. See '
           '<a href="/white-label-carton-water-for-hotels/">carton water for hotels</a> for sizes '
           'and how hotel orders work.'],
          ['Where will my water be filled?',
           'The production site depends on your water type, available capacity and delivery '
           'market. Your quote names the filling site for your order.'],
          ['How long does a first branded water order take?',
           'First delivery typically takes 3 to 5 weeks from artwork approval, depending on the '
           'order and delivery plan. Allow separate time for the design and product brief, and '
           'confirm the schedule with the team.'],
          ['Where can I buy carton water to drink?',
           'This page is for businesses that want carton water under their own name. To drink it '
           'yourself, try <a href="https://kevalaniru.com/">Kevala Niru</a>, our own premium '
           'drinking water brand.']],
  'product_desc': 'Resealable paperboard gable top carton bottles for natural mineral, packaged '
                  'drinking and alkaline water, printed under your own brand. Water sizes shown '
                  'are 250 ml, 330 ml, 500 ml, 600 ml and 750 ml.'},
 {'slug': '/edible-oil-in-gabletop-pak/',
  'title': 'Edible Oil Packaging & Filling in Cartons | Gable Top Pak',
  'desc': 'Edible oil packaging for oil brands: send your oil, we print your cartons and fill them. '
          '250 ml to 1 litre for cold-pressed, mustard and coconut oil.',
  'name': 'Edible oil',
  'crumb': 'Edible oil in Gable Top Pak',
  'flood': '#f2c11d',
  'flood2': '#dca607',
  'ink': '#141109',
  'cartons': 'mustard,sesame,lemon',
  'kicker': 'Application 03 / Edible oil',
  'h1': 'Edible oil packaging in cartons, filled for your brand',
  'word': 'Oil',
  'lede': 'For cold-pressed, mustard, sesame, sunflower and coconut oil brands. You supply the oil; '
          'we print your design on opaque paperboard cartons, then fill, seal and pack them on our '
          'own gable top lines. Orders start at 1,00,000 cartons.',
  'answer_q': 'What should edible oil carton packaging protect?',
  'answer': 'Edible oil carton packaging needs to limit exposure to light and support the product '
            'through filling, storage and use, because light and air speed up rancidity. An opaque '
            'gable top carton keeps light out, its laminated layers keep the oil off the '
            'paperboard, and a resealable spout closes the pack between uses. That matters most '
            'for cold-pressed and wood-pressed oils, which are sold on freshness and flavour. You '
            'send the oil in bulk; we print the cartons, fill them on our own lines and pack them '
            'for dispatch.',
  'image': '/assets/img/cartons/mustard-oil-gable-top-carton-v2.webp',
  'range_title': 'Cold-pressed, mustard and coconut oil packaging in cartons',
  'range': [('Mustard oil',
             'Kachi ghani and cold-pressed mustard oil is bought for its pungency and colour. An '
             'opaque carton keeps light off the oil on the shop shelf and in the kitchen, and the '
             'four printed sides carry your origin story, pressing method and FSSAI details.',
             '/assets/img/cartons/mustard-oil-gable-top-carton-v2.webp',
             'Mustard oil gable top carton',
             '#f2c11d'),
            ('Sesame oil',
             'Cold-pressed and wood-pressed sesame (gingelly) oil for premium kitchens: a carton '
             'that looks different from the PET and tin on the same shelf.',
             '/assets/img/cartons/sesamoir-sesame-oil-carton-v2.webp',
             'Sesame oil in a printed gable top carton',
             '#a79ad8'),
            ('Sunflower oil',
             'Everyday cooking oil in 500 ml and 1 litre resealable cartons, for brands that want '
             'their range to stand apart on the shelf.',
             '/assets/img/cartons/sunflower-oil-carton.webp',
             'Sunflower oil gable top carton',
             '#e9a21b'),
            ('Coconut oil',
             'Virgin and cold-pressed coconut oil turns solid below about 24°C, so we agree the '
             'carton size and filling temperature with you before production.',
             '/assets/img/cartons/coconut-oil-carton-v2.webp',
             'Coconut oil gable top carton',
             '#5c8a5e')],
  'steps_title': 'Choose the oil packaging around the product',
  'steps': [['Confirm product compatibility',
             'Send the oil type, fill volume, filling conditions and shelf-life target, and we '
             'specify the barrier and closure.'],
            ['Plan pouring and storage',
             'Plan how customers will pour, reseal and store the carton bottle. Choose a format '
             'that fits the use and your filling requirements.'],
            ['Approve the pack and order',
             'Check the artwork and product information, then confirm the production quantity, '
             'oil delivery to our plant and dispatch plan.']],
  'sizes': [250, 500, 1000],
  'extra': '',
  'stat': ('80%',
           'How far plastic pollution could fall by 2040, if countries and companies make deep '
           'policy and market shifts.',
           'UNEP, Turning off the Tap, 2023',
           'https://www.unep.org/en/news-and-stories/press-release/un-roadmap-outlines-solutions-cut-global-plastic-pollution'),
  'closing': 'Your cooking oil. <em>A distinctive carton bottle.</em>',
  'faq': [['Can edible oil be packaged in a paperboard carton?',
           'Yes. Gable top cartons suit edible oils such as mustard, sunflower, sesame and coconut '
           'oil. Barrier and food-contact layers separate the oil from the paperboard. We confirm '
           'compatibility with your oil, filling process and storage before you approve the pack.'],
          ['Do you fill the oil, or only supply cartons?',
           'We fill it. You supply your oil in bulk; we print your cartons, then fill, seal and '
           'pack them on our own gable top lines. We do not supply the oil itself.'],
          ['Which oils can you fill?',
           'Mustard, sesame, sunflower and coconut oil, including cold-pressed and wood-pressed '
           'oils. For any other oil, share the product and we confirm whether it suits the carton.'],
          ['Are cartons good for cold-pressed oil?',
           'Yes. Cold-pressed oils are unrefined and sold on freshness, so keeping light out '
           'matters. The opaque carton does that, and its four printed sides give room for your '
           'pressing method, source and FSSAI information.'],
          ['What is the minimum order for edible oil cartons?',
           'Oil orders start at 1,00,000 cartons. The exact minimum per design depends on the size '
           'and number of artworks; your quote confirms it.'],
          ['How does the carton help protect cooking oil?',
           'The opaque structure limits light exposure and the laminated barrier layers help '
           'protect the contents. A resealable spout supports closing the pack between uses. '
           'Actual shelf life still depends on the oil, process and storage conditions.'],
          ['What sizes are available for edible oil cartons?',
           'Edible oil cartons come in 250 ml, 500 ml and 1 litre. We '
           'confirm the size, closure and production plan for your product.'],
          ['Can we use our own oil brand and artwork?',
           'Yes. Send the logo, design brief and product information, with the intended size and '
           'quantity. Check the carton proof before production.'],
          ['What affects an edible oil carton quote?',
           'The oil and filling requirements, carton size, quantity, artwork and delivery location '
           'affect the proposal. Include the volume of oil you will send and your dispatch '
           'locations.']],
  'product_desc': 'Opaque, resealable paperboard gable top carton packaging for edible oils, with '
                  'four printable panels. Available in 250 ml, 500 ml and 1 litre, matched '
                  'to your product and filling.',
  'secondary_url': '#faq-title',
  'secondary_label': 'Oil packaging questions'},
 {'slug': '/liquid-soap-packaging-solutions/',
  'title': 'Liquid Soap Packaging & Filling in Cartons | Gable Top Pak',
  'desc': 'Liquid soap packaging in gable top cartons: you supply the hand wash, dishwash or '
          'detergent, and we print, fill and seal it under your brand. Get a quote.',
  'name': 'Liquid soap',
  'crumb': 'Liquid soap in Gable Top Pak',
  'flood': '#e8359b',
  'flood2': '#c81f80',
  'ink': '#ffffff',
  'cartons': 'frosh,savora',
  'kicker': 'Application 04 / Liquid soap',
  'h1': 'Liquid soap packaging in cartons',
  'word': 'Soap',
  'lede': 'Liquid soap packaging and filling for hand wash, dishwash and liquid detergent brands. '
          'You supply the soap in bulk; we print your gable top cartons, then fill, seal and pack '
          'them on our own lines. Orders start at 1,00,000 cartons.',
  'answer_q': 'How do you choose liquid soap packaging in a carton bottle?',
  'answer': 'Liquid soap packaging must suit the formulation, filling process and way the product '
            'will be poured and stored. A gable top carton bottle offers paperboard print panels '
            'and a resealable closure, with the barrier matched to the liquid inside. Share the '
            'product details, fill volume, intended use and storage conditions before choosing the '
            'pack. A format suitable for one formulation should not be assumed suitable for every '
            'cleaning or personal-care liquid.',
  'image': '/assets/img/cartons/frosh-liquid-soap-carton-v2.webp',
  'range_title': 'Liquid soap packaging for household and personal care',
  'range': [('Home hygiene',
             'Cartons for liquid detergent, dishwashing liquid, fabric conditioner and other '
             'household cleaners, matched to each formulation.',
             '/assets/img/cartons/liquid-soap-carton-v2.webp',
             'Dishwash liquid in a printed gable top carton',
             '#2a8ad6'),
            ('Personal hygiene',
             'Carton bottles for hand wash, body wash, shampoo and conditioner, with the closure '
             'and filling matched to the formulation.',
             '/assets/img/cartons/savora-shampoo-carton-v2.webp',
             'Body soap in a printed gable top carton',
             '#b9ad97')],
  'steps_title': 'Build a formulation-specific packaging brief',
  'steps': [['Share the formulation requirements',
             'Send product details, fill volume and storage conditions, and we confirm '
             'compatibility with the carton and our filling line.'],
            ['Check barrier and closure fit',
             'Choose the carton construction, pour and resealable closure. We confirm suitability '
             'for your liquid before final artwork approval.'],
            ['Approve the pack and order',
             'Check the artwork and product directions, then confirm the production quantity, '
             'delivery of your bulk soap to our plant and dispatch plan.']],
  'sizes': [250, 500, 1000],
  'extra': '',
  'stat': ('9.3 Mt',
           'India emits about 9.3 million tonnes of plastic pollution a year, around a fifth of '
           'the global total.',
           'Cottom et al., Nature, 2024',
           'https://www.nature.com/articles/s41586-024-07758-6'),
  'closing': 'Your care product. <em>A carton bottle built around it.</em>',
  'faq': [['Do you fill the soap, or only supply cartons?',
           'We fill it. You supply your liquid soap in bulk; we print your cartons, then fill, seal '
           'and pack them on our own gable top lines. We do not make the soap, and we do not sell '
           'empty cartons.'],
          ['What is the minimum order for liquid soap cartons?',
           'Liquid soap orders start at 1,00,000 cartons. The exact minimum per design depends on '
           'the size and number of artworks; your quote confirms it.'],
          ['Which products can go in liquid soap carton packaging?',
           'Hand wash, body wash, dishwashing liquid and liquid detergent are the usual fits. Each '
           'formulation is checked for barrier, closure and compatibility with our filling line '
           'before you approve the pack.'],
          ['Can every household cleaner use the same carton?',
           'No single construction should be assumed suitable for every formulation. Share the '
           'product, filling and storage requirements, and we specify the right barrier and '
           'closure.'],
          ['Which liquid soap carton sizes are listed?',
           'Liquid soap cartons come in 250 ml, 500 ml and 1 litre. We check the '
           'chosen pack against your product and filling equipment.'],
          ['Can we print our own soap or care brand on the carton?',
           'Yes. Provide the logo, artwork and confirmed product directions. Plan enough space for '
           'product information and check the final proof before printing.'],
          ['Are liquid soap cartons recyclable?',
           'They are designed for recycling where carton collection and processing are available. '
           'Follow the product’s disposal directions and the local collection service’s '
           'instructions; do not assume every formula or residue should be rinsed into a drain.'],
          ['What information is needed for a liquid soap packaging quote?',
           'Share the product and formulation details, fill volume, expected quantity, artwork '
           'status and delivery location. Include a sample or safety data sheet for the soap so '
           'we can confirm compatibility.']],
  'product_desc': 'Printed paperboard gable top carton bottle packaging for selected personal-care '
                  'and household liquids. Available in 250 ml, 500 ml and 1 litre, with '
                  'barrier and closure matched to the formulation.',
  'secondary_url': '#faq-title',
  'secondary_label': 'Soap packaging questions'}]


def wh(src, fallback=(700, 1540)):
    """Real pixel size of a site image, so width/height match the file (no layout shift)."""
    import os
    try:
        from PIL import Image
        with Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site") + src) as im:
            return im.size
    except Exception:
        return fallback

EXTRAS = {
    "water_map": """
  <section class="band band--ink" id="plants" aria-labelledby="plants-title">
    <p class="eyebrow">Our water plants</p>
    <h2 id="plants-title" data-split>Filled close to <em>your market</em></h2>
    <p class="lede" style="max-width:34em;margin:clamp(14px,1.6vw,22px) 0 8px">The filling site shapes freight, the water types on offer and your delivery schedule. Tap a water type to see where it is filled today; we confirm the site and timing with your quote.</p>
    {{> wmap}}
  </section>""",
    "facility_oil": """
  <section class="fac" aria-labelledby="fac-title">
    <p class="eyebrow">Packaging facility</p>
    <h2 id="fac-title" data-split>Hygienic. Automatic. In Haryana.</h2>
    <p class="lede">Our packaging unit runs fully automatic filling and folding gable top machines, with protocols and norms followed on a strict routine. Modern equipment keeps human intervention to a minimum, which protects product quality.</p>
  </section>""",
    "facility_soap": """
  <section class="fac" aria-labelledby="fac-title">
    <p class="eyebrow">Co-packing</p>
    <h2 id="fac-title" data-split>Comprehensive co-packing in Haryana</h2>
    <p class="lede">Our Haryana facility handles personal-care and household-care co-packing enquiries. Share the formulation, fill volume and process requirements and we propose the filling arrangement for your product.</p>
  </section>""",
    "": "",
}

SIZE_IMG = {250: "carton-250ml", 300: "carton-330ml", 330: "carton-330ml", 500: "carton-500ml", 600: "carton-600ml", 750: "carton-750ml", 1000: "carton-1000ml"}
SIZE_DIM = {250: (500, 787), 300: (510, 933), 330: (510, 933), 500: (640, 1357), 600: (596, 1357), 750: (523, 1320), 1000: (650, 1663)}


def render_application(a):
    def rcard(t, d, img, alt, c, url=""):
        h3 = f'<a href="{url}">{t}</a>' if url else t
        return (f'<article class="rcard" style="--c:{c}"><div class="rcard__img"><img src="{img}" alt="{alt}" loading="lazy" width="{wh(img)[0]}" height="{wh(img)[1]}"></div>'
                f"<h3>{h3}</h3><p>{d}</p></article>")
    range_html = "".join(rcard(*r) for r in a["range"])
    steps_html = "".join(
        f'<li><span class="mono">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>'
        for i, (t, d) in enumerate(a["steps"]))
    sizes_html = "".join(
        f'<figure data-ml="{s}"><img src="/assets/img/sizes/{SIZE_IMG[s]}.webp" alt="{s} ml gable top carton" loading="lazy" width="{SIZE_DIM[s][0]}" height="{SIZE_DIM[s][1]}"><figcaption class="mono">{s} ml</figcaption></figure>'
        for s in a["sizes"])
    stat_html = ""
    if a.get("stat"):
        n, txt, src, href = a["stat"]
        stat_html = f"""
  <section class="impact" aria-label="Plastic impact">
    <p class="impact__n" data-reveal>{n}</p>
    <p class="impact__t" data-reveal>{txt} <cite><a href="{href}" rel="noopener">{src}</a></cite></p>
  </section>"""
    main = f"""
<section class="ahero" style="--f:{a['flood']};--f2:{a['flood2']};--on:{a['ink']}">
  <div class="ahero__word" aria-hidden="true">{a['word']}</div>
  <div class="ahero__copy">
    {{{{crumbs}}}}
    <p class="eyebrow">{a['kicker']}</p>
    <h1 data-split>{a['h1']}</h1>
    <p class="lede">{a['lede']}</p>
    <div class="hero__cta">
      <a class="btn btn--on" href="{'#order' if a.get('form') else '/get-a-quote/'}" data-magnetic><span>Get a quote</span></a>
      <a class="btn btn--ghost" href="{a.get('secondary_url', '/white-label-carton-water/')}"><span>{a.get('secondary_label', 'White label')}</span></a>
    </div>
  </div>
  <div class="ahero__stage">
    <canvas data-stage="spinner" data-cartons="{a['cartons']}" aria-hidden="true"></canvas>
    <img class="ahero__fallback" src="{a['image']}" width="{wh(a['image'])[0]}" height="{wh(a['image'])[1]}" alt="{a['name']} in a gable top carton" fetchpriority="high">
  </div>
</section>

<div class="after" style="--accent:{a['flood2'] if a['ink'] == '#ffffff' else '#0b0d0c'}">
  <section class="qa" aria-labelledby="qa-title">
    <h2 id="qa-title" data-split>{a['answer_q']}</h2>
    <p class="answer answer--lg" data-reveal>{a['answer']}</p>
  </section>

  <section class="range" aria-labelledby="range-title">
    <h2 id="range-title" data-split>{a['range_title']}</h2>
    <div class="range__grid range__grid--{len(a['range'])}" data-reveal-group>{range_html}</div>
    {a.get('range_after', '')}
  </section>

  <section class="steps" aria-labelledby="steps-title" style="--c:{a['flood2'] if a['ink'] == '#ffffff' else a['flood']};--t:{a['ink']}">
    <h2 id="steps-title" data-split>{a['steps_title']}</h2>
    <ol class="steps__list" data-reveal-group>{steps_html}</ol>
  </section>

  <section class="sizes" aria-labelledby="sizes-title">
    <header><p class="eyebrow">Sizes</p><h2 id="sizes-title" data-split>{a.get('sizes_title', 'Available carton sizes')}</h2>{f'<p class="lede">{a["sizes_line"]}</p>' if a.get("sizes_line") else ""}</header>
    <div class="sizes__row" data-sizes>{sizes_html}</div>
  </section>
  {a.get('pre_extra', '')}{a.get('extra_html') or EXTRAS[a['extra']]}{stat_html}

  <section class="closing" style="--c:{a['flood2'] if a['ink'] == '#ffffff' else a['flood']};--t:{a['ink']}">
    <h2 data-split>{a['closing']}</h2>
    <a class="btn btn--on" href="{'#order' if a.get('form') else '/get-a-quote/'}" data-magnetic><span>Talk to our team</span></a>
  </section>

  <section class="ask" aria-labelledby="faq-title">
    <header><p class="eyebrow">Straight answers</p><h2 id="faq-title" data-split>{a['name']} carton questions</h2><a class="link" href="/faq/">All gable top carton questions</a></header>
    {{{{faq}}}}
  </section>
</div>
"""
    page = {
        "slug": a["slug"], "title": a["title"], "desc": a["desc"], "bodyClass": "page-app" + (" body-light" if a["ink"] != "#ffffff" else ""), "theme": a["flood"], "image": a["image"],
        "crumbs": ([a["parent"]] if a.get("parent") else []) + [{"name": a["crumb"], "url": a["slug"]}], "faq": [list(x) for x in a["faq"]],
        "product": {
            "name": f"{a['name']} gable top carton", "desc": a.get("product_desc", a["answer"]), "image": a["image"], "category": "Paperboard liquid packaging",
            "props": [["Sizes", ", ".join(f"{s} ml" for s in a["sizes"])], ["Paperboard", "74% FSC-certified"], ["BPA", "BPA-free"]],
        },
    }
    return page, main


from water_types import WATER_TYPES  # noqa: E402  packaged, natural mineral, alkaline: children of the water page
APPLICATIONS[1:1] = WATER_TYPES

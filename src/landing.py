"""Use-case and city landing pages. One data entry per page, rendered with the application page template.

Facts come from the existing pages (sizes, materials, plants, timings). Keep every claim checkable: no made-up clients,
prices, regulations or local offices. There are no offices in these cities, so city pages use Service schema with
areaServed, never LocalBusiness (owner's decision, 6 Nov 2026).
"""
import re
from applications import render_application, wh

STAT = ("9.3 Mt", "India emits about 9.3 million tonnes of plastic pollution a year, around a fifth of the global total.", "Cottom et al., Nature, 2024", "https://www.nature.com/articles/s41586-024-07758-6")
IMG = "/assets/img/cartons/"
MINERAL = (IMG + "nice-water-natural-mineral-water-carton.webp", "Natural mineral water in a printed gable top carton", "#4f9fd4")
DRINKING = (IMG + "aqua-veda-packaged-drinking-water-carton.webp", "Packaged drinking water in a printed gable top carton", "#0e9fd8")
ALKALINE = (IMG + "klyn-naturally-alkaline-water-carton.webp", "Alkaline water in a printed gable top carton", "#2c2433")
FLAVOUR = (IMG + "orange-flavoured-water-carton.webp", "Flavoured water in a printed gable top carton", "#f28c28")

from whitelabel_content import WL
from city_content import CITY_X


def ex(file, alt, colour):
    """Example branded carton (made-up brand), from ops/carton-art."""
    v2 = {"wedding", "hotel", "corporate", "cafe", "run"}  # client mockups, renamed so browsers never mix old images with new 3D
    return (IMG + file + ("-water-carton-v2.webp" if file in v2 else "-water-carton.webp"), alt, colour)


WED_MEHENDI = ex("mehendi", "250 ml mehendi and sangeet water carton in marigold and green", "#8fae6e")
WED_MAIN = ex("wedding", "Wedding water carton printed with the couple's monogram, names and date", "#d27a94")
WED_WELCOME = ex("welcome", "Wedding welcome water carton with a QR code for the schedule", "#c8ad7c")
HOTEL_ROOM = ex("hotel", "Hotel room water carton printed with the resort's name and palm artwork", "#9cc1ae")
HOTEL_BANQUET = ex("banquet", "Banquet water carton printed with the hotel's ballroom name", "#2f6e5f")
HOTEL_SPA = ex("spa", "Spa alkaline water carton printed with the hotel's name", "#d9cdb3")
REST_TABLE = ex("restaurant", "Restaurant table water carton with the restaurant's name and a menu QR code", "#f0b07a")
REST_DELIVERY = ex("delivery", "Delivery water carton with a thank-you message and a reorder QR code", "#e0703a")
REST_CHAIN = ex("chain", "Restaurant chain water carton listing its branches", "#5c2a17")
CAFE_COUNTER = ex("counter", "Grab-and-go cafe water carton for the counter", "#d9b48f")
CAFE_PHOTO = ex("cafe", "Cafe water carton with the cafe's logo and Instagram handle", "#c79a74")
CAFE_TAKEAWAY = ex("takeaway", "Takeaway cafe water carton in pastel pink with the cafe's logo", "#a87f6a")
CORP_OFFICE = ex("corporate", "Corporate water carton with the company's logo", "#8fa3d9")
CORP_CONF = ex("conference", "Conference water carton with the event name and an agenda QR code", "#2c4592")
CORP_CSR = ex("csr", "Corporate gifting water carton with a partner thank-you message", "#cfd8ee")
EVT_RUN = ex("run", "Marathon aid-station water carton with the race name, date and a sponsor panel", "#7fd6d3")
EVT_FEST = ex("fest", "Music festival water carton with a QR code for the line-up and map", "#ff9cc6")
BRAND = ex("private-label", "Private label water carton for a new water brand", "#7cc3d3")
USE_ART = {"/white-label-carton-water-for-weddings/": WED_MAIN, "/white-label-carton-water-for-hotels/": HOTEL_ROOM, "/white-label-carton-water-for-restaurants/": REST_TABLE, "/white-label-carton-water-for-cafes/": CAFE_PHOTO, "/white-label-carton-water-for-corporate/": CORP_OFFICE, "/white-label-carton-water-for-events/": EVT_RUN, "/private-label-water/": BRAND}


def card(title, text, art):
    return (title, text, art[0], art[1], art[2])


USE_CASES = [
    {
        "slug": "/white-label-carton-water-for-weddings/", "key": "weddings", "nav": "Wedding water",
        "title": "Custom Wedding Water Bottles with Your Names | Gable Top Pak",
        "desc": 'Wedding water bottles printed with your names, monogram and date. Custom water bottles for weddings in paper cartons, for every function. Get a quote.',
        "name": "Wedding water", "crumb": "Wedding water", "word": "Wedding",
        "flood": "#b4235f", "flood2": "#8d1a4a",
        "kicker": "Use case / Weddings", "h1": "Custom wedding water bottles",
        "lede": 'Personalised wedding water bottles in paper cartons, printed with your names, monogram and date. Match the design to your invitation and plan water across welcome hampers, ceremonies and receptions.',
        "answer_q": 'How do custom water bottles for weddings work?',
        "answer": 'Custom water bottles for weddings are personalised drinking-water packs for your guests, filled and sealed for you. Ours are paperboard carton bottles rather than plastic bottles, with space for your names, date, monogram and event details. Choose a size for each function, approve the artwork and confirm the delivery venue. We handle printing, water filling and packing; first delivery typically takes 3 to 5 weeks from artwork approval.',
        "range_title": "Personalised water for every wedding event",
        "range": [
            card("Mehendi and sangeet", "Small 250 ml cartons in your function's colours, easy for guests to carry between events and dances.", WED_MEHENDI),
            card("Wedding ceremony and reception", "330 ml or 500 ml cartons with your names and monogram, on every table and at the welcome desk.", WED_MAIN),
            card("Hotel rooms and guest hampers", "A branded welcome in each room and hamper, with a QR code that links to your schedule or wedding website.", WED_WELCOME),
        ],
        "steps_title": "How to order wedding water",
        "steps": [
            ("Share your date and quantity", "Tell us the wedding date, delivery city, carton size and approximate number of cartons in the form below."),
            ("Approve your design", "Send your invitation artwork or ask our team for design help. All four sides of the carton can be printed."),
            ("Receive it before the event", "We fill, pack and deliver to your venue city. First delivery typically takes 3 to 5 weeks from artwork approval, so order early."),
        ],
        "sizes": [250, 330],
        "closing": "Your wedding, on <em>every guest's</em> table.",
        "form": "wedding",
        "faq": [['What is a wedding carton bottle?', 'A wedding carton bottle is a paperboard gable top water pack with a resealable cap, printed with your names and wedding design. Your artwork can cover four sides of the carton bottle.'], ['Which sizes can we choose for wedding water?', 'The wedding range shown here includes 250 ml and 330 ml cartons. Tell us how the water will be served at each function and we recommend the size and quantity for each.'], ['How many wedding water cartons should we order?', 'Count the guests at each function and how the water will be served. Share your total and the number of designs, and your quote confirms the production quantity for each design.'], ['Is there a minimum order for wedding water?', 'There is no fixed minimum for weddings. Most wedding orders are 5,000 to 10,000 cartons. Planning a smaller wedding? Choose the first quantity range in the form below and write your guest count in the message, and we will tell you what we can do.'], ['How far ahead should we order?', 'Allow time for the design as well as production. First delivery typically takes 3 to 5 weeks from artwork approval, depending on the order. Start around six weeks before the first function and confirm the delivery date with the team.'], ['Can planners or venues order on behalf of the couple?', 'Yes. A planner, caterer or venue can coordinate the enquiry and receiving arrangements. Nominate one person to give final artwork approval so the names, dates and design are confirmed before printing.'], ['Can different functions have different designs?', 'Yes. Share the design and quantity required for each function. Each artwork needs its own approval, and the team will confirm the batch quantities and production plan.'], ['Where can wedding water be delivered?', 'Our wedding enquiry form includes Delhi, Mumbai, Pune, Hyderabad, Udaipur, Goa, Jaipur, Chennai, Bengaluru, Ahmedabad, Vadodara, Chandigarh, Amritsar and Ludhiana. For another location, include the venue details so supply can be checked.']],
    },
    {
        "slug": "/white-label-carton-water-for-hotels/", "key": "hotels", "nav": "Hotel water",
        "title": "Custom Water Bottles for Hotels in India | Gable Top Pak",
        "desc": 'Custom hotel water bottles in branded paper cartons, filled at our own plants. Sizes for rooms, restaurants and banquets, from 10,000 cartons. Get a quote.',
        "name": "Hotel water", "crumb": "Hotel water", "word": "Hotels",
        "flood": "#0f6b5f", "flood2": "#0b5148",
        "kicker": "Use case / Hotels and resorts", "h1": "Custom water bottles for hotels",
        "lede": 'Custom water bottles for hotels, printed with your property name, for rooms, restaurants, banquets and spa service. We fill your water in resealable gable top cartons at our own plants. Orders start at 10,000 cartons.',
        "answer_q": 'What should hotels consider when ordering branded water?',
        "answer": 'Custom hotel water bottles can be supplied as printed gable top carton bottles carrying your property name, logo and guest information. Plan separately for rooms, restaurants, meetings and banquets: each setting may need a different size or replenishment schedule. Gable Top Pak prints the cartons, fills the water at its own plants and delivers, while you approve the water type, artwork and order volume.',
        "range_title": "Where hotels use branded water",
        "range": [
            card("In-room welcome", "A premium 500 ml or 750 ml carton on the bedside table, with a QR code for room service or your loyalty programme.", HOTEL_ROOM),
            card("Restaurants and banquets", "Consistent water service across your outlets and events, in 330 ml or 500 ml.", HOTEL_BANQUET),
            card("Spa, gym and pool", "A wellness-led alkaline option for guests, carrying your property's name beyond the room.", HOTEL_SPA),
        ],
        "steps_title": "Why hotels switch to carton water",
        "steps": [
            ("A brand touchpoint in every room", "Four printable sides carry your logo, story and QR codes. Guests see them daily, and they often leave the room with them."),
            ("A visible step away from plastic", "Each carton is 74% FSC-certified paperboard and BPA-free, a change guests can see and your sustainability report can mention."),
            ("One supplier from plant to store room", "We fill the water at our own plants, then handle printing, quality checks and delivery, so your team only places the order."),
        ],
        "sizes": [330, 500, 750],
        "closing": "Make the water in the room <em>part of the stay.</em>",
        "faq": [['What is the minimum order for hotel water bottles?', 'Orders start at 10,000 cartons per design. Your quote confirms the exact minimum for the size and number of artworks, with delivery included.'], ['Which water types can a hotel choose?', 'Our current range includes natural mineral water, packaged drinking water and alkaline water. Your quote confirms availability for your property, carton and volume.'], ['Which sizes suit rooms and banquets?', 'The hotel range includes 330 ml, 500 ml and 750 ml. Plan the size around your serving style: a meeting place setting, an in-room welcome and restaurant service may need different quantities.'], ['Can a hotel group use one design across properties?', 'Yes. Share the properties, delivery locations and quantities. Choose one group design or artwork for each property; we set the production quantity for each design.'], ['Can we print guest service QR codes?', 'Yes. Link to your guest directory, dining page or booking service. Check the destination and scan the code on the proof before approving production.'], ['How should we plan recurring hotel orders?', 'Estimate normal usage separately from banquets and seasonal peaks. Share your forecast, receiving arrangements and storage space, and we plan order sizes and deliveries around them.'], ['How long does the first hotel water order take?', 'First delivery typically takes 3 to 5 weeks from artwork approval. Your quote confirms the schedule for your volume and location, so you can plan around an opening or major event.']],
    },
    {
        "slug": "/white-label-carton-water-for-restaurants/", "key": "restaurants", "nav": "Restaurant water",
        "title": "Custom Branded Water Bottles for Restaurants | Gable Top Pak",
        "desc": 'Custom branded water bottles for restaurants, printed with your logo and menu QR, in paper cartons for table service and takeaway. Get a quote.',
        "name": "Restaurant water", "crumb": "Restaurant water", "word": "Dining",
        "flood": "#c2410c", "flood2": "#9a3412",
        "kicker": "Use case / Restaurants", "h1": "Custom branded water bottles for restaurants",
        "lede": 'Your restaurant’s water, in branded paper carton bottles for table service, takeaway and delivery. Print your identity and a menu QR code on four panels, with a resealable cap for pouring.',
        "answer_q": 'How do customised water bottles for restaurants work?',
        "answer": 'Custom branded water bottles for restaurants let your house identity carry through to the water served with a meal. Our format is a resealable paperboard carton bottle with four printable sides for your restaurant name, design and menu QR code. Plan the carton size around table service or takeaway, and share your expected monthly usage so the team can prepare an order and replenishment proposal.',
        "range_title": "Ways restaurants use branded water",
        "range": [
            card("Table service", "A 330 ml or 500 ml carton in your colours, part of how your table looks.", REST_TABLE),
            card("Delivery and takeaway", "Add a carton to big orders, so your brand stays in the customer's hand after the meal.", REST_DELIVERY),
            card("Multi-outlet chains", "One consistent design across every branch, or a special print for each location.", REST_CHAIN),
        ],
        "steps_title": "Restaurant water branding: what your carton can do",
        "steps": [
            ("Put your menu on the table", "Print a QR code that links to your menu, reservations, delivery app or loyalty programme."),
            ("Make the table look like you", "Four printable sides, in your brand colours, instead of another company's logo on the table."),
            ("Show customers you care", "Move away from plastic bottles with a carton that is 74% FSC-certified paperboard."),
        ],
        "sizes": [500, 750],
        "closing": "The next thing on the table <em>is your brand.</em>",
        "faq": [['Can an independent restaurant order branded water?', 'Yes. Independent restaurants and chains can enquire. Share your expected quantity and the number of designs so the team can confirm the production requirement and commercial terms.'], ['What is a restaurant carton bottle?', 'A restaurant carton bottle is a paperboard gable top water pack with a resealable cap. Your restaurant design is printed on four sides, with space for a menu QR code and product information.'], ['Can we include a menu QR code?', 'Yes. Supply the final menu, reservation or ordering link with the artwork. Check that the printed code is readable on the proof and keep the destination page current.'], ['Can branches use different artwork?', 'Share the design and volume for each branch. Separate artwork needs its own approval and production quantity; the team will confirm how to plan the batches.'], ['What affects the restaurant water quote?', 'The water type, carton size, total quantity, number of artworks and delivery addresses all affect the proposal. Send these together so pricing covers the intended order.'], ['How soon can we receive the first order?', 'First delivery typically takes 3 to 5 weeks from artwork approval, subject to the order and delivery plan. Include any opening or menu-launch date in the enquiry.']],
    },
    {
        "slug": "/white-label-carton-water-for-cafes/", "key": "cafes", "nav": "Cafe water",
        "title": "Branded Water Bottles for Cafes | Gable Top Pak",
        "desc": 'Branded water bottles for cafes, printed with your logo, social handle and menu QR. Custom paper cartons for counter and takeaway. Get a quote.',
        "name": "Cafe water", "crumb": "Cafe water", "word": "Cafes",
        "flood": "#6d4c2f", "flood2": "#553a23",
        "kicker": "Use case / Cafes", "h1": "Branded water bottles for cafes",
        "lede": 'Custom water bottles for cafes, in paper cartons that match your counter, takeaway bags and visual identity. Serve branded water with your logo, social handle or menu QR code across four printable sides.',
        "answer_q": 'How do branded water bottles for cafes fit the counter?',
        "answer": 'Branded water bottles for cafes can be made as gable top paper carton bottles for counter sales, dine-in service and takeaway orders. Use the print space for your cafe identity, menu link or loyalty programme, while keeping product information easy to read. Share your expected usage, available storage and preferred size so the team can help plan a practical first order.',
        "range_title": "What a branded carton does for a cafe",
        "range": [
            card("On the counter", "A shelf of cartons in your colours adds a grab-and-go product that looks like it belongs in your cafe.", CAFE_COUNTER),
            card("In customers' photos", "A printed carton looks good on the table, so your name travels when people post their visit.", CAFE_PHOTO),
            card("Out the door", "Your logo goes back to the office, the gym and the car, long after the coffee is finished.", CAFE_TAKEAWAY),
        ],
        "steps_title": "From your logo to your counter",
        "steps": [
            ("Send your logo and colours", "Share your brand guidelines, or ask our design team to create something for you."),
            ("Approve the design", "See your artwork across the four sides of the carton before production starts."),
            ("Stock your counter", "We fill and deliver. First delivery typically takes 3 to 5 weeks from artwork approval."),
        ],
        "sizes": [250, 330],
        "closing": "Give your regulars something <em>to carry out.</em>",
        "faq": [['Can a single cafe order its own branded water?', 'Yes. Share your expected usage, preferred size and delivery location. The team will confirm the suitable order quantity and pricing; a small serving size does not mean a short printing run.'], ['Which sizes are shown in the cafe range?', 'This page features 250 ml and 330 ml paper cartons. If you need another size, include it in the enquiry so the team can confirm options for your water type and order.'], ['Can we add a loyalty or menu QR code?', 'Yes. Provide a link you control and check the code on the proof. A maintained destination lets you update the menu or loyalty information without changing the printed link.'], ['Can we change the artwork for another season?', 'Yes. Send the new design when you plan the next order. Printing quantity, proof approval and production timing need to be confirmed for each artwork.'], ['Does carton water also suit takeaway service?', 'A resealable cap makes the format suitable to consider for takeaway. Share the size and expected volume, and we size the order to your storage and serving needs.']],
    },
    {
        "slug": "/white-label-carton-water-for-corporate/", "key": "offices", "nav": "Corporate water",
        "title": "Company Logo Water Bottles for Offices | Gable Top Pak",
        "desc": 'Water bottles with your company logo, filled in paper carton bottles for offices, conferences and launches. Orders from 10,000 cartons. Request a quote.',
        "name": "Corporate water", "crumb": "Corporate water", "word": "Corporate",
        "flood": "#1e3a8a", "flood2": "#172c6b",
        "kicker": "Use case / Offices and events", "h1": "Water bottles with your company logo",
        "lede": 'Water bottles with your company logo, filled and sealed in paper carton bottles for meeting rooms, conferences and product launches. Put your logo, event identity and useful QR links on every pack. Orders start at 10,000 cartons.',
        "answer_q": 'What should company logo water bottles include?',
        "answer": 'Company logo water bottles from Gable Top Pak are filled water packs printed with your company or event identity, not reusable merchandise bottles. Gable Top Pak supplies them as paperboard carton bottles, with space for a logo, message and QR code. Use a reusable company design for regular office supply or an event-specific design for a conference or launch. Confirm the delivery site, serving date, carton size and quantity when requesting a quote.',
        "range_title": "Where companies use their own water",
        "range": [
            card("Offices and meeting rooms", "A daily reminder of your brand and values, at every desk and client meeting.", CORP_OFFICE),
            card("Conferences and launches", "Link a QR code to the agenda, a product page or a sign-up, and see what gets scanned.", CORP_CONF),
            card("Gifting and CSR", "Carry a campaign message on a useful item, for client hampers or sponsored water drives.", CORP_CSR),
        ],
        "steps_title": "Why companies choose carton water",
        "steps": [
            ("Four sides of brand space", "Print your logo, campaign and QR codes. The whole carton is your canvas, not just a small label."),
            ("A visible sustainability choice", "74% FSC-certified paperboard and BPA-free, for teams working to reduce single-use plastic."),
            ("Measurable events", "Use a separate QR code for each event or message to see which ones people respond to."),
        ],
        "sizes": [330, 500],
        "closing": "Put your brand <em>in every meeting.</em>",
        "faq": [['Are these reusable bottles or filled water?', 'Filled water. We supply sealed paper carton bottles of drinking water printed with your company logo, ready to serve. We do not make reusable steel, glass or sipper bottles for gifting.'], ['What is the minimum order for corporate branded water?', 'Orders start at 10,000 cartons per design. Your quote confirms the exact minimum for the size and number of artworks, with delivery included.'], ['Can we order company logo water for everyday office use?', 'Yes. Share estimated monthly usage, preferred size and delivery addresses. Use one company design for repeat orders and keep event artwork separate.'], ['Can we create artwork for one conference or launch?', 'Yes. Share the date, attendee estimate and event artwork early. Confirm the printing quantity for that design and the delivery schedule before approving production.'], ['Can several offices receive the same design?', 'List each office address, quantity and receiving contact. We plan delivery to each office and tell you whether one shared production run covers them all.'], ['Can the cartons be used in a sponsored water campaign?', 'Yes. For water distributed free to recipients with advertiser-funded artwork, see our <a href="/free-water-campaign/">free water advertising service</a>. Campaign and distribution responsibilities are agreed separately.'], ['How does the planting programme relate to our order?', 'Under the Grow Billion Trees programme, every 1,000 Gable Top Pak cartons plant ten trees. See <a href="/sustainability/">the sustainability programme</a> for the calculator and information about planting and monitoring.'], ['What should a corporate procurement enquiry include?', 'Send the company name, use case, water type, carton size, quantity and delivery locations. Include the artwork status, event date if relevant, and the person coordinating the approval.']],
    },
    {
        "slug": "/white-label-carton-water-for-events/", "key": "events", "nav": "Event water",
        "title": 'Branded Event Water Bottles for Sponsors & Runs | Gable Top Pak',
        "desc": 'Event water bottles printed with your event and sponsor logos. Branded water for events, marathons and expos in paper cartons. Get a quote.',
        "name": "Event water", "crumb": "Event water", "word": "Events",
        "flood": "#1bb1ad", "flood2": "#0b6f6f",
        "kicker": "Use case / Events and sport", "h1": "Branded event water bottles for festivals, expos and marathons",
        "lede": 'Branded paper carton bottles for conferences, festivals, sports and sponsor activations. Plan the artwork, serving points and delivery schedule around your event audience.',
        "answer_q": 'How do you plan branded event water bottles?',
        "answer": 'Branded water for events combines drinking water with the event identity on a printed paperboard carton bottle. Use the panels for the event name, sponsor artwork and a QR code to the programme or venue map. Confirm the attendee estimate, distribution points and delivery deadline early. For sports events, we match the pack size to each station with the organiser.',
        "range_title": "Where events use branded water",
        "range": [
            card("Marathons and runs", "Light 250 ml cartons for aid stations, with the race, the date and a sponsor panel.", EVT_RUN),
            card("Festivals and concerts", "330 ml cartons in the festival's colours, with a QR code for the line-up and the venue map.", EVT_FEST),
            card("Conferences and expos", "Water on every seat with the event name and an agenda QR code.", CORP_CONF),
        ],
        "steps_title": "How it works",
        "steps": [
            ("Share the event", "Tell us the date, expected attendance, delivery points and carton size."),
            ("Approve the design", "Send your event identity and sponsor logos, or ask our team to lay them out."),
            ("Delivered for the day", "We fill, pack and deliver. First delivery typically takes 3 to 5 weeks from artwork approval."),
        ],
        "sizes": [250, 330],
        "closing": "Hand out water. <em>Hand out your brand.</em>",
        "faq": [['Can sponsors share the event water carton artwork?', 'Yes. Agree the sponsor identities and printable panel allocations in the brief. The final design must also leave room for required product information, and each stakeholder should approve it before printing.'], ['Can we order water for a marathon or sports event?', 'Share the route or venue, participant estimate, serving points and deadline. We agree the pack size and handout method with the organiser so the cartons fit the event plan.'], ['Are QR scan reports included with the cartons?', 'Printing a QR code does not automatically provide reporting. Use a destination or tracking service you manage, and agree the measurement setup before including scan reporting in a sponsor proposal.'], ['Is branded event water always free to the recipient?', 'No. It can be supplied for guest service, sale or sponsored handouts. In a <a href="/free-water-campaign/">free water advertising campaign</a>, the advertiser or sponsor funds the agreed costs and the recipient receives the water free.'], ['How much lead time does event water need?', 'First delivery typically takes 3 to 5 weeks from artwork approval. Allow additional time to collect sponsor approvals, and confirm the required delivery date with the team before committing to the event.'], ['What should we include in an event water enquiry?', 'Send the date, venue, estimated audience, carton size, quantity and delivery points. Add sponsor artwork requirements and the name of the person who can approve the final design.']],
    },
]

# Cities with new URLs. Delhi, Kerala and Bengaluru keep their existing article URLs: see gtp-blog inc/city-posts.php.
CITIES = [{'city': 'Goa',
  'state': 'Goa',
  'slug': 'goa',
  'word': 'Goa',
  'flood': '#0f766e',
  'flood2': '#0b5a54',
  'hook': 'Custom branded water carton manufacturers serving Goa for resorts, restaurants and '
          'destination weddings. Serve your own brand in paper carton bottles, with the artwork, '
          'water filling and delivery coordinated for your order.',
  'why': 'A resort’s regular room supply and a destination wedding need different order plans. '
         'Estimate room and restaurant demand separately from guest hampers, ceremonies and '
         'receptions. If several venues are involved, list the quantities and receiving contact '
         'for each rather than treating the wedding as one drop.',
  'uses': ['hotels', 'weddings', 'restaurants'],
  'faq': [['Can a Goa resort order its own branded water?',
           'Yes. Share the property location, expected room and restaurant usage, water type and '
           'carton bottle size. The team will confirm the production quantity and delivery '
           'proposal.'],
          ['Can we use different artwork for Goa wedding functions?',
           'Yes. List the artwork and quantity for each function. Each design needs approval and a '
           'confirmed printing quantity; include welcome kits and guest transfers in your '
           'estimate.'],
          ['How should we coordinate water for several Goa venues?',
           'Send each venue address, quantity, receiving contact and required date. Confirm who '
           'will accept the cartons and where they can be stored before the function.'],
          ['How early should we enquire for a Goa destination wedding?',
           'First delivery typically takes 3 to 5 weeks from artwork approval. Leave time before '
           'that for the invitation design and family approvals; your quote confirms the venue '
           'delivery date.'],
          ['Where is water for Goa filled, and which sizes can I order?',
           'Packaged drinking water for Goa is filled at our Bangalore plant, the closest to the '
           'coast, and natural mineral water at our Panchkula plant in Haryana. Both are packed '
           'and shipped to your venue. Choose natural mineral, packaged drinking or alkaline water '
           'in 330 ml, 500 ml or 750 ml carton bottles; your quote names the plant for your '
           'order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Goa. Paper carton bottles for '
          'resorts, restaurants and weddings. Request a quote.',
  'answer': 'For branded water in Goa, start with the way guests will receive it: in a resort '
            'room, at a restaurant table or across wedding functions. Gable Top Pak supplies '
            'printed paper carton bottles with a resealable cap. Share the water type, size, '
            'quantity and venue address, and we plan production and delivery together.',
  'steps': [['Plan guest use',
             'Separate recurring resort usage from wedding or event quantities. Include the first '
             'serving date and the address of each venue.'],
            ['Approve the artwork',
             'Choose a property design or personalised wedding artwork. Confirm the quantity per '
             'design and check all names, dates and QR links.'],
            ['Arrange venue receiving',
             'Provide a receiving contact, delivery access details and required date. Confirm the '
             'full delivery schedule before production.']],
  'plant': 'Packaged drinking water for Goa is filled at our Bangalore plant, the closest to the '
           'coast, and natural mineral water at our Panchkula plant in Haryana. Both are packed '
           'and shipped to your venue.'},
 {'city': 'Hyderabad',
  'state': 'Telangana',
  'slug': 'hyderabad',
  'word': 'Hyderabad',
  'flood': '#7c2d92',
  'flood2': '#612373',
  'hook': 'Custom branded water carton manufacturers serving Hyderabad for corporate offices, '
          'business hotels, conferences and weddings. Put your identity on paper carton bottles '
          'and plan supply around regular service or a fixed event date.',
  'why': 'A company design may suit meeting rooms across several offices, while a conference needs '
         'its own theme and approval deadline. Keep those quantities separate. Hotels can also '
         'separate normal guest-room usage from banquet requirements so a large event does not '
         'become the basis for every repeat order.',
  'uses': ['corporate', 'hotels', 'weddings'],
  'faq': [['Can several Hyderabad offices use one branded water design?',
           'Yes. Provide each office address and expected quantity. One company design can serve '
           'every office; we plan production and delivery for each location.'],
          ['Can we order carton bottles for a Hyderabad conference?',
           'Yes. Share the attendee estimate, serving points, event date and artwork deadline. '
           'Include sponsor logos if they need to appear on the pack.'],
          ['Can hotels order different artwork for rooms and banquets?',
           'Yes. Share the design and volume for each use. Separate artwork needs its own approval '
           'and confirmed printing quantity.'],
          ['What should a Hyderabad corporate enquiry include?',
           'Include the water type, carton bottle size, total quantity, site allocations, required '
           'date and artwork status. State whether the order is for a single event or ongoing '
           'office supply.'],
          ['Where is water for Hyderabad filled, and which sizes can I order?',
           'Packaged drinking water for Hyderabad is filled at our own plant in Hyderabad, so your '
           'cartons travel across town, not across the country. Natural mineral water comes from '
           'our Panchkula plant in Haryana. Choose natural mineral, packaged drinking or alkaline '
           'water in 330 ml, 500 ml or 750 ml carton bottles; your quote names the plant for your '
           'order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Hyderabad. Paper carton bottles for '
          'offices, hotels and events. Request a quote.',
  'answer': 'Branded carton bottle water can serve two different needs in Hyderabad: recurring '
            'office and hotel demand, or a one-off conference, launch or wedding. Share the '
            'purpose and the expected quantity for each site. We coordinate artwork, water '
            'sourcing, filling and delivery, with the production and receiving arrangements '
            'confirmed in your proposal.',
  'steps': [['Separate office and event demand',
             'List recurring office or hotel usage separately from launches, conferences and '
             'wedding quantities.'],
            ['Collect design approvals',
             'Send the company or property guidelines and any event artwork. Name the person who '
             'approves the print proof.'],
            ['Confirm site allocations',
             'Share quantities, receiving contacts and required dates for each Hyderabad delivery '
             'location.']],
  'plant': 'Packaged drinking water for Hyderabad is filled at our own plant in Hyderabad, so your '
           'cartons travel across town, not across the country. Natural mineral water comes from '
           'our Panchkula plant in Haryana.'},
 {'city': 'Chennai',
  'state': 'Tamil Nadu',
  'slug': 'chennai',
  'word': 'Chennai',
  'flood': '#be123c',
  'flood2': '#9a0f31',
  'hook': 'Custom branded water carton manufacturers serving Chennai for restaurant tables, office '
          'meetings and wedding venues. Order branded paper carton bottles with the size, artwork '
          'and delivery requirements set out in one brief.',
  'why': 'For a restaurant group, specify the quantity for each outlet and whether one design will '
         'cover all locations. For weddings, count welcome kits and separate functions as well as '
         'table service. A clear serving plan helps you choose a practical size and first-order '
         'quantity.',
  'uses': ['restaurants', 'corporate', 'weddings'],
  'faq': [['Can a Chennai restaurant order house-branded carton bottle water?',
           'Yes. Share the outlet count, expected usage and whether the water is for tables, '
           'takeaway or delivery orders. Include the preferred size and menu link if a QR code is '
           'required.'],
          ['Can you supply water for wedding functions in Chennai?',
           'Yes. Chennai is included in our wedding enquiry form. Share the dates, guest estimates '
           'and venue addresses, with the artwork quantities for each function.'],
          ['How do we plan water for multiple Chennai restaurant outlets?',
           'List the quantity and address for each site. Confirm whether every outlet uses the '
           'same identity or needs separate artwork, and nominate the design approver.'],
          ['Can we print a menu QR code on the carton bottle?',
           'Yes. Supply a link you can maintain and test the code on the proof before printing. '
           'Keep the destination current if the menu changes.'],
          ['Where is water for Chennai filled, and which sizes can I order?',
           'Packaged drinking water for Chennai is filled at our Bangalore and Coimbatore plants, '
           'the two closest to the city. Natural mineral water comes from our Panchkula plant in '
           'Haryana. Choose natural mineral, packaged drinking or alkaline water in 330 ml, 500 ml '
           'or 750 ml carton bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Chennai. Paper carton bottles for '
          'restaurants, offices and weddings. Request a quote.',
  'answer': 'A Chennai restaurant may need water for dine-in service and delivery orders, while a '
            'wedding venue needs quantities tied to a date and guest count. Tell us how the water '
            'will be served. Gable Top Pak prints and fills paper carton bottles under your brand, '
            'with the chosen water, pack size and delivery plan confirmed before production.',
  'steps': [['Define the serving occasion',
             'List table service, takeaway, office use or wedding functions with their expected '
             'quantities.'],
            ['Check the printed details',
             'Approve your brand artwork, names or menu QR code along with the product information '
             'on the proof.'],
            ['Plan the receiving point',
             'Provide each delivery address, receiving hours and required date so logistics can be '
             'included in the proposal.']],
  'plant': 'Packaged drinking water for Chennai is filled at our Bangalore and Coimbatore plants, '
           'the two closest to the city. Natural mineral water comes from our Panchkula plant in '
           'Haryana.'},
 {'city': 'Coimbatore',
  'state': 'Tamil Nadu',
  'slug': 'coimbatore',
  'word': 'Coimbatore',
  'flood': '#15803d',
  'flood2': '#116331',
  'hook': 'Custom branded water carton manufacturers serving Coimbatore for hospitality, offices '
          'and new water brands. Serve or sell your own water in paper carton bottles with '
          'sourcing, filling, artwork and delivery support.',
  'why': 'Coimbatore is included in our existing packaged drinking water production information. '
         'Each water type is filled at its own plant, and your quote names the site for your '
         'order. For a new brand, plan the first order around the outlets or channels that will '
         'actually receive it.',
  'uses': ['restaurants', 'corporate', 'hotels'],
  'faq': [['Is water filled locally in Coimbatore?',
           'Coimbatore is listed in our existing packaged drinking water production information. '
           'The team will confirm the plant and water option for your specific order.'],
          ['Can I launch my own water brand from Coimbatore?',
           'Yes. Share your intended market, sales channels, carton bottle size and estimated '
           'launch volume. We handle production, so you never set up a filling line of your own.'],
          ['Can Coimbatore hotels and offices order branded water?',
           'Yes. Share the expected recurring usage and separate any opening, conference or '
           'banquet requirement from that forecast.'],
          ['How do we choose between a hospitality order and a retail launch?',
           'Tell the team whether you will serve the water to guests or sell it through outlets or '
           'distributors. That shapes the brief, the artwork plan and the delivery quantities.'],
          ['Where is water for Coimbatore filled, and which sizes can I order?',
           'Packaged drinking water is filled at our own plant in Coimbatore, so orders for the '
           'city stay local from filling to delivery. Natural mineral water comes from our '
           'Panchkula plant in Haryana. Choose natural mineral, packaged drinking or alkaline '
           'water in 330 ml, 500 ml or 750 ml carton bottles; your quote names the plant for your '
           'order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Coimbatore. Paper carton bottles for '
          'hotels and new water brands. Request a quote.',
  'answer': 'For water in Coimbatore, first decide whether the order is for guest service or for a '
            'brand you plan to sell. A hotel or office needs a usage forecast; a brand '
            'launch needs a market and sales-channel brief. Gable Top Pak coordinates the printed '
            'carton bottles, water filling and delivery for the agreed product and order.',
  'steps': [['Define service or retail',
             'Tell us whether the cartons are for guests, employees or sale under your own brand. '
             'Include the first-order volume.'],
            ['Build the product brief',
             'Choose a water type and carton bottle size, then review the available specifications '
             'and approved artwork.'],
            ['Confirm production and delivery',
             'Your quote confirms the filling site, production quantity and receiving plan before '
             'you set the launch.']],
  'plant': 'Packaged drinking water is filled at our own plant in Coimbatore, so orders for the '
           'city stay local from filling to delivery. Natural mineral water comes from our '
           'Panchkula plant in Haryana.'},
 {'city': 'Gurgaon',
  'state': 'Haryana',
  'slug': 'gurgaon',
  'word': 'Gurgaon',
  'flood': '#1d4ed8',
  'flood2': '#173fae',
  'hook': 'Custom branded water carton manufacturers serving Gurgaon, also known as Gurugram, for '
          'corporate offices, business hotels and restaurants. Serve your own branded water in '
          'resealable paper carton bottles.',
  'why': 'A reusable company design can support repeat office orders, while a one-day launch needs '
         'a separate artwork deadline. If your business uses more than one receiving site, list '
         'the quantities and contacts for each. Hotels and restaurants can follow the same '
         'approach for normal supply and event-specific designs.',
  'uses': ['corporate', 'hotels', 'restaurants'],
  'faq': [['Do you supply branded water in both Gurgaon and Gurugram?',
           'Gurgaon and Gurugram refer to the same city. Include your full delivery address and '
           'site details so we can plan supply.'],
          ['Can we use one company design for repeat office orders?',
           'Yes. Keep the approved artwork reference and share the next quantity and required '
           'date. Each quote confirms production timing and terms.'],
          ['Can you plan supply for more than one Gurgaon office?',
           'List each address, quantity and receiving contact. We plan delivery in the same '
           'proposal as production.'],
          ['Can a Gurgaon hotel order its own carton bottle water?',
           'Yes. Send room and outlet usage estimates and any separate banquet demand. Choose the '
           'water type and size before approving the property design.'],
          ['Where is water for Gurgaon filled, and which sizes can I order?',
           'Natural mineral water for Gurgaon is filled at our Panchkula plant, in the same state '
           'of Haryana. Packaged drinking water is filled at our Hyderabad plant. Choose natural '
           'mineral, packaged drinking or alkaline water in 330 ml, 500 ml or 750 ml carton '
           'bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Gurgaon. Paper carton bottles for '
          'offices, hotels and events. Request a quote.',
  'answer': 'For corporate branded water in Gurgaon, separate regular meeting-room use from '
            'conferences, visitor events and product launches. Share the expected volume and the '
            'delivery sites for each requirement. Our team coordinates the carton bottle artwork, '
            'water filling and supply proposal so the product and delivery plan match the way you '
            'will use it.',
  'steps': [['Forecast regular and event use',
             'Estimate monthly office or hospitality usage, then list any conference or launch '
             'stock separately.'],
            ['Secure brand approval',
             'Provide the company identity, any event message and a maintained QR destination. '
             'Nominate the final approver.'],
            ['Confirm office receiving',
             'List the delivery addresses, quantities, receiving contacts and access arrangements '
             'for each site.']],
  'plant': 'Natural mineral water for Gurgaon is filled at our Panchkula plant, in the same state '
           'of Haryana. Packaged drinking water is filled at our Hyderabad plant.'},
 {'city': 'Chandigarh',
  'state': 'Chandigarh',
  'slug': 'chandigarh',
  'word': 'Chandigarh',
  'flood': '#a16207',
  'flood2': '#7f4d05',
  'hook': 'Custom branded water carton manufacturers serving Chandigarh for cafes, hotels, wedding '
          'venues and planners. Print your identity on paper carton bottles for daily service or a '
          'celebration with its own design.',
  'why': 'For a wedding or hotel event, name one person to collect design feedback and approve the '
         'final proof. If venues across Chandigarh, Mohali and Panchkula are involved, give the '
         'exact address for each. Your quote confirms supply for every location.',
  'uses': ['cafes', 'weddings', 'hotels'],
  'faq': [['Can Chandigarh cafes order their own branded carton bottles?',
           'Yes. Share expected water usage, the preferred size and whether it is for counter '
           'sales, tables or takeaway. The team will confirm the production requirement.'],
          ['Do you supply personalised wedding water in Chandigarh?',
           'Yes. Chandigarh is included in our wedding enquiry form. Send the function dates, '
           'guest counts, venue details and the number of designs required.'],
          ['Can an order include venues outside Chandigarh?',
           'Include the exact address and quantity for each venue, including nearby locations. One '
           'quote confirms the delivery plan and terms for every site.'],
          ['Who should approve wedding carton bottle artwork?',
           'The couple or planner should nominate one final approver. Check names, dates, '
           'monograms and QR links on each proof before printing.'],
          ['Where is water for Chandigarh filled, and which sizes can I order?',
           'Our Panchkula plant sits in the Chandigarh Tricity, so natural mineral water for '
           'Chandigarh is filled next door. Packaged drinking water is filled at our Hyderabad '
           'plant. Choose natural mineral, packaged drinking or alkaline water in 330 ml, 500 ml '
           'or 750 ml carton bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Chandigarh. Paper carton bottles for '
          'cafes, hotels and weddings. Request a quote.',
  'answer': 'A Chandigarh cafe can use a house design for counter and table service; a wedding '
            'planner may need names, dates and several function designs. Define that purpose in '
            'the enquiry. Gable Top Pak handles the carton bottle print and water production, with '
            'quantities and the delivery location confirmed for the order.',
  'steps': [['Share the location and use',
             'List the cafe, property or venue address and tell us whether the order is regular '
             'supply or a dated event.'],
            ['Coordinate the artwork',
             'Provide the logo or wedding details and nominate one person to approve names, dates '
             'and QR links.'],
            ['Confirm venue allocations',
             'Give the quantity and receiving contact for each delivery point and agree the '
             'schedule before production.']],
  'plant': 'Our Panchkula plant sits in the Chandigarh Tricity, so natural mineral water for '
           'Chandigarh is filled next door. Packaged drinking water is filled at our Hyderabad '
           'plant.'},
 {'city': 'Punjab',
  'state': 'Punjab',
  'slug': 'punjab',
  'word': 'Punjab',
  'flood': '#c2410c',
  'flood2': '#9a3412',
  'hook': 'Custom branded water carton manufacturers serving Punjab for weddings, banquet venues, '
          'hotels and restaurants. Choose paper carton bottles carrying your venue brand or '
          'personalised wedding design.',
  'why': 'Wedding functions may span more than one venue or day. Count water for welcomes, meals, '
         'transfers and receptions separately, then agree the artwork quantities. A banquet hall’s '
         'regular brand design can be planned independently from individual couples’ personalised '
         'orders.',
  'uses': ['weddings', 'restaurants', 'hotels'],
  'faq': [['Which Punjab wedding locations are included in your form?',
           'Our wedding enquiry form lists Amritsar and Ludhiana. For another city, include the '
           'venue address under special requirements so supply can be checked.'],
          ['Can a Punjab banquet hall order a regular house-water design?',
           'Yes. Share expected recurring usage separately from individual wedding requirements. '
           'Choose the size, water type and printing quantity for your venue artwork.'],
          ['Can one wedding order have several designs?',
           'Yes. List the design and quantity for each function. Each artwork needs approval and a '
           'confirmed production quantity before printing.'],
          ['What should we include for delivery within Punjab?',
           'Send the exact city, full venue address, receiving contact, required date and quantity '
           'at each location. Confirm any split deliveries with the team before approving the '
           'order.'],
          ['Where is water for Punjab filled, and which sizes can I order?',
           'Natural mineral water for Punjab is filled at our Panchkula plant, beside Chandigarh '
           'and Mohali, a short run to Ludhiana, Amritsar and Jalandhar. Packaged drinking water '
           'is filled at our Hyderabad plant. Choose natural mineral, packaged drinking or '
           'alkaline water in 330 ml, 500 ml or 750 ml carton bottles; your quote names the plant '
           'for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Punjab. Paper carton bottles for '
          'weddings and banquet venues. Request a quote.',
  'answer': 'For a Punjab water order, the delivery city and serving occasion matter as much as '
            'the design. Tell us whether you need a venue’s house water or personalised cartons '
            'for a particular wedding. We coordinate the carton bottle artwork, water filling and '
            'order proposal around the quantity, city and required date.',
  'steps': [['Specify the city and functions',
             'Send the venue addresses, dates and guest estimate per function. Include receiving '
             'contacts rather than only a state-wide requirement.'],
            ['Separate the designs',
             'Distinguish the venue’s regular artwork from personalised wedding editions and '
             'confirm the quantity per design.'],
            ['Agree delivery before the event',
             'Provide the first serving date, storage arrangements and site allocations so the '
             'team can confirm the supply schedule.']],
  'plant': 'Natural mineral water for Punjab is filled at our Panchkula plant, beside Chandigarh '
           'and Mohali, a short run to Ludhiana, Amritsar and Jalandhar. Packaged drinking water '
           'is filled at our Hyderabad plant.'},
 {'city': 'Indore',
  'state': 'Madhya Pradesh',
  'slug': 'indore',
  'word': 'Indore',
  'flood': '#b91c1c',
  'flood2': '#931616',
  'hook': 'Custom branded water carton manufacturers serving Indore for restaurants, cafes and '
          'corporate events. Serve water in paper carton bottles printed with your identity, a '
          'menu link or event artwork.',
  'why': 'A menu QR code can be useful for a restaurant or cafe if the destination stays current. '
         'An event design may instead need the programme or company information. Decide what the '
         'customer needs at the moment they receive the carton, then give the rest of the space to '
         'your identity and product information.',
  'uses': ['restaurants', 'cafes', 'corporate'],
  'faq': [['Can an Indore restaurant print its menu QR on water cartons?',
           'Yes. Provide a menu link you control and test the QR code on the artwork proof. Keep '
           'the destination current when the menu changes.'],
          ['Can a cafe order carton bottles for takeaway water?',
           'Yes. Share the expected takeaway usage and preferred size. We size your first order '
           'around production and your storage space.'],
          ['Can Indore companies order water for a conference?',
           'Yes. Send the date, attendee estimate, serving points and delivery address, along with '
           'company and sponsor artwork requirements.'],
          ['Does a QR code automatically provide campaign reports?',
           'No. Printing the code does not create a reporting service. Use a destination or '
           'tracking setup you manage if you want to measure scans.'],
          ['Where is water for Indore filled, and which sizes can I order?',
           'Water for Indore is filled at our Hyderabad plant for packaged drinking water, or our '
           'Panchkula plant for natural mineral water, whichever suits your order and delivery '
           'date. Choose natural mineral, packaged drinking or alkaline water in 330 ml, 500 ml or '
           '750 ml carton bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Indore. Paper carton bottles for '
          'restaurants, cafes and events. Request a quote.',
  'answer': 'For branded water in Indore, choose the pack around the point of service: restaurant '
            'tables, a cafe counter, takeaway orders or a company event. Gable Top Pak prints your '
            'design on paper carton bottles and coordinates water filling and delivery. Share the '
            'expected usage, required size and location for a relevant quote.',
  'steps': [['Choose the serving format',
             'Estimate dine-in, counter, takeaway or event usage and share your preferred carton '
             'bottle size.'],
            ['Make the design useful',
             'Send your brand assets and menu or event link. Check the QR destination and artwork '
             'before printing.'],
            ['Confirm the first order',
             'Share the delivery address, receiving arrangements and required date, with recurring '
             'demand separated from event stock.']],
  'plant': 'Water for Indore is filled at our Hyderabad plant for packaged drinking water, or our '
           'Panchkula plant for natural mineral water, whichever suits your order and delivery '
           'date.'},
 {'city': 'Gujarat',
  'state': 'Gujarat',
  'slug': 'gujarat',
  'word': 'Gujarat',
  'flood': '#c026d3',
  'flood2': '#9b1fab',
  'hook': 'Custom branded water carton manufacturers serving Gujarat for new water brands, '
          'corporate events and weddings. Plan paper carton bottles with your own design and a '
          'supply proposal for the delivery cities you need.',
  'why': 'For a water brand, split your first-order quantity by the outlets or sales channels that '
         'will receive it. For a multi-city event programme, list the addresses, dates and '
         'quantities separately. Include the actual city in the enquiry so the proposal can cover '
         'the intended delivery plan across Gujarat.',
  'uses': ['hotels', 'weddings', 'corporate'],
  'faq': [['Can I launch my own water brand in Gujarat?',
           'Yes. Share the water type, carton bottle size, intended sales channels and first-order '
           'volume. We handle production and delivery, so you never set up a filling plant.'],
          ['Which Gujarat wedding cities are included in your form?',
           'The wedding enquiry form lists Ahmedabad and Vadodara. For another city, include the '
           'venue details so the team can confirm supply.'],
          ['Can a Gujarat order include more than one delivery city?',
           'List each city, address, quantity and required date. Delivery and costs are set out '
           'alongside production in your proposal.'],
          ['Can we use different artwork for water variants?',
           'Choose the water type, size and design for each variant. Each artwork needs approval '
           'and a confirmed printing quantity before production.'],
          ['Where is water for Gujarat filled, and which sizes can I order?',
           'Water for Gujarat is filled at our Hyderabad plant for packaged drinking water, or our '
           'Panchkula plant for natural mineral water, and shipped to each delivery city on your '
           'order. Choose natural mineral, packaged drinking or alkaline water in 330 ml, 500 ml '
           'or 750 ml carton bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Gujarat. Paper carton bottles for '
          'water brands and events. Request a quote.',
  'answer': 'A Gujarat water brand launch needs a product and sales-channel brief; a wedding or '
            'conference needs quantities tied to a venue and date. Tell us which order you are '
            'planning. Gable Top Pak coordinates printed carton bottles, water sourcing, filling '
            'and delivery, with the water option and production requirements agreed before '
            'printing.',
  'steps': [['Define launch or event demand',
             'Describe the target market for a brand launch, or the venues and dates for a wedding '
             'or corporate event.'],
            ['Plan designs and quantities',
             'Separate water variants, pack sizes and artwork editions. Confirm the production '
             'quantity for each design.'],
            ['Allocate city deliveries',
             'List the receiving address, quantity, contact and required date for each city in '
             'your supply plan.']],
  'plant': 'Water for Gujarat is filled at our Hyderabad plant for packaged drinking water, or our '
           'Panchkula plant for natural mineral water, and shipped to each delivery city on your '
           'order.'},
 {'city': 'Himachal Pradesh',
  'state': 'Himachal Pradesh',
  'slug': 'himachal-pradesh',
  'word': 'Himachal',
  'flood': '#0369a1',
  'flood2': '#02537f',
  'hook': 'Custom branded water carton manufacturers serving Himachal Pradesh for hotels, cafes, '
          'homestays and new water brands. Serve branded paper carton bottles with a delivery '
          'plan based on your property’s location and receiving needs.',
  'why': 'A seasonal property needs an order forecast that reflects when guests will arrive and '
         'how much stock can be stored. Share the first required date and any receiving '
         'restrictions. Carton collection varies between hill towns, so check what your local '
         'service accepts.',
  'uses': ['hotels', 'cafes', 'restaurants'],
  'faq': [['Can hotels and homestays in Himachal Pradesh enquire?',
           'Yes. Share the property location, expected quantity and preferred carton bottle size. '
           'We check production and delivery for your address and confirm both in the quote.'],
          ['What receiving details does a hill property need to provide?',
           'Include vehicle-access restrictions, unloading arrangements, a receiving contact and '
           'available storage. Give the town and full address as well as the required date.'],
          ['Can a cafe use its own artwork on the carton bottle?',
           'Yes. Send your logo, colours and menu link if you want a QR code. Confirm the printing '
           'quantity and check the proof before approval.'],
          ['Can the cartons be recycled locally?',
           'Our cartons are designed for recycling where carton collection and processing exist. '
           'Ask the local service whether it accepts composite beverage cartons before giving '
           'guests collection instructions.'],
          ['Where is water for Himachal Pradesh filled, and which sizes can I order?',
           'Natural mineral water for Himachal Pradesh is filled at our Panchkula plant at the '
           'foot of the Shivalik hills, the gateway to Himachal. Choose natural mineral, packaged drinking or alkaline water in '
           '330 ml, 500 ml or 750 ml carton bottles; your quote names the plant for your order.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and '
           'delivery distance. Larger runs per design lower the cost per carton, and freight falls '
           'when a nearby plant fills your order. Share your numbers and your quote shows the '
           'minimum per design with delivery included.']],
  'desc': 'Custom branded water carton manufacturers serving Himachal Pradesh. Paper carton '
          'bottles for hotels, cafes and water brands. Request a quote.',
  'answer': 'For a Himachal Pradesh property, include the town and full receiving address from the '
            'start. Access, unloading arrangements and storage capacity can affect the supply '
            'plan. Gable Top Pak coordinates branded carton bottles and water filling, with the '
            'available water option and delivery arrangements confirmed for your order.',
  'steps': [['Share the property details',
             'Provide the town, full address, receiving contact and any vehicle-access or '
             'unloading restrictions.'],
            ['Plan seasonal usage',
             'Estimate room, cafe or restaurant demand and the storage space available. Choose a '
             'size and approve the property design.'],
            ['Confirm the supply schedule',
             'Lock the water, quantity and delivery plan with us before you tie the launch to an '
             'opening or peak season.']],
  'plant': 'Natural mineral water for Himachal Pradesh is filled at our Panchkula plant at the '
           'foot of the Shivalik hills, the gateway to Himachal.'}]

# Delhi, Kerala and Bengaluru were blog posts; owner's decision 20 Nov 2026: full location pages, old post URLs 301 here.
NEW_CITIES = [
 {'city': 'Delhi', 'state': 'Delhi', 'slug': 'delhi', 'word': 'Delhi', 'flood': '#9f1239', 'flood2': '#7f0f2e',
  'hook': 'White label water bottles in Delhi, made as printed paper carton bottles for weddings, hotels and '
          'corporate offices. Your name on every carton, with the artwork, water filling and delivery '
          'coordinated for your order.',
  'why': 'A Delhi wedding is several events: welcome kits, mehendi, sangeet, the wedding and the reception, '
         'often at different venues. Give the quantity, design and receiving contact for each. A company is '
         'the opposite: one design, steady supply, several office addresses. Keep a one-off launch or '
         'conference as a separate order from regular meeting-room supply.',
  'uses': ['weddings', 'hotels', 'corporate'],
  'faq': [['Where can I contact Gable Top Pak in Delhi?',
           'Our office is at Unit No. 582, Vegas Mall, Sector 14, Dwarka, New Delhi 110078. Use the contact '
           'page or quote form to discuss your order before planning a visit.'],
          ['Are Delhi white label water orders supplied in carton bottles?',
           'Yes. White label water comes in a paperboard gable top carton bottle with a resealable cap and four '
           'printable panels for your brand.'],
          ['Can we plan water for a Delhi wedding and the guest hotel together?',
           'Yes. Share the quantity for each function, the hotel welcome kits and every delivery address. '
           'Approve the artwork for each design and name the receiving contact at each venue.'],
          ['How long does the first Delhi order take?',
           'First delivery typically takes 3 to 5 weeks from artwork approval. Allow time for design approval '
           'before that; your quote confirms the delivery date.'],
          ['Where is water for Delhi filled, and which sizes can I order?',
           'Natural mineral water for Delhi is filled at our Panchkula plant in Haryana, the closest to the '
           'capital, and packaged drinking water at our Hyderabad plant. Choose natural mineral, packaged '
           'drinking or alkaline water in 330 ml, 500 ml or 750 ml carton bottles; your quote names the plant.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and delivery '
           'distance. Larger runs per design lower the cost per carton.']],
  'desc': 'White label water bottles in Delhi: custom branded paper carton water for weddings, hotels and '
          'offices. Build your own brand. Request a quote.',
  'answer': 'For white label water in Delhi, start with where the water will be served: across wedding '
            'functions, in hotel rooms or in company meetings. Gable Top Pak prints your design on paper carton '
            'bottles with a resealable cap and fills them with natural mineral, packaged drinking or alkaline '
            'water. Share the size, quantity and delivery addresses, and we plan production and delivery.',
  'steps': [['Count by function or office',
             'List each wedding function or office address with its quantity and the date it is needed.'],
            ['Approve the artwork',
             'Choose one company design or a design per function. Check names, dates and QR links on the proof.'],
            ['Arrange receiving',
             'Name a receiving contact at each venue or office and confirm access and storage before delivery.']],
  'plant': 'Natural mineral water for Delhi is filled at our Panchkula plant in Haryana, the closest to the '
           'capital, and packaged drinking water at our Hyderabad plant. Our Delhi office in Dwarka '
           'coordinates your order.'},
 {'city': 'Kerala', 'state': 'Kerala', 'slug': 'kerala', 'own_brand': True, 'word': 'Kerala', 'flood': '#047857', 'flood2': '#035e44',
  'hook': 'White label water bottles in Kerala, made as printed paper carton bottles for resorts, houseboats, '
          'restaurants and weddings. Custom branding on every carton, or a water brand of your own.',
  'why': 'Kerala deliveries need more planning than a city address. A houseboat is supplied at a jetty, a hill '
         'resort may have limited road access, and a beach property may have little storage. Give the actual '
         'handover point, contact and storage space for each site, and keep regular room supply separate from '
         'weddings and events.',
  'uses': ['hotels', 'restaurants', 'weddings'],
  'faq': [['Can Kerala resorts order branded paper carton bottles?',
           'Yes. Share the property address, expected room and restaurant usage, preferred size and water type. '
           'Include any banquet or wedding requirement in the same enquiry.'],
          ['What details are needed for houseboat water supply?',
           'Give the handover point, usually the jetty, with a contact, required date and quantity, and explain '
           'how cartons move from the jetty to each boat and where they are stored.'],
          ['Can a Kerala restaurant print a menu QR code?',
           'Yes. Supply a maintained menu or booking link with the artwork and test the code on the proof before '
           'printing.'],
          ['Can a Kerala business launch its own water brand?',
           'Yes. Share your sales channels, water type, carton size and first-order volume. We source and fill '
           'the water; you build the brand. See <a href="/contract-manufacturing/">start your own water brand</a>.'],
          ['Where is water for Kerala filled, and which sizes can I order?',
           'Packaged drinking water for Kerala is filled at our Coimbatore plant, the closest to the state, and '
           'natural mineral water at our Panchkula plant in Haryana. Choose 330 ml, 500 ml or 750 ml carton '
           'bottles; your quote names the plant.'],
          ['What are the carton bottles made of?',
           'Each carton is 74% FSC-certified paperboard, 21% polyethylene and 5% aluminium, and BPA-free, with a '
           'resealable cap.']],
  'desc': 'White label water bottles in Kerala: custom branded paper carton water for resorts, houseboats, '
          'restaurants and new water brands. Request a quote.',
  'answer': 'For white label water in Kerala, start with how guests receive it: in a resort room, on a houseboat '
            'or at a restaurant table. Gable Top Pak prints your design on paper carton bottles with a resealable '
            'cap and fills them at our Coimbatore plant. Share the size, quantity and handover point, and we plan '
            'production and delivery.',
  'steps': [['Plan each property',
             'Separate room and restaurant supply from weddings and events, and list each site.'],
            ['Approve the artwork',
             'Choose the property design, check names and QR links on the proof, and confirm the quantity per design.'],
            ['Agree the handover',
             'Give the jetty or receiving address, a contact and storage space for each site.']],
  'plant': 'Packaged drinking water for Kerala is filled at our Coimbatore plant, the closest to the state, and '
           'natural mineral water at our Panchkula plant in Haryana.'},
 {'city': 'Bengaluru', 'state': 'Karnataka', 'slug': 'bengaluru', 'own_brand': True, 'word': 'Bengaluru', 'flood': '#4338ca', 'flood2': '#3730a3',
  'hook': 'White label bottled water in Bengaluru and Karnataka, in printed paper carton bottles. Launch your '
          'own water brand, or put your company or cafe name on the water, filled at our Bangalore plant.',
  'why': 'An office order and a brand launch are planned differently. For offices, estimate monthly use and list '
         'each campus address. For a brand launch across Karnataka, define the first sales channels and '
         'the quantity each will take. They can share a carton size, but they are separate production plans.',
  'uses': ['corporate', 'cafes', 'hotels'],
  'faq': [['Can I start my own water brand in Karnataka?',
           'Yes. Share the water type, carton size, target market and first-order quantity. We source, fill and '
           'pack the water under your brand, so you launch without a plant of your own.'],
          ['Can Bengaluru offices order one design for several sites?',
           'Yes. List each office address and quantity, and name the person who approves the company artwork.'],
          ['Do you supply paper carton bottles or plastic bottles?',
           'Paper carton bottles: paperboard gable top cartons with a resealable cap, printed on all four panels '
           'rather than labelled like a plastic bottle.'],
          ['Can you deliver outside Bengaluru?',
           'Yes. Give the Karnataka delivery city, address, quantity and date, and your quote confirms supply and '
           'terms for that location.'],
          ['Where is water for Bengaluru filled, and which sizes can I order?',
           'Packaged drinking water for Bengaluru is filled at our Bangalore plant, so city orders stay local, and '
           'natural mineral water at our Panchkula plant in Haryana. Choose 330 ml, 500 ml or 750 ml carton '
           'bottles.'],
          ['What affects the price and production quantity?',
           'Five things set the price: water type, carton size, quantity, number of designs and delivery '
           'distance. Larger runs per design lower the cost per carton.']],
  'desc': 'White label water bottles in Bengaluru and Karnataka: your brand on paper carton water, '
          'filled at our Bangalore plant. Request a quote.',
  'answer': 'For white label or branded water in Bengaluru, decide first whether you are supplying your own '
            'offices and venues or launching a water brand to sell. Gable Top Pak prints your design on paper '
            'carton bottles and fills them at our Bangalore plant. Share the size, quantity and delivery plan, and '
            'we plan production with you.',
  'steps': [['Define the brief',
             'Office supply, a cafe range or a retail launch: say which, with quantities and addresses.'],
            ['Approve the artwork',
             'Check your design, product details and QR links on the proof before printing.'],
            ['Plan delivery',
             'Give each receiving address in Bengaluru or Karnataka with a contact and date.']],
  'plant': 'Packaged drinking water for Bengaluru is filled at our Bangalore plant, so orders stay local, and '
           'natural mineral water at our Panchkula plant in Haryana.'},
]
CITIES = NEW_CITIES + CITIES

# Lookup keys were once the first word of each slug ("wedding-water" -> "wedding"). Slugs now carry the SEO phrase,
# so the key is kept explicit.
SLUG_KEY = {"/white-label-carton-water-for-weddings/": "wedding", "/white-label-carton-water-for-hotels/": "hotel",
            "/white-label-carton-water-for-restaurants/": "restaurant", "/white-label-carton-water-for-cafes/": "cafe",
            "/white-label-carton-water-for-corporate/": "corporate", "/white-label-carton-water-for-events/": "events",
            "/private-label-water/": "private"}


def slug_key(slug):
    return SLUG_KEY[slug]


USE_LINK = {slug_key(u["slug"]): u for u in USE_CASES}
CITY_LINKS = [(c["city"], f"/white-label-water-bottles-{c['slug']}/") for c in CITIES]
HUB_ANCHOR = '<a href="/white-label-carton-water/">white label water bottle service</a>'


def links_section(heading, links, id_):
    cards = "".join(f'<a class="relink" href="{u}"><span>{t}</span></a>' for t, u in links)
    return f"""
  <section class="relinks" aria-labelledby="{id_}">
    <h2 id="{id_}" data-split>{heading}</h2>
    <div class="relinks__grid" data-reveal-group>{cards}</div>
  </section>"""


def _form_section(kind):
    if kind != "wedding":
        return ""
    return """
  <section class="order" id="order" aria-labelledby="order-title">
    <header><p class="eyebrow">Get a wedding quote</p><h2 id="order-title" data-split>Tell us about your wedding</h2></header>
    {{> wedding-form}}
  </section>"""


def use_case_entry(u):
    others = [(o["nav"], o["slug"]) for o in USE_CASES if o is not u]
    extra = (
        f"""
  <section class="qa" aria-labelledby="hub-title">
    <h2 id="hub-title" data-split>Part of our white label service</h2>
    <p class="answer" data-reveal>Water for {u['key']} is one part of our {HUB_ANCHOR}. Each carton is 74% FSC-certified paperboard and BPA-free, with a resealable cap. Read more about <a href="/water-in-gabletop-pak/">water in Gable Top Pak</a> and <a href="/sustainability/">sustainable water packaging</a>.</p>
  </section>"""
        + _form_section(u.get("form", ""))
        + links_section("Branded water for other businesses", others, "more-uses")
    )
    # Hero cartons: the client's new mockups only (19 Nov 2026). Restaurant has no mockup of its own, so it leads with the cafe one.
    sku = {"/white-label-carton-water-for-weddings/": "wedding", "/white-label-carton-water-for-hotels/": "hotel", "/white-label-carton-water-for-restaurants/": "cafe", "/white-label-carton-water-for-cafes/": "cafe", "/white-label-carton-water-for-corporate/": "corporate", "/white-label-carton-water-for-events/": "run"}[u["slug"]]
    file = sku
    sats = {"wedding": "hotel,cafe", "hotel": "wedding,corporate", "cafe": "hotel,wedding", "corporate": "hotel,run", "run": "corporate,cafe"}[sku]
    wl = WL.get(u["slug"], {})
    return dict(u, faq=u["faq"], ink="#ffffff", cartons=f"{sku},{sats}", kicker=wl.get("eyebrow", u["kicker"]), image=f"{IMG}{file}-water-carton-v2.webp", stat=STAT, extra="", extra_html=extra)


CERT_FAQ = ["Is your water BIS certified and FSSAI licensed?",
            "Yes. Packaged drinking water is made to IS 14543 and natural mineral water to IS 13428, the BIS standards for each, and both are filled at FSSAI-licensed plants."]


def _join(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _kw(text, name):
    """City pages target "white label water bottles <city>" (owner, 20 Nov 2026), not "water carton manufacturers"."""
    text = re.sub(rf"Custom branded water carton manufacturers serving {re.escape(name)}\. Paper", f"White label water bottles in {name}: paper", text)
    text = text.replace(f"Custom branded water carton manufacturers serving {name}", f"White label water bottles in {name}")
    return text.replace("330 ml, 500 ml or 750 ml carton bottles", "250 to 750 ml carton bottles (natural mineral water up to 600 ml)") \
               .replace("Choose 330 ml, 500 ml or 750 ml carton bottles", "Choose 250 to 750 ml carton bottles (natural mineral water up to 600 ml)")


def city_entry(c):
    name = c["city"]
    desc = _kw(c["desc"], name)
    for add in (" Your name on every carton, filled at our own plants.", " Printed with your name."):
        if len(desc) < 130 and len(desc) + len(add) <= 158:  # short descriptions waste the snippet
            desc = desc.replace(" Request a quote.", add + " Request a quote.")
    c = dict(c, hook=_kw(c["hook"], name), desc=desc, faq=[[q, _kw(a, name)] for q, a in c["faq"]])
    x = CITY_X[name]
    uses = [USE_LINK[k.rstrip("s")] for k in sorted(c["uses"], key=lambda k: k != "hotels")]  # hotels first: 'branded water bottles for hotels in <city>'  # a wrong key must fail the build, not empty the page
    use_links = [(f"{u['nav']} in {name}", u["slug"]) for u in uses]
    extra = (
        f"""
  <section class="qa" aria-labelledby="market-title">
    <h2 id="market-title" data-split>{x['market_title']}</h2>
    <p class="answer" data-reveal>{x['market']}</p>
  </section>
  <section class="qa" aria-labelledby="plant-title">
    <h2 id="plant-title" data-split>Where your {name} water is filled</h2>
    <p class="answer" data-reveal>{c['plant']} <a href="/contract-manufacturing/#plants">See all four plants on the map</a>.</p>
  </section>
  <section class="qa" aria-labelledby="why-title">
    <h2 id="why-title" data-split>{x['why_title']}</h2>
    <p class="answer" data-reveal>{c['why']}</p>
  </section>"""
        + links_section(f"Branded water solutions in {name}", use_links + ([("Start your own water brand", "/contract-manufacturing/")] if c.get("own_brand") else []) + [("White label water bottles", "/white-label-carton-water/")], "city-uses")
        + links_section(f"Branded water beyond {name}", [l for l in CITY_LINKS if l[0] != name][:6], "more-cities")
    )
    return {
        "slug": f"/white-label-water-bottles-{c['slug']}/", "city_name": name, "state": c["state"],
        "title": c.get("title", f"White Label Water Bottles in {name} | Gable Top Pak"),
        "desc": c["desc"],
        "name": f"{name} water", "crumb": f"White label water bottles in {name}", "word": c["word"],
        "flood": c["flood"], "flood2": c["flood2"], "ink": "#ffffff", "cartons": "hotel,wedding,corporate", "image": IMG + "hotel-water-carton-v2.webp",
        "kicker": f"Locations / {name}", "h1": c.get("h1", f"White label water bottles in {name}"), "lede": c["hook"],
        "answer_q": f"How do I order white label water bottles in {name}?",
        "answer": c["answer"],
        "range_title": f"Branded water bottles for {_join([u['key'] for u in uses])} in {name}",
        "range": [card(f"{u['nav']}", f"{_use_line(u, name)}", USE_ART[u["slug"]]) for u in uses],
        "steps_title": x["steps_title"], "sizes_title": x["sizes_title"], "sizes_line": x["sizes_line"],
        "steps": c["steps"],
        "sizes": [250, 330, 500, 600, 750], "stat": None, "extra": "", "extra_html": extra,
        "closing": f"Put your brand <em>on the water in {name}.</em>",
        "faq": c["faq"], "is_city": True,
    }


def _use_line(u, city):
    return {
        "events": f"Water for marathons, festivals and expos in {city}, with room for sponsors.",
        "wedding": f"Personalised cartons with names and monogram for weddings and events in {city}.",
        "hotel": f"Your property's logo in rooms, restaurants and banquets in {city}.",
        "restaurant": f"Your own water at the table, with a QR code that links to your menu, for {city} restaurants.",
        "cafe": f"A grab-and-go carton in your cafe's colours, on counters across {city}.",
        "corporate": f"Company logo water for offices, conferences and client gifting in {city}.",
        "private": f"Launch your own water brand from {city}, without building a plant.",
    }[slug_key(u["slug"])]



HUB_H2 = {
    "/white-label-carton-water-for-weddings/": "Wedding water bottles, part of our white label service",
    "/white-label-carton-water-for-hotels/": "Hotel branded water, part of our white label service",
    "/white-label-carton-water-for-restaurants/": "Restaurant water branding, part of our white label service",
    "/white-label-carton-water-for-cafes/": "Cafe water branding, part of our white label service",
    "/white-label-carton-water-for-corporate/": "Company logo water bottles, part of our white label service",
    "/white-label-carton-water-for-events/": "Event water bottles, part of our white label service",
    "/private-label-water/": "Create your own water brand with our white label service",
}


def _wl_body(entry):
    """White labeling sub-page sections, in the client's preview order, with our cartons."""
    u, wl = entry, WL[entry["slug"]]
    arts = [r[2:] for r in u["range"]]  # (img, alt, colour) of this page's cartons
    tags = "".join(f"<li>{t}</li>" for t in wl["tags"])
    prints = "".join(f'<li><span class="mono">0{i + 1}</span><h3>{h}</h3><p>{d}</p></li>' for i, (h, d) in enumerate(wl["prints"]))
    n = len(wl["sizes"])
    sizes = "".join(
        f'<article class="rcard" style="--c:{arts[i % len(arts)][2]}"><div class="rcard__img"><img src="{arts[i % len(arts)][0]}" alt="{h} {u["name"].lower()} carton" loading="lazy" width="{wh(arts[i % len(arts)][0])[0]}" height="{wh(arts[i % len(arts)][0])[1]}"></div><h3>{h}</h3><p>{d}</p></article>'
        for i, (h, d) in enumerate(wl["sizes"]))
    steps = "".join(f'<li data-reveal><span class="n">0{i + 1}</span><div><h3>{h}</h3><p>{d}</p></div></li>' for i, (h, d) in enumerate(wl["steps"]))
    more = "".join(
        f'<article class="rcard" style="--c:{USE_ART[o["slug"]][2]}"><a class="rcard__img" href="{o["slug"]}"><img src="{USE_ART[o["slug"]][0]}" alt="" loading="lazy" width="{wh(USE_ART[o["slug"]][0])[0]}" height="{wh(USE_ART[o["slug"]][0])[1]}"></a><h3><a href="{o["slug"]}">{o["nav"]}</a></h3><p>{WL[o["slug"]]["closing"]}</p></article>'
        for o in USE_CASES if o["slug"] != u["slug"])
    hub = f"""
  <section class="qa" aria-labelledby="hub-title">
    <h2 id="hub-title" data-split>{HUB_H2.get(u["slug"], "Part of our white label service")}</h2>
    <p class="answer" data-reveal>{wl['hub_copy']}</p>
  </section>"""
    return f"""
  <section class="qa" aria-labelledby="qa-title">
    <h2 id="qa-title" data-split>{wl['qa_q']}</h2>
    <p class="answer answer--lg" data-reveal>{wl['qa_a']}</p>
  </section>
  <section class="band band--paper2" aria-labelledby="uses-title">
    <h2 id="uses-title" data-split>{wl['uses_title']}</h2>
    <ul class="tag-wall" data-reveal-group>{tags}</ul>
  </section>
  <section class="band" aria-labelledby="prints-title">
    <h2 id="prints-title" data-split>{wl['prints_title']}</h2>
    <ul class="wlgrid" data-reveal-group>{prints}</ul>
  </section>
  <section class="range" aria-labelledby="sizes-title">
    <h2 id="sizes-title" data-split>{wl['sizes_title']}</h2>
    <div class="range__grid range__grid--{2 if n == 2 else 4 if n == 4 else 3}" data-reveal-group>{sizes}</div>
  </section>
  <section class="band band--ink" aria-labelledby="how-title">
    <h2 id="how-title" data-split>{wl['steps_title']}</h2>
    <ol class="howsteps">{steps}</ol>
  </section>{hub}{_form_section(u.get("form", ""))}
  <section class="closing" style="--c:{u['flood2']};--t:#ffffff">
    <h2 data-split>{wl['closing']}</h2>
    <a class="btn btn--lg" href="/get-a-quote/" data-magnetic><span>Talk to our team</span></a>
  </section>
  <section class="range" aria-labelledby="more-title" style="padding-top:clamp(70px, 9vw, 130px)">
    <h2 id="more-title" data-split>Water for every table</h2>
    <div class="range__grid range__grid--3" data-reveal-group>{more}</div>
  </section>
"""


def render_landing(entry):
    page, main = render_application(entry)
    page["bodyClass"] += " page-landing"
    if entry.get("is_city"):
        page.pop("product", None)
        page["service"] = {
            "name": f"Custom branded water carton manufacturing for {entry['city_name']}",
            "type": "White-label and private-label water in gable top cartons",
            "desc": entry["answer"],
            "area": ([{"@type": "City", "name": "Bengaluru"}, {"@type": "State", "name": "Karnataka"}] if entry["city_name"] == "Bengaluru" else [{"@type": "State" if entry["city_name"] in {"Goa", "Punjab", "Gujarat", "Himachal Pradesh", "Kerala"} else "City", "name": entry["city_name"]}]),
        }
    else:
        # client's white labeling layout: hero stays, everything up to the FAQ is rebuilt
        a, b = main.index('<div class="after"'), main.index('  <section class="ask"')
        a = main.index('>', a) + 1
        main = main[:a] + _wl_body(entry) + main[b:]
        page["crumbs"] = [{"name": "White label", "url": "/white-label-carton-water/"}, {"name": entry["crumb"], "url": entry["slug"]}]
        page["service"] = {
            "name": entry["name"], "type": "White-label and private-label water in gable top cartons", "desc": entry["answer"],
        }
    return page, main


def all_entries():
    return [use_case_entry(u) for u in USE_CASES] + [city_entry(c) for c in CITIES]

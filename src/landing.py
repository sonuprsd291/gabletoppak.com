"""Use-case and city landing pages. One data entry per page, rendered with the application page template.

Facts come from the existing pages (sizes, materials, plants, timings). Keep every claim checkable: no made-up clients,
prices, regulations or local offices. There are no offices in these cities, so city pages use Service schema with
areaServed, never LocalBusiness (owner's decision, 6 Nov 2026).
"""
from applications import render_application

STAT = ("9.3 Mt", "India emits about 9.3 million tonnes of plastic pollution a year, around a fifth of the global total.", "Cottom et al., Nature, 2024", "https://www.nature.com/articles/s41586-024-07758-6")
IMG = "/assets/img/cartons/"
MINERAL = (IMG + "nice-water-natural-mineral-water-carton.webp", "Natural mineral water in a printed gable top carton", "#4f9fd4")
DRINKING = (IMG + "aqua-veda-packaged-drinking-water-carton.webp", "Packaged drinking water in a printed gable top carton", "#0e9fd8")
ALKALINE = (IMG + "klyn-naturally-alkaline-water-carton.webp", "Alkaline water in a printed gable top carton", "#2c2433")
FLAVOUR = (IMG + "orange-flavoured-water-carton.webp", "Flavoured water in a printed gable top carton", "#f28c28")

from whitelabel_content import WL


def ex(file, alt, colour):
    """Example branded carton (made-up brand), from ops/carton-art."""
    return (IMG + file + "-water-carton.webp", alt, colour)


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
USE_ART = {"/wedding-water/": WED_MAIN, "/hotel-water/": HOTEL_ROOM, "/restaurant-water/": REST_TABLE, "/cafe-water/": CAFE_PHOTO, "/corporate-water/": CORP_OFFICE, "/events-water/": EVT_RUN, "/private-label-water/": BRAND}


def card(title, text, art):
    return (title, text, art[0], art[1], art[2])


USE_CASES = [
    {
        "slug": "/wedding-water/", "key": "weddings", "nav": "Wedding water",
        "title": "Custom Water Bottles for Weddings | Gable Top Pak",
        "desc": 'Custom water bottles for weddings in paper carton bottles. Print your names, monogram and date for every function. Request a quote from Gable Top Pak.',
        "name": "Wedding water", "crumb": "Wedding water", "word": "Wedding",
        "flood": "#b4235f", "flood2": "#8d1a4a",
        "kicker": "Use case / Weddings", "h1": "Custom water bottles for weddings",
        "lede": 'Personalised paper carton bottles for your wedding, printed with your names, monogram and date. Match the design to your invitation and plan water across welcome hampers, ceremonies and receptions.',
        "answer_q": 'How do custom water bottles for weddings work?',
        "answer": 'Custom water bottles for weddings are personalised drinking-water packs for your guests. Ours are paperboard carton bottles rather than plastic bottles, with space for your names, date, monogram and event details. Choose a size for each function, approve the artwork and confirm the delivery venue. We handle printing, water filling and packing; first delivery typically takes 3 to 5 weeks from artwork approval.',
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
        "faq": [['What is a wedding carton bottle?', 'A wedding carton bottle is a paperboard gable top water pack with a resealable cap, printed with your names and wedding design. Your artwork can cover four sides of the carton bottle.'], ['Which sizes can we choose for wedding water?', 'The wedding range shown here includes 250 ml and 330 ml cartons. Tell us how you will serve the water at each function and ask the team to confirm the size and quantity for your order.'], ['What is the minimum order for wedding water cartons?', 'Our wedding enquiry form starts at 5,000 cartons. Share your total requirement and the number of designs; the team will confirm the production quantity for each design in the quotation.'], ['How far ahead should we order?', 'Allow time for the design as well as production. First delivery typically takes 3 to 5 weeks from artwork approval, depending on the order. Start around six weeks before the first function and confirm the delivery date with the team.'], ['Can planners or venues order on behalf of the couple?', 'Yes. A planner, caterer or venue can coordinate the enquiry and receiving arrangements. Nominate one person to give final artwork approval so the names, dates and design are confirmed before printing.'], ['Can different functions have different designs?', 'Yes. Share the design and quantity required for each function. Each artwork needs its own approval, and the team will confirm the batch quantities and production plan.'], ['Where can wedding water be delivered?', 'Our wedding enquiry form includes Delhi, Mumbai, Pune, Hyderabad, Udaipur, Goa, Jaipur, Chennai, Bengaluru, Ahmedabad, Vadodara, Chandigarh, Amritsar and Ludhiana. For another location, include the venue details so supply can be checked.']],
    },
    {
        "slug": "/hotel-water/", "key": "hotels", "nav": "Hotel water",
        "title": "Custom Water Bottles for Hotels in India | Gable Top Pak",
        "desc": 'Custom water bottles for hotels in branded paper carton bottles. Plan sizes for rooms, restaurants and banquets with Gable Top Pak. Request a quote.',
        "name": "Hotel water", "crumb": "Hotel water", "word": "Hotels",
        "flood": "#0f6b5f", "flood2": "#0b5148",
        "kicker": "Use case / Hotels and resorts", "h1": "Custom water bottles for hotels",
        "lede": 'Branded paper carton bottles for hotel rooms, restaurants, banquets and spa service. Serve your own water in a resealable gable top carton bottle that carries your property identity.',
        "answer_q": 'What should hotels consider when ordering branded water?',
        "answer": 'Custom water bottles for hotels can be supplied as printed gable top carton bottles carrying your property name, logo and guest information. Plan separately for rooms, restaurants, meetings and banquets: each setting may need a different size or replenishment schedule. Gable Top Pak handles sourcing, carton printing, filling and delivery, while you approve the water type, artwork and order volume.',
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
            ("One supplier from source to store room", "We handle sourcing, licences, filling, quality checks and delivery, so your team only places the order."),
        ],
        "sizes": [330, 500, 750],
        "closing": "Make the water in the room <em>part of the stay.</em>",
        "faq": [['Which water types can a hotel choose?', 'Our current range includes natural mineral water, packaged drinking water and alkaline water. Ask the team to confirm availability for your property, chosen carton and order volume.'], ['Which sizes suit rooms and banquets?', 'The hotel range includes 330 ml, 500 ml and 750 ml. Plan the size around your serving style: a meeting place setting, an in-room welcome and restaurant service may need different quantities.'], ['Can a hotel group use one design across properties?', 'Yes. Share the properties, delivery locations and quantities. You can discuss one group design or property-specific artwork, with production quantities confirmed for each design.'], ['Can we print guest service QR codes?', 'Yes. Link to your guest directory, dining page or booking service. Check the destination and scan the code on the proof before approving production.'], ['How should we plan recurring hotel orders?', 'Estimate normal usage separately from banquets and seasonal peaks. Share the forecast, receiving arrangements and storage capacity so the team can discuss order quantities and delivery planning.'], ['How long does the first hotel water order take?', 'First delivery typically takes 3 to 5 weeks from artwork approval. Confirm the schedule for your volume and delivery location before tying it to a property opening or major event.']],
    },
    {
        "slug": "/restaurant-water/", "key": "restaurants", "nav": "Restaurant water",
        "title": "Custom Branded Water Bottles for Restaurants | Gable Top Pak",
        "desc": 'Custom branded water bottles for restaurants in paper carton bottles. Add your logo and menu QR for table service and takeaway. Request a quote.',
        "name": "Restaurant water", "crumb": "Restaurant water", "word": "Dining",
        "flood": "#c2410c", "flood2": "#9a3412",
        "kicker": "Use case / Restaurants", "h1": "Custom branded water bottles for restaurants",
        "lede": 'Your restaurant’s water, in branded paper carton bottles for table service, takeaway and delivery. Print your identity and a menu QR code on four panels, with a resealable cap for pouring.',
        "answer_q": 'How can restaurants introduce their own branded water?',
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
        "slug": "/cafe-water/", "key": "cafes", "nav": "Cafe water",
        "title": "Branded Water Bottles for Cafes | Gable Top Pak",
        "desc": 'Branded water bottles for cafes in printed paper carton bottles. Add your logo and menu QR for counter and takeaway service. Request a quote.',
        "name": "Cafe water", "crumb": "Cafe water", "word": "Cafes",
        "flood": "#6d4c2f", "flood2": "#553a23",
        "kicker": "Use case / Cafes", "h1": "Branded water bottles for cafes",
        "lede": 'Paper carton bottles that match your cafe’s counter, takeaway bags and visual identity. Serve branded water with your logo, social handle or menu QR code across four printable sides.',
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
        "faq": [['Can a single cafe order its own branded water?', 'Yes. Share your expected usage, preferred size and delivery location. The team will confirm the suitable order quantity and pricing; a small serving size does not mean a short printing run.'], ['Which sizes are shown in the cafe range?', 'This page features 250 ml and 330 ml paper cartons. If you need another size, include it in the enquiry so the team can confirm options for your water type and order.'], ['Can we add a loyalty or menu QR code?', 'Yes. Provide a link you control and check the code on the proof. A maintained destination lets you update the menu or loyalty information without changing the printed link.'], ['Can we change the artwork for another season?', 'Yes. Discuss the new design when planning the next order. Printing quantity, proof approval and production timing need to be confirmed for each artwork.'], ['Does carton water also suit takeaway service?', 'A resealable cap makes the format suitable to consider for takeaway. Share the size and expected volume so the team can assess the order alongside your storage and serving needs.'], ['Can you help with packaging for a dairy-based cafe drink?', 'Gable top cartons are also used for refrigerated dairy drinks. See <a href="/dairy-in-gabletop-pak/">milk carton packaging</a> and send the formulation, filling and cold-chain requirements for a separate assessment.']],
    },
    {
        "slug": "/corporate-water/", "key": "offices", "nav": "Corporate water",
        "title": "Corporate Branded Water Bottles with Logo | Gable Top Pak",
        "desc": 'Corporate branded water bottles in paper carton bottles with your company logo. Plan water for offices, conferences and launches. Request a quote.',
        "name": "Corporate water", "crumb": "Corporate water", "word": "Corporate",
        "flood": "#1e3a8a", "flood2": "#172c6b",
        "kicker": "Use case / Offices and events", "h1": "Corporate branded water bottles",
        "lede": 'Company-branded paper carton bottles for meeting rooms, conferences and product launches. Put your logo, event identity and useful QR links on resealable water packs.',
        "answer_q": 'What should corporate branded water bottles include?',
        "answer": 'Corporate branded water bottles are water packs printed with your company or event identity. Gable Top Pak supplies them as paperboard carton bottles, with space for a logo, message and QR code. Use a reusable company design for regular office supply or an event-specific design for a conference or launch. Confirm the delivery site, serving date, carton size and quantity when requesting a quote.',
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
        "faq": [['Can we order company logo water for everyday office use?', 'Yes. Share estimated monthly usage, preferred size and delivery addresses. Discuss a reusable company design for repeat orders and keep event-specific requirements separate.'], ['Can we create artwork for one conference or launch?', 'Yes. Share the date, attendee estimate and event artwork early. Confirm the printing quantity for that design and the delivery schedule before approving production.'], ['Can several offices receive the same design?', 'List each office address, quantity and receiving contact. The team will assess the delivery arrangement and confirm whether a shared production order suits your requirements.'], ['Can the cartons be used in a sponsored water campaign?', 'Yes. For water distributed free to recipients with advertiser-funded artwork, see our <a href="/free-water-campaign/">free water advertising service</a>. Confirm the campaign and distribution responsibilities separately.'], ['How does the planting programme relate to our order?', 'Under the Grow Billion Trees programme, every 1,000 Gable Top Pak cartons plant ten trees. See <a href="/sustainability/">the sustainability programme</a> for the calculator and information about planting and monitoring.'], ['What should a corporate procurement enquiry include?', 'Send the company name, use case, water type, carton size, quantity and delivery locations. Include the artwork status, event date if relevant, and the person coordinating the approval.']],
    },
    {
        "slug": "/events-water/", "key": "events", "nav": "Event water",
        "title": 'Branded Water for Events & Sponsors | Gable Top Pak',
        "desc": 'Branded water for events in paper carton bottles. Plan event artwork, sponsor panels and venue delivery with Gable Top Pak. Request a quote.',
        "name": "Event water", "crumb": "Event water", "word": "Events",
        "flood": "#1bb1ad", "flood2": "#0b6f6f",
        "kicker": "Use case / Events and sport", "h1": "Branded water for events and marathons",
        "lede": 'Branded paper carton bottles for conferences, festivals, sports and sponsor activations. Plan the artwork, serving points and delivery schedule around your event audience.',
        "answer_q": 'How do you plan branded water for events?',
        "answer": 'Branded water for events combines drinking water with the event identity on a printed paperboard carton bottle. Use the panels for the event name, sponsor artwork and a QR code to the programme or venue map. Confirm the attendee estimate, distribution points and delivery deadline early. For sports events, choose the pack size and serving method with the organiser rather than assuming one format suits every station.',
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
        "faq": [['Can sponsors share the event water carton artwork?', 'Yes. Agree the sponsor identities and printable panel allocations in the brief. The final design must also leave room for required product information, and each stakeholder should approve it before printing.'], ['Can we order water for a marathon or sports event?', 'Share the route or venue, participant estimate, serving points and deadline. Discuss the pack size and handout method with the organiser so the carton format suits the event plan.'], ['Are QR scan reports included with the cartons?', 'Printing a QR code does not automatically provide reporting. Use a destination or tracking service you manage, and agree the measurement setup before including scan reporting in a sponsor proposal.'], ['Is branded event water always free to the recipient?', 'No. It can be supplied for guest service, sale or sponsored handouts. In a <a href="/free-water-campaign/">free water advertising campaign</a>, the advertiser or sponsor funds the agreed costs and the recipient receives the water free.'], ['How much lead time does event water need?', 'First delivery typically takes 3 to 5 weeks from artwork approval. Allow additional time to collect sponsor approvals, and confirm the required delivery date with the team before committing to the event.'], ['What should we include in an event water enquiry?', 'Send the date, venue, estimated audience, carton size, quantity and delivery points. Add sponsor artwork requirements and the name of the person who can approve the final design.']],
    },
    {
        "slug": "/private-label-water/", "key": "water brands", "nav": "Private label water",
        "title": "Private Label Water Manufacturer in India | Gable Top Pak",
        "desc": 'Private label water manufacturer for branded paper carton bottles. Plan your water type, artwork, filling and delivery with Gable Top Pak. Get a quote.',
        "name": "Private label water", "crumb": "Private label water", "word": "Private",
        "flood": "#0e7490", "flood2": "#0b5c72",
        "kicker": "Use case / Your own water brand", "h1": "Private label water manufacturer in India",
        "lede": 'Launch your own water brand in printed paper carton bottles. Choose the water type, pack size and route to market while we coordinate sourcing, printing, filling and delivery.',
        "answer_q": 'What does a private label water manufacturer handle?',
        "answer": 'A private label water manufacturer produces water for sale under your own brand. Gable Top Pak coordinates water sourcing, printed paperboard carton bottles, filling, quality checks and delivery. You decide the brand identity, target customer and sales channel. Start with the intended market, water type, carton size and launch volume so the team can prepare a production proposal without you setting up a filling plant.',
        "range_title": "Choose the water for your brand",
        "range": [
            card("Natural mineral water", "From the foothills of the Himalayas, for a premium positioning with nothing added to enhance the taste.", MINERAL),
            card("Packaged drinking water", "Purified through multiple filtration and mineralisation stages, for everyday and volume brands.", DRINKING),
            card("Alkaline water", "Water with essential nutrients, for brands with a wellness positioning.", ALKALINE),
        ],
        "steps_title": "How to launch your own water brand",
        "steps": [
            ("Define the brand", "Choose your water type, carton size and target customers. Our team advises on what fits your market."),
            ("Design the carton", "Send your logo and guidelines, or work with our designers. You get four sides of print space and limitless colour options."),
            ("Launch to market", "We handle sourcing, licences, filling, quality control and delivery, so you can focus on selling."),
        ],
        "sizes": [330, 500, 750],
        "closing": "Launch the water brand <em>nobody can ignore.</em>",
        "faq": [['What does a private label water manufacturer provide?', 'Gable Top Pak coordinates water sourcing, custom-printed paperboard cartons, filling, quality checks and delivery for water sold under your brand. You develop the brand, sales channels and customer relationships.'], ['How is private label water different from white label water?', 'Both involve water supplied under your brand. The terms can overlap; a private label brief often focuses on developing a retail range, while white label orders also include branded water for hospitality and events. Agree the exact water, packaging and production requirements in your proposal.'], ['Can we start a water brand without owning a filling plant?', 'Yes. You can discuss a production arrangement with Gable Top Pak rather than setting up your own filling line. Share your market, water type and expected volume so the team can assess a practical starting order.'], ['Which water types and carton sizes can we discuss?', 'Our existing range includes natural mineral, packaged drinking and alkaline water. This page shows 250 ml, 330 ml, 500 ml and 750 ml cartons. Confirm the available water and size combination for your production order.'], ['What determines the minimum order and price?', 'The chosen water, carton size, total quantity, number of artworks and delivery plan affect the proposal. Ask for the confirmed production quantity per design and full commercial terms for your intended range.'], ['Can we use our own specifications and artwork?', 'Send your proposed requirements and artwork for assessment. Finalise the available water specifications, product information, carton format and production responsibilities with the team before approving the pack.'], ['How long does it take to receive the first order?', 'First delivery typically takes 3 to 5 weeks from artwork approval. Brand development, specification discussions and artwork preparation take place before that point, so include them in the launch schedule.']],
    },
]

# Cities with new URLs. Delhi, Kerala and Bengaluru keep their existing article URLs: see gtp-blog inc/city-posts.php.
CITIES = [
    {
        "city": "Goa", "state": "Goa", "slug": "goa", "word": "Goa", "flood": "#0f766e", "flood2": "#0b5a54",
        "plant": "Maharashtra",
        "hook": 'Custom water supplier in Goa for resorts, beachside restaurants and destination weddings. Order your own branded paper water cartons, with artwork and delivery planned around your property or event.',
        "why": 'For a Goa resort, separate regular room and restaurant demand from wedding and banquet orders. Give the team the property address, storage arrangements and event dates so the quote can account for delivery as well as carton production.',
        "uses": ["hotels", "weddings", "restaurants"],
        "faq": [('Do you supply branded water for Goa resorts and hotels?', 'Yes. We print your design on paper cartons, fill the water and deliver for hotels and resorts in Goa. Share your property and expected volume on the quote form.'), ('Do you supply wedding water in Goa?', 'Yes, Goa is covered by our <a href="/wedding-water/">wedding water</a> form. Start early, because first delivery typically takes 3 to 5 weeks from artwork approval.'), ('Where would water for Goa come from?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('How should a Goa destination wedding plan its water order?', 'Confirm the venue and delivery contact before artwork approval. Include room hampers, transfers and each function in your quantity estimate. Share the first serving date so the team can check production and delivery timing.')],
    },
    {
        "city": "Hyderabad", "state": "Telangana", "slug": "hyderabad", "word": "Hyderabad", "flood": "#7c2d92", "flood2": "#612373",
        "plant": "Coimbatore",
        "hook": 'Custom water supplier in Hyderabad for business hotels, corporate campuses, conferences and weddings. Put your logo on paper water cartons and plan supply around your serving schedule.',
        "why": 'A conference order and recurring office supply need different plans. For Hyderabad, share the delivery sites, monthly office usage or conference attendance, and whether the cartons need company artwork or a one-off event design.',
        "uses": ["corporate", "hotels", "weddings"],
        "faq": [('Do you supply corporate branded water in Hyderabad?', 'Yes. We print your logo on paper cartons for offices, conferences and events in Hyderabad. Share your quantity and date on the quote form.'), ('Do you deliver wedding water to Hyderabad?', 'Yes, Hyderabad is covered by our <a href="/wedding-water/">wedding water</a> form.'), ('Which water can I order in Hyderabad?', 'Natural mineral, packaged drinking and alkaline water are available, depending on the plant that serves your order. Packaged drinking water is produced in Coimbatore, and our team will confirm the right plant.'), ('Can we plan corporate water for several Hyderabad offices?', 'List each delivery address and the expected quantity per site. Confirm whether every office will use the same design and ask the team to quote the delivery arrangement alongside production.')],
    },
    {
        "city": "Chennai", "state": "Tamil Nadu", "slug": "chennai", "word": "Chennai", "flood": "#be123c", "flood2": "#9a0f31",
        "plant": "Coimbatore",
        "hook": 'Custom water supplier in Chennai for restaurants, corporate offices, wedding venues and hospitality brands. Order printed paper cartons with your own branding and a delivery plan for your business.',
        "why": 'For Chennai restaurants and wedding venues, plan around how water is served: individual settings, takeaway orders or function counters. Send the preferred carton size, venue details and expected usage so production and delivery can be quoted together.',
        "uses": ["restaurants", "corporate", "weddings"],
        "faq": [('Is your water plant close to Chennai?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Do you supply wedding water in Chennai?', 'Yes, Chennai is covered by our <a href="/wedding-water/">wedding water</a> form.'), ('Can a Chennai restaurant order its own branded water?', 'Yes. See <a href="/restaurant-water/">water for restaurants</a> or share your expected volume on the quote form.'), ('What should a Chennai restaurant share before ordering?', 'Share the number of outlets, expected monthly usage, carton size and delivery addresses. Include your logo and any menu QR code, and identify who will approve the design proof.')],
    },
    {
        "city": "Coimbatore", "state": "Tamil Nadu", "slug": "coimbatore", "word": "Coimbatore", "flood": "#15803d", "flood2": "#116331",
        "plant": "Coimbatore",
        "hook": 'Custom water supplier in Coimbatore for hospitality, corporate teams and private label brands. Launch or serve water in paper cartons printed with your own identity.',
        "why": 'Coimbatore businesses can use one design for regular corporate or hospitality supply, or develop a separate private label retail range. Explain whether the cartons will be served to guests or sold through a channel so the team can assess the packaging brief.',
        "uses": ["private", "corporate", "hotels"],
        "faq": [('Do you produce water in Coimbatore?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can I start a private label water brand in Coimbatore?', 'Yes. See <a href="/private-label-water/">private label water</a>. We handle sourcing, filling, printing and delivery, so you do not need your own plant.'), ('Can I get natural mineral water in Coimbatore?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('What does a Coimbatore private label enquiry need?', 'Send the intended sales channel, water type, carton size, first-order quantity and artwork status. Ask for the production and delivery arrangements to be confirmed before planning your launch.')],
    },
    {
        "city": "Gurgaon", "state": "Haryana", "slug": "gurgaon", "word": "Gurgaon", "flood": "#1d4ed8", "flood2": "#173fae",
        "plant": "Haryana",
        "hook": 'Custom water supplier in Gurgaon for offices, business hotels, restaurants and company events. Serve your own branded water in paper cartons with room for your logo and campaign message.',
        "why": 'For Gurgaon office supply, estimate recurring meeting-room and visitor use separately from conferences or launches. A company design can support repeat orders; event-specific artwork needs its own approval and quantity plan.',
        "uses": ["corporate", "hotels", "restaurants"],
        "faq": [('Is your plant close to Gurgaon?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Do you supply corporate water bottles with logo in Gurgaon?', 'Yes. See <a href="/corporate-water/">corporate branded water</a> or share your quantity on the quote form.'), ('How soon can a Gurgaon office receive its first order?', 'First delivery typically takes 3 to 5 weeks from artwork approval, depending on quantity and design.'), ('Can Gurgaon offices use the same artwork for repeat orders?', 'Yes. Keep a record of the approved artwork and share your next required quantity and delivery date. The team will confirm the current production schedule and commercial terms for the repeat order.')],
    },
    {
        "city": "Chandigarh", "state": "Chandigarh", "slug": "chandigarh", "word": "Chandigarh", "flood": "#a16207", "flood2": "#7f4d05",
        "plant": "Haryana",
        "hook": 'Custom water supplier in Chandigarh for cafes, hotels, wedding planners and venues. Choose paper water cartons with artwork that fits your business or celebration.',
        "why": 'A Chandigarh cafe may need a house design for daily service, while a wedding planner needs names, dates and venue coordination. Define that purpose in the enquiry, then confirm the exact delivery address and required quantity.',
        "uses": ["cafes", "weddings", "hotels"],
        "faq": [('Do you supply wedding water in Chandigarh?', 'Yes, Chandigarh is covered by our <a href="/wedding-water/">wedding water</a> form.'), ('Where would water for Chandigarh come from?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can a Chandigarh cafe get its own branded water?', 'Yes. See <a href="/cafe-water/">water for cafes</a> and share your expected volume on the quote form.'), ('How can Chandigarh wedding planners coordinate artwork?', 'Nominate one person to collect the couple’s names, dates, monogram and design feedback. Confirm who can give final print approval, and share the venue receiving contact before production is scheduled.')],
    },
    {
        "city": "Punjab", "state": "Punjab", "slug": "punjab", "word": "Punjab", "flood": "#c2410c", "flood2": "#9a3412",
        "plant": "Haryana",
        "hook": 'Custom water supplier in Punjab for weddings, banquet venues, hotels and restaurants. Print your venue identity or wedding design on paper cartons and confirm supply for your city.',
        "why": 'For Punjab wedding and banquet orders, give the actual delivery city rather than only the state. Include the number of functions, guest estimates and venue contact so artwork quantities and delivery can be assessed together.',
        "uses": ["weddings", "restaurants", "hotels"],
        "faq": [('Do you deliver wedding water in Punjab?', 'Yes. Our <a href="/wedding-water/">wedding water</a> form covers Amritsar and Ludhiana. For another city, mention it under special requirements and we will check.'), ('Where would water for Punjab come from?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can a banquet hall have its own branded water?', "Yes. Your venue's name and QR code can go on all four sides of the carton. Share your expected volume on the quote form."), ('What details are needed for a banquet order in Punjab?', 'Share the city, venue address, event dates and approximate guest count per function. Mention whether the artwork belongs to the venue or to an individual wedding, and ask the team to confirm supply for that location.')],
    },
    {
        "city": "Indore", "state": "Madhya Pradesh", "slug": "indore", "word": "Indore", "flood": "#b91c1c", "flood2": "#931616",
        "plant": "Maharashtra",
        "hook": 'Custom water supplier in Indore for restaurants, cafes, conferences and company events. Serve water in printed paper cartons carrying your business identity and a menu or event link.',
        "why": 'For an Indore restaurant or cafe, decide whether the carton is for table service, counter sales or delivery. Choose artwork that works at the point of use and include a menu QR code only if you can keep its destination up to date.',
        "uses": ["restaurants", "cafes", "corporate"],
        "faq": [('Do you supply branded water in Indore?', 'Yes. Share your business, quantity and delivery location on the quote form, and our team will plan supply for you.'), ('Where would water for Indore come from?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can an Indore restaurant print a menu QR code?', 'Yes. All four sides are printable, including QR codes that link to menus or loyalty programmes. See <a href="/restaurant-water/">water for restaurants</a>.'), ('Can an Indore cafe use cartons for takeaway orders?', 'Share the expected takeaway volume and preferred size with the team. Confirm the carton and closure option, storage space and first delivery requirement before finalising the order.')],
    },
    {
        "city": "Gujarat", "state": "Gujarat", "slug": "gujarat", "word": "Gujarat", "flood": "#c026d3", "flood2": "#9b1fab",
        "plant": "Maharashtra",
        "hook": 'Custom water supplier in Gujarat for private label brands, corporate events and weddings. Order printed paper water cartons with production and delivery planned for your city.',
        "why": 'A Gujarat private label launch needs a different brief from a one-day event. Share the intended retail or hospitality channel for a brand launch; for weddings and conferences, give the serving date and venue. Include the actual delivery city in either case.',
        "uses": ["private", "weddings", "corporate"],
        "faq": [('Can I start a private label water brand in Gujarat?', 'Yes. See <a href="/private-label-water/">private label water</a>. We handle sourcing, filling, printing and delivery, so you can focus on selling.'), ('Do you deliver wedding water in Gujarat?', 'Yes. Our <a href="/wedding-water/">wedding water</a> form covers Ahmedabad and Vadodara. For another city, mention it under special requirements.'), ('Where would water for Gujarat come from?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can we request supply to more than one city in Gujarat?', 'List the cities, receiving addresses and quantities for each location. Tell the team whether delivery dates differ and whether the same artwork will be used, so the proposal can cover the full order.')],
    },
    {
        "city": "Himachal Pradesh", "state": "Himachal Pradesh", "slug": "himachal-pradesh", "word": "Himachal", "flood": "#0369a1", "flood2": "#02537f",
        "plant": "Uttarakhand",
        "hook": 'Custom water supplier in Himachal Pradesh for hotels, cafes, homestays and private label brands. Plan branded paper water cartons around your property location, storage and delivery needs.',
        "why": 'For a hill property, the delivery address and receiving arrangements are part of the packaging brief. Share the town, access details and seasonal demand estimate. Check which carton collections your local waste service accepts before making recycling claims to guests.',
        "uses": ["hotels", "cafes", "private"],
        "faq": [('Do you have a water plant in Himachal Pradesh?', 'The production site depends on the water type, available capacity and delivery location. Our team will confirm the filling plant and supply plan in your quotation.'), ('Can a homestay or small hotel order branded water?', 'Yes. Our packaging is designed for small businesses as well as established brands. Share your expected volume on the quote form and we will advise on a starting point.'), ("Are the cartons suitable for a hill station's sustainability goals?", 'Each carton is 74% FSC-certified paperboard and recyclable where carton recycling exists. Ask your local collection service what it accepts.'), ('What delivery details should a Himachal property provide?', 'Send the town, full property address, receiving contact and any vehicle access or unloading restrictions. Include your required date and storage capacity so the team can assess a suitable supply plan.')],
    },
]

USE_LINK = {u["slug"].strip("/").split("-")[0]: u for u in USE_CASES}
# Delhi, Kerala and Bengaluru stay at their article URLs.
CITY_POSTS = [
    ("Delhi", "/white-label-water-bottles-in-delhi-build-your-own-brand-easily/"),
    ("Kerala", "/white-label-water-bottles-in-kerala-custom-branding-private-label-packaging/"),
    ("Bengaluru", "/best-private-label-bottled-water-manufacturer-in-karnataka-for-growing-brands/"),
]
CITY_LINKS = CITY_POSTS + [(c["city"], f"/water-supplier-{c['slug']}/") for c in CITIES]
HUB_ANCHOR = '<a href="/white-labeling-services/">white label water bottle service</a>'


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
    sku = {"/wedding-water/": "wedding", "/hotel-water/": "hotel", "/restaurant-water/": "restaurant", "/cafe-water/": "cafe", "/corporate-water/": "corporate", "/events-water/": "run", "/private-label-water/": "mira"}[u["slug"]]
    file = {"mira": "private-label"}.get(sku, sku)
    wl = WL.get(u["slug"], {})
    return dict(u, ink="#ffffff", cartons=f"{sku},nice,klyn", kicker=wl.get("eyebrow", u["kicker"]), image=f"{IMG}{file}-water-carton.webp", stat=STAT, extra="", extra_html=extra)


def city_entry(c):
    name = c["city"]
    uses = [USE_LINK[k.rstrip("s")] for k in c["uses"]]  # a wrong key must fail the build, not empty the page
    use_links = [(f"{u['nav']} in {name}", u["slug"]) for u in uses]
    extra = (
        f"""
  <section class="qa" aria-labelledby="why-title">
    <h2 id="why-title" data-split>Why branded water matters in {name}</h2>
    <p class="answer" data-reveal>{c['why']}</p>
  </section>"""
        + links_section(f"Branded water solutions in {name}", use_links + [("White label water bottles", "/white-labeling-services/")], "city-uses")
        + links_section("Other places we supply", [x for x in CITY_LINKS if x[0] != name][:6], "more-cities")
    )
    return {
        "slug": f"/water-supplier-{c['slug']}/", "city_name": name, "state": c["state"],
        "title": f"Custom Water Supplier in {name} | Gable Top Pak",
        "desc": f"Custom branded water supplier in {name}, in printed paper cartons. White label water for hotels, restaurants, events and brands. Get a quote today."[:158],
        "name": f"{name} water", "crumb": f"Water supplier in {name}", "word": c["word"],
        "flood": c["flood"], "flood2": c["flood2"], "ink": "#ffffff", "cartons": "aqua,nice,klyn", "image": DRINKING[0],
        "kicker": f"Supply / {name}", "h1": f"Custom water supplier in {name}", "lede": c["hook"],
        "answer_q": f"How do I order custom branded water in {name}?",
        "answer": f"To order custom branded water in {name}, send us your logo, carton size and expected quantity. Gable Top Pak prints your design on all four sides of a paper carton, fills it with natural mineral, packaged drinking or alkaline water, and delivers it to you. First delivery typically takes 3 to 5 weeks from artwork approval.",
        "range_title": f"Who orders branded water bottles in {name}",
        "range": [card(f"{u['nav']}", f"{_use_line(u, name)}", USE_ART[u["slug"]]) for u in uses],
        "steps_title": "How it works",
        "steps": [
            ("Consult", f"Tell us about your business in {name}, the carton size you need and your expected volume."),
            ("Design", "Send your logo or work with our design team. All four sides of the carton are printable."),
            ("Deliver", f"We confirm the water type, filling plant and delivery plan for your order in {name} before scheduling production."),
        ],
        "sizes": [330, 500, 750], "stat": STAT, "extra": "", "extra_html": extra,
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
    }[u["slug"].strip("/").split("-")[0]]



HUB_H2 = {
    "/wedding-water/": "Wedding water bottles, part of our white label service",
    "/hotel-water/": "Hotel branded water, part of our white label service",
    "/restaurant-water/": "Restaurant water branding, part of our white label service",
    "/cafe-water/": "Cafe water branding, part of our white label service",
    "/corporate-water/": "Corporate branded water bottles, part of our white label service",
    "/events-water/": "Event water bottles, part of our white label service",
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
        f'<article class="rcard" style="--c:{arts[i % len(arts)][2]}"><div class="rcard__img"><img src="{arts[i % len(arts)][0]}" alt="{h} {u["name"].lower()} carton" loading="lazy" width="700" height="1540"></div><h3>{h}</h3><p>{d}</p></article>'
        for i, (h, d) in enumerate(wl["sizes"]))
    steps = "".join(f'<li data-reveal><span class="n">0{i + 1}</span><div><h3>{h}</h3><p>{d}</p></div></li>' for i, (h, d) in enumerate(wl["steps"]))
    more = "".join(
        f'<article class="rcard" style="--c:{USE_ART[o["slug"]][2]}"><a class="rcard__img" href="{o["slug"]}"><img src="{USE_ART[o["slug"]][0]}" alt="" loading="lazy" width="700" height="1540"></a><h3><a href="{o["slug"]}">{o["nav"]}</a></h3><p>{WL[o["slug"]]["closing"]}</p></article>'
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
            "name": f"Custom branded water supply in {entry['city_name']}",
            "type": "White-label and private-label water in gable top cartons",
            "desc": entry["answer"],
            "area": [{"@type": "State" if entry["state"] == entry["city_name"] else "City", "name": entry["city_name"]}],
        }
    else:
        # client's white labeling layout: hero stays, everything up to the FAQ is rebuilt
        a, b = main.index('<div class="after"'), main.index('  <section class="ask"')
        a = main.index('>', a) + 1
        main = main[:a] + _wl_body(entry) + main[b:]
        page["crumbs"] = [{"name": "White label", "url": "/white-labeling-services/"}, {"name": entry["crumb"], "url": entry["slug"]}]
        page["service"] = {
            "name": entry["name"], "type": "White-label and private-label water in gable top cartons", "desc": entry["answer"],
        }
    return page, main


def all_entries():
    return [use_case_entry(u) for u in USE_CASES] + [city_entry(c) for c in CITIES]

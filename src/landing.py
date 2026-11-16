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
        "desc": "Order custom water bottles for your wedding in printed paper cartons. Add names, monogram and date on all four sides. Get a quote from Gable Top Pak today.",
        "name": "Wedding water", "crumb": "Wedding water", "word": "Wedding",
        "flood": "#b4235f", "flood2": "#8d1a4a",
        "kicker": "Use case / Weddings", "h1": "Custom water bottles for weddings",
        "lede": "India's first gable top carton water for weddings: personalised water with your names, monogram and date, printed on all four sides of a paper carton.",
        "answer_q": "What are customised wedding water bottles?",
        "answer": "Customised wedding water bottles are drinking water packs printed with the couple's names, monogram, wedding date or event design. Gable Top Pak fills the water in a paper carton instead of a plastic bottle and prints your design on all four sides, so every guest holds a keepsake that matches your wedding theme. Choose 250 ml, 330 ml or 500 ml, and tell us your delivery city, quantity and date.",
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
        "sizes": [250, 330, 500],
        "closing": "Your wedding, on <em>every guest's</em> table.",
        "form": "wedding",
        "faq": [
            ("How much notice do you need for wedding water bottles?", "First delivery typically takes 3 to 5 weeks from artwork approval, and timing depends on quantity and design. Start at least 6 weeks before the wedding so there is time to approve the design."),
            ("What is the minimum order for customised wedding water?", "Wedding orders on our form start from 5,000 cartons. Choose the range closest to your guest list and number of events, and our team will confirm what fits."),
            ("Which cities do you deliver wedding water to?", "Our wedding form covers Delhi, Mumbai, Pune, Hyderabad, Udaipur, Goa, Jaipur, Chennai, Bengaluru, Ahmedabad, Vadodara, Chandigarh, Amritsar and Ludhiana. For another city, mention it under special requirements and we will check."),
            ("Can you design the carton for us?", "Yes. Send your invitation or theme and choose Need Design Assistance on the form. Our team prepares a design for your approval before anything is printed."),
            ("Are paper cartons better than plastic bottles at a wedding?", "They replace a plastic bottle with a carton made of 74% FSC-certified paperboard, and they give you four full sides for your design. They are recyclable where carton recycling exists, and the resealable cap lets guests carry them through the event."),
        ],
    },
    {
        "slug": "/hotel-water/", "key": "hotels", "nav": "Hotel water",
        "title": "Custom Water Bottles for Hotels in India | Gable Top Pak",
        "desc": "Custom branded water bottles for hotels and resorts, in eco-friendly paper cartons. Your logo on four sides, with filling and delivery handled. Get a quote.",
        "name": "Hotel water", "crumb": "Hotel water", "word": "Hotels",
        "flood": "#0f6b5f", "flood2": "#0b5148",
        "kicker": "Use case / Hotels and resorts", "h1": "Custom water bottles for hotels",
        "lede": "Hotel branded water in a paper carton: your logo in every room, restaurant and banquet, without running a bottling line or adding more plastic to your operation.",
        "answer_q": "How can a hotel get its own branded water?",
        "answer": "A hotel gets its own branded water through a white label supplier. Gable Top Pak sources and fills natural mineral, packaged drinking or alkaline water, prints your hotel's design on all four sides of a paper carton and delivers it. You approve the artwork and place the order. There is no plant to run, and first delivery typically takes 3 to 5 weeks from artwork approval.",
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
        "faq": [
            ("What sizes suit hotel rooms?", "White label water cartons come in 330 ml, 500 ml and 750 ml. Hotels often choose 500 ml or 750 ml for rooms and 330 ml for banquets and meetings. Our team can suggest a mix for your occupancy and outlets."),
            ("Can a hotel group use one design across properties?", "Yes. You can run one group design, or change the artwork for each property. Tell us your properties and volumes on the quote form, and we will advise how to plan the orders."),
            ("Which water types can a hotel choose?", "Natural mineral water, packaged drinking water and alkaline water. Availability depends on the plant closest to your property."),
            ("Is carton water safe for guests?", "Yes. The water touches only a food-grade inner layer, and the cartons are BPA-free. The layers keep out moisture, light and outside contaminants, and our plants maintain the necessary licences and quality-testing labs."),
        ],
    },
    {
        "slug": "/restaurant-water/", "key": "restaurants", "nav": "Restaurant water",
        "title": "Custom Branded Water Bottles for Restaurants | Gable Top Pak",
        "desc": "Custom branded water bottles for restaurants, in paper cartons with your logo and menu QR on four sides. Private label water, filled and delivered. Get a quote.",
        "name": "Restaurant water", "crumb": "Restaurant water", "word": "Dining",
        "flood": "#c2410c", "flood2": "#9a3412",
        "kicker": "Use case / Restaurants", "h1": "Custom branded water bottles for restaurants",
        "lede": "Private label water for restaurants: your logo at the table and on every delivery, in an eco-friendly water carton that does the work of a menu card.",
        "answer_q": "Why should a restaurant serve its own branded water?",
        "answer": "A restaurant that serves its own branded water puts its logo on the one item nearly every table orders. With Gable Top Pak, your design and a QR code to your menu or loyalty programme go on all four sides of a paper carton. We source and fill the water and deliver it, so you can offer your own water without any bottling equipment.",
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
        "sizes": [330, 500, 750],
        "closing": "The next thing on the table <em>is your brand.</em>",
        "faq": [
            ("Can a single restaurant order, or only chains?", "Both. Our packaging is designed for independent businesses and established brands. Share your outlets and expected monthly volume on the quote form and we will advise on the right starting point."),
            ("What can we print on the carton?", "Your logo, colours, messaging, social handles and QR codes that link to menus or loyalty programmes. All four sides are printable, and our design team can help."),
            ("How long does the first order take?", "First delivery typically takes 3 to 5 weeks from artwork approval. It depends on the order volume and the complexity of the design."),
            ("Do we need a licence to serve our own branded water?", "We identify the water source and maintain the licences for production. Ask our team what applies to your brand and market when you request a quote."),
        ],
    },
    {
        "slug": "/cafe-water/", "key": "cafes", "nav": "Cafe water",
        "title": "Branded Water Bottles for Cafes | Gable Top Pak",
        "desc": "Branded water bottles for cafes in paper cartons people photograph. Your logo, colours and QR code on all four sides, in 330 to 750 ml. Get a quote today.",
        "name": "Cafe water", "crumb": "Cafe water", "word": "Cafes",
        "flood": "#6d4c2f", "flood2": "#553a23",
        "kicker": "Use case / Cafes", "h1": "Branded water bottles for cafes",
        "lede": "White label water for cafes: a carton as considered as your coffee, in your own colours, on the counter and in every customer's photos.",
        "answer_q": "What is white label water for cafes?",
        "answer": "White label water for cafes is drinking water sold under the cafe's own name. Gable Top Pak sources and fills the water, prints your design on all four sides of a paper carton and delivers it to you. It gives you a counter product that carries your brand, and customers take it with them when they leave.",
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
        "sizes": [330, 500, 750],
        "closing": "Give your regulars something <em>to carry out.</em>",
        "faq": [
            ("Is this suitable for one small cafe?", "Yes. Our packaging is designed for entrepreneurial companies as well as established brands. Share your expected volume on the quote form and we will advise on the right starting point."),
            ("Which size sells best at a cafe counter?", "Most cafes look at 330 ml and 500 ml for grab-and-go, and 750 ml for customers staying longer. Our team can help you choose based on your space and customers."),
            ("Can we change the design for seasons or events?", "Yes. All four sides are printable, so you can plan a new design with a future order. Tell us what you have in mind when you ask for a quote."),
            ("Can you pack iced coffee or other drinks as well?", "Yes, gable top cartons also suit products such as iced coffee and flavoured dairy. See <a href=\"/dairy-in-gabletop-pak/\">dairy in Gable Top Pak</a> or ask our team about your recipe."),
        ],
    },
    {
        "slug": "/corporate-water/", "key": "offices", "nav": "Corporate water",
        "title": "Corporate Branded Water Bottles with Logo | Gable Top Pak",
        "desc": "Corporate branded water bottles with your company logo, in paper cartons. For offices, conferences, gifting and CSR, with printing and delivery handled.",
        "name": "Corporate water", "crumb": "Corporate water", "word": "Corporate",
        "flood": "#1e3a8a", "flood2": "#172c6b",
        "kicker": "Use case / Offices and events", "h1": "Corporate branded water bottles",
        "lede": "Company logo water bottles for offices, conferences and client gifting, in custom printed water cartons that show your plastic-reduction efforts in every meeting.",
        "answer_q": "What are corporate branded water bottles?",
        "answer": "Corporate branded water bottles are drinking water packs printed with a company's logo and message. Gable Top Pak makes them as paper cartons, with your design on all four sides and a QR code to any page you choose. Use them in offices, meetings, conferences, product launches and CSR programmes, while we handle the sourcing, filling and delivery.",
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
        "sizes": [330, 500, 750],
        "closing": "Put your brand <em>in every meeting.</em>",
        "faq": [
            ("Can we print a different design for one event?", "Yes. Tell us the event, quantity and date on the quote form. First delivery typically takes 3 to 5 weeks from artwork approval, so plan ahead for event dates."),
            ("Can we use branded water as a marketing campaign?", "Yes. A <a href=\"/free-water-campaign/\">free water campaign</a> hands out cartons carrying your ad at high-footfall places, and QR codes let you measure the response."),
            ("Are the cartons recyclable?", "Yes, where carton recycling exists. Recycling separates the paper fibre from the plastic and aluminium layers so the fibre can become new paper products."),
            ("Can you deliver to more than one office?", "Share your office locations and volumes on the quote form. Plants across India help keep logistics cost down, and our team will plan the delivery with you."),
        ],
    },
    {
        "slug": "/events-water/", "key": "events", "nav": "Event water",
        "title": "Branded Water for Events, Marathons and Festivals | Gable Top Pak",
        "desc": "Branded water for events: 250 and 330 ml paper cartons printed with your event and sponsor panels, for marathons, festivals, concerts and expos.",
        "name": "Event water", "crumb": "Event water", "word": "Events",
        "flood": "#1bb1ad", "flood2": "#0b6f6f",
        "kicker": "Use case / Events and sport", "h1": "Branded water for events and marathons",
        "lede": "At an event, water is the one thing everyone takes. Print it with your event, your sponsors and your QR codes, and thousands of people carry your brand around the venue.",
        "answer_q": "How does branded event water work?",
        "answer": "Branded event water is drinking water in cartons printed with the event's identity and, often, sponsor messages. Gable Top Pak designs the artwork, prints and fills 250 or 330 ml paperboard cartons and delivers them for aid stations, hospitality areas and giveaways. Sponsors can share the printed panels to offset the cost.",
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
        "faq": [
            ("Can sponsors share the space on event water cartons?", "Yes. A carton has several printable panels, so the event and non-competing sponsors can share it. This is the model behind the Gable Top Pak free water campaign."),
            ("Can you supply water cartons for a marathon?", "Yes. 250 and 330 ml cartons suit aid stations because they are light and easy to grab. Share the event date, expected participants and delivery points and the team will plan quantities."),
            ("What is a free water advertising campaign?", "It is water handed out free in cartons that carry a brand's advertising, paid for by the sponsors on the carton. See the free water campaign page for how it works."),
        ],
    },
    {
        "slug": "/private-label-water/", "key": "water brands", "nav": "Private label water",
        "title": "Private Label Water Manufacturer in India | Gable Top Pak",
        "desc": "Private label water manufacturer for brands in India. Create your own water brand in paper cartons, with sourcing, filling, printing and delivery handled.",
        "name": "Private label water", "crumb": "Private label water", "word": "Private",
        "flood": "#0e7490", "flood2": "#0b5c72",
        "kicker": "Use case / Your own water brand", "h1": "Private label water manufacturer in India",
        "lede": "India's only manufacturer of custom-branded drinking water in gable top cartons. Create your own water brand, without building a plant or a bottling line.",
        "answer_q": "What does a private label water manufacturer do?",
        "answer": "A private label water manufacturer produces water that you sell under your own brand. Gable Top Pak sources natural mineral, packaged drinking or alkaline water, fills it into paper cartons, prints your design on all four sides, checks quality and delivers. You own the brand and the customers. First delivery typically takes 3 to 5 weeks from artwork approval.",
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
        "faq": [
            ("What is the difference between private label and OEM water?", "With private label, a manufacturer makes the product and you sell it under your own brand. OEM usually means the product is made to your own specification. Gable Top Pak supports both, so tell us how much you want to specify yourself."),
            ("Is private label different from white label water?", "They are closely related. In both, you sell under your own brand while the manufacturer produces the water. See our <a href=\"/white-labeling-services/\">white label water bottle service</a> for how we work."),
            ("Can a new brand start with you?", "Yes. Our packaging solutions are designed for both entrepreneurial companies and established brands. Share your product and expected volume, and we will advise on the right starting point."),
            ("Where is the water produced?", "Natural mineral water is produced in Haryana, Maharashtra and Uttarakhand, and packaged drinking water in Coimbatore. More locations are coming soon, including Himachal Pradesh, West Bengal, Assam and Karnataka."),
            ("Do you make plastic private label water bottles?", "No. We specialise in gable top paper cartons, which gives your brand four sides of print space and stands apart on a shelf full of plastic bottles."),
        ],
    },
]

# Cities with new URLs. Delhi, Kerala and Bengaluru keep their existing article URLs: see gtp-blog inc/city-posts.php.
CITIES = [
    {
        "city": "Goa", "state": "Goa", "slug": "goa", "word": "Goa", "flood": "#0f766e", "flood2": "#0b5a54",
        "plant": "Maharashtra",
        "hook": "Goa runs on hospitality: beach resorts, boutique stays, restaurants and destination weddings. Branded carton water gives each of them a way to carry their name to the beach and back.",
        "why": "Guests in Goa carry water everywhere they go, so a printed carton keeps your name in view all day. It also replaces a plastic bottle in a place where visitors notice how much plastic gets left behind.",
        "uses": ["hotels", "weddings", "restaurants"],
        "faq": [
            ("Do you supply branded water for Goa resorts and hotels?", "Yes. We print your design on paper cartons, fill the water and deliver for hotels and resorts in Goa. Share your property and expected volume on the quote form."),
            ("Do you supply wedding water in Goa?", "Yes, Goa is covered by our <a href=\"/wedding-water/\">wedding water</a> form. Start early, because first delivery typically takes 3 to 5 weeks from artwork approval."),
            ("Where would water for Goa come from?", "Our closest natural mineral water plant is in Maharashtra. The final plant depends on your water type and volume."),
        ],
    },
    {
        "city": "Hyderabad", "state": "Telangana", "slug": "hyderabad", "word": "Hyderabad", "flood": "#7c2d92", "flood2": "#612373",
        "plant": "Coimbatore",
        "hook": "From business hotels and tech campuses to big-format restaurants and grand weddings, Hyderabad gives branded water plenty of places to be seen.",
        "why": "Offices and conferences in Hyderabad get through a lot of water every day, and each carton can carry a logo or QR code to a people-heavy event. Hotels and restaurants can use the same idea at the table.",
        "uses": ["corporate", "hotels", "weddings"],
        "faq": [
            ("Do you supply corporate branded water in Hyderabad?", "Yes. We print your logo on paper cartons for offices, conferences and events in Hyderabad. Share your quantity and date on the quote form."),
            ("Do you deliver wedding water to Hyderabad?", "Yes, Hyderabad is covered by our <a href=\"/wedding-water/\">wedding water</a> form."),
            ("Which water can I order in Hyderabad?", "Natural mineral, packaged drinking and alkaline water are available, depending on the plant that serves your order. Packaged drinking water is produced in Coimbatore, and our team will confirm the right plant."),
        ],
    },
    {
        "city": "Chennai", "state": "Tamil Nadu", "slug": "chennai", "word": "Chennai", "flood": "#be123c", "flood2": "#9a0f31",
        "plant": "Coimbatore",
        "hook": "Chennai's hotels, restaurants, IT offices and wedding halls all serve water at scale. With a packaged drinking water plant in Tamil Nadu, your own branded carton is well within reach.",
        "why": "Being in the same state as our Coimbatore plant can help with planning and logistics for packaged drinking water. Your design goes on all four sides, so your carton looks nothing like the plastic bottles beside it.",
        "uses": ["restaurants", "corporate", "weddings"],
        "faq": [
            ("Is your water plant close to Chennai?", "Our packaged drinking water plant is in Coimbatore, Tamil Nadu. Our team will confirm the plant and delivery plan for your order."),
            ("Do you supply wedding water in Chennai?", "Yes, Chennai is covered by our <a href=\"/wedding-water/\">wedding water</a> form."),
            ("Can a Chennai restaurant order its own branded water?", "Yes. See <a href=\"/restaurant-water/\">water for restaurants</a> or share your expected volume on the quote form."),
        ],
    },
    {
        "city": "Coimbatore", "state": "Tamil Nadu", "slug": "coimbatore", "word": "Coimbatore", "flood": "#15803d", "flood2": "#116331",
        "plant": "Coimbatore",
        "hook": "Coimbatore is home to our packaged drinking water production, which makes it a natural place for a local business to launch its own branded water.",
        "why": "Businesses, colleges, hospitals and events here can order printed cartons filled in their own city. That is a simple local story to tell, and it can help keep logistics simple too.",
        "uses": ["private", "corporate", "hotels"],
        "faq": [
            ("Do you produce water in Coimbatore?", "Yes. Our packaged drinking water is produced in Coimbatore."),
            ("Can I start a private label water brand in Coimbatore?", "Yes. See <a href=\"/private-label-water/\">private label water</a>. We handle sourcing, filling, printing and delivery, so you do not need your own plant."),
            ("Can I get natural mineral water in Coimbatore?", "Natural mineral water is produced in Haryana, Maharashtra and Uttarakhand. Ask our team about supply and planning for your volume."),
        ],
    },
    {
        "city": "Gurgaon", "state": "Haryana", "slug": "gurgaon", "word": "Gurgaon", "flood": "#1d4ed8", "flood2": "#173fae",
        "plant": "Haryana",
        "hook": "Gurgaon is full of corporate offices, business hotels and busy restaurants. With natural mineral water production and our packaging unit in Haryana, branded water here starts close to home.",
        "why": "A company's logo on a carton in the meeting room is a small touch that clients notice. Offices in Gurgaon can use QR codes to link to a campaign, a careers page or a product launch.",
        "uses": ["corporate", "hotels", "restaurants"],
        "faq": [
            ("Is your plant close to Gurgaon?", "Yes, it is in the same state. Natural mineral water is produced in Haryana, and our packaging unit is also there."),
            ("Do you supply corporate water bottles with logo in Gurgaon?", "Yes. See <a href=\"/corporate-water/\">corporate branded water</a> or share your quantity on the quote form."),
            ("How soon can a Gurgaon office receive its first order?", "First delivery typically takes 3 to 5 weeks from artwork approval, depending on quantity and design."),
        ],
    },
    {
        "city": "Chandigarh", "state": "Chandigarh", "slug": "chandigarh", "word": "Chandigarh", "flood": "#a16207", "flood2": "#7f4d05",
        "plant": "Haryana",
        "hook": "Chandigarh's hotels, cafes and wedding venues serve guests from across the Tricity and the hills beyond. A carton in your own colours gets your name in front of all of them.",
        "why": "Cafes and restaurants here care about how things look. A printed paper carton gives them a house water that matches their style, while hotels and venues can use it as a welcome for guests.",
        "uses": ["cafes", "weddings", "hotels"],
        "faq": [
            ("Do you supply wedding water in Chandigarh?", "Yes, Chandigarh is covered by our <a href=\"/wedding-water/\">wedding water</a> form."),
            ("Where would water for Chandigarh come from?", "Our closest natural mineral water plant is in neighbouring Haryana. The final plant depends on your water type and volume."),
            ("Can a Chandigarh cafe get its own branded water?", "Yes. See <a href=\"/cafe-water/\">water for cafes</a> and share your expected volume on the quote form."),
        ],
    },
    {
        "city": "Punjab", "state": "Punjab", "slug": "punjab", "word": "Punjab", "flood": "#c2410c", "flood2": "#9a3412",
        "plant": "Haryana",
        "hook": "Across Punjab, big weddings, banquet halls and family restaurants mean water in very large numbers. Each one is a chance to put your name in every guest's hand.",
        "why": "Weddings and banquets in Ludhiana, Amritsar and across the state can print names and a monogram on every carton. Banquet halls and restaurants can also make the carton their own house brand.",
        "uses": ["weddings", "restaurants", "hotels"],
        "faq": [
            ("Do you deliver wedding water in Punjab?", "Yes. Our <a href=\"/wedding-water/\">wedding water</a> form covers Amritsar and Ludhiana. For another city, mention it under special requirements and we will check."),
            ("Where would water for Punjab come from?", "Our closest natural mineral water plant is in neighbouring Haryana. The final plant depends on your water type and volume."),
            ("Can a banquet hall have its own branded water?", "Yes. Your venue's name and QR code can go on all four sides of the carton. Share your expected volume on the quote form."),
        ],
    },
    {
        "city": "Indore", "state": "Madhya Pradesh", "slug": "indore", "word": "Indore", "flood": "#b91c1c", "flood2": "#931616",
        "plant": "Maharashtra",
        "hook": "Indore is known for its food and for its focus on cleanliness. A paper carton in place of another plastic bottle fits both, whether you run a restaurant, hotel or event.",
        "why": "In a city that takes pride in keeping clean, restaurants and event organisers can show customers they are moving away from plastic bottles, and they get four sides of print for their brand as well.",
        "uses": ["restaurants", "cafes", "corporate"],
        "faq": [
            ("Do you supply branded water in Indore?", "Yes. Share your business, quantity and delivery location on the quote form, and our team will plan supply for you."),
            ("Where would water for Indore come from?", "Our closest natural mineral water plant is in Maharashtra. The final plant depends on your water type and volume."),
            ("Can an Indore restaurant print a menu QR code?", "Yes. All four sides are printable, including QR codes that link to menus or loyalty programmes. See <a href=\"/restaurant-water/\">water for restaurants</a>."),
        ],
    },
    {
        "city": "Gujarat", "state": "Gujarat", "slug": "gujarat", "word": "Gujarat", "flood": "#c026d3", "flood2": "#9b1fab",
        "plant": "Maharashtra",
        "hook": "From business conferences in Ahmedabad to weddings in Vadodara and retail brands across the state, Gujarat is a strong market for a brand-new kind of water pack.",
        "why": "Entrepreneurs in Gujarat can launch a private label water brand without building a plant, while companies and families can order printed cartons for events and weddings.",
        "uses": ["private", "weddings", "corporate"],
        "faq": [
            ("Can I start a private label water brand in Gujarat?", "Yes. See <a href=\"/private-label-water/\">private label water</a>. We handle sourcing, filling, printing and delivery, so you can focus on selling."),
            ("Do you deliver wedding water in Gujarat?", "Yes. Our <a href=\"/wedding-water/\">wedding water</a> form covers Ahmedabad and Vadodara. For another city, mention it under special requirements."),
            ("Where would water for Gujarat come from?", "Our closest natural mineral water plant is in Maharashtra. The final plant depends on your water type and volume."),
        ],
    },
    {
        "city": "Himachal Pradesh", "state": "Himachal Pradesh", "slug": "himachal-pradesh", "word": "Himachal", "flood": "#0369a1", "flood2": "#02537f",
        "plant": "Uttarakhand",
        "hook": "Hill stations such as Shimla and Manali depend on visitors, and on keeping their mountains clean. Water in a paper carton lets hotels and homestays offer both a welcome and a cleaner choice.",
        "why": "Natural mineral water from the foothills of the Himalayas has a story guests understand straight away. A mineral water plant in Himachal Pradesh is also coming soon, which could bring production closer still.",
        "uses": ["hotels", "cafes", "private"],
        "faq": [
            ("Do you have a water plant in Himachal Pradesh?", "A natural mineral water plant in Himachal Pradesh is coming soon. Today, natural mineral water is produced in Haryana, Maharashtra and Uttarakhand."),
            ("Can a homestay or small hotel order branded water?", "Yes. Our packaging is designed for small businesses as well as established brands. Share your expected volume on the quote form and we will advise on a starting point."),
            ("Are the cartons suitable for a hill station's sustainability goals?", "Each carton is 74% FSC-certified paperboard and recyclable where carton recycling exists. Ask your local collection service what it accepts."),
        ],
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
            ("Deliver", f"We fill, check and deliver. Our closest plant for mineral or drinking water is in {c['plant']}, and the final choice depends on your order."),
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
    <p class="answer" data-reveal>Water for {u['key']} is one part of our {HUB_ANCHOR}. Each carton is 74% FSC-certified paperboard and BPA-free, with a resealable cap. Read more about <a href="/water-in-gabletop-pak/">water in Gable Top Pak</a> and <a href="/sustainability/">sustainable water packaging</a>.</p>
  </section>"""
    return f"""
  <section class="qa" aria-labelledby="qa-title">
    <h2 id="qa-title" data-split>{wl['qa_q']}</h2>
    <p class="answer answer--lg" data-reveal>{wl['qa_a']}</p>
  </section>
  <section class="band band--paper2" aria-labelledby="uses-title">
    <h2 id="uses-title" data-split>Where it works</h2>
    <ul class="tag-wall" data-reveal-group>{tags}</ul>
  </section>
  <section class="band" aria-labelledby="prints-title">
    <h2 id="prints-title" data-split>What to print on it</h2>
    <ul class="wlgrid" data-reveal-group>{prints}</ul>
  </section>
  <section class="range" aria-labelledby="sizes-title">
    <h2 id="sizes-title" data-split>Sizes that fit</h2>
    <div class="range__grid range__grid--{2 if n == 2 else 4 if n == 4 else 3}" data-reveal-group>{sizes}</div>
  </section>
  <section class="band band--ink" aria-labelledby="how-title">
    <h2 id="how-title" data-split>Done for you, in four steps</h2>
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

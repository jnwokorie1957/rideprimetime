"""Published Ride Primetime service-area guides. ZIPs identify real trip examples."""

LOCATIONS = {
    "houston": {
        "name": "Houston",
        "trip_guide": ("texas-medical-center-transportation", "Plan transportation to the Texas Medical Center"),
        "title": "Wheelchair transportation in Houston for medical appointments",
        "intro": "Check same-day wheelchair transportation in Houston. Ask for a private-pay quote to the Texas Medical Center, including a return from a different building.",
        "sections": [
            (
                "Where can I request a ride in Houston?",
                "Ride Primetime takes requests across north, south, east, west and central Houston from its operating base in ZIP 77035. Give us your pickup ZIP and the destination address. For a trip beyond Houston, call with both addresses so we can check the route.",
            ),
            (
                "Which Texas Medical Center entrance do I need?",
                "MD Anderson’s Main Building and Mays Clinic both use ZIP 77030. Its directions list entrance marker 2 for Main Building patient drop-off and marker 7 for Mays Clinic and the Duncan Building. Read us the building on your appointment notice and check the current drop-off instructions.",
            ),
            (
                "Will I travel in my wheelchair or in a passenger seat?",
                "Tell us how you usually board. If you stay in a manual or power wheelchair, we’ll discuss chair size and vehicle fit. If you transfer to a passenger seat, tell us about your walker or other mobility aid. Mention anyone traveling with you.",
            ),
            (
                "How do we plan a visit with more than one stop?",
                "If your morning starts with lab work and ends with a specialist visit, give us the address and check-in time for each. Before travel, agree on which stops the quote covers and where to meet for the ride home.",
            ),
            (
                "How do I arrange transportation after a medical procedure?",
                "Ask the clinic who needs to accompany you home and where that person should meet you. Share the discharge building, your companion’s seating needs and how the clinic will signal you’re ready. Confirm the return pickup and any waiting charge with us.",
            ),
            (
                "How do I check Houston ride availability?",
                "Call 713-423-4430 with your date, pickup ZIP, destination and required arrival time. Ask for a price for the whole itinerary, including the return or any wait. Staff confirm the vehicle, fare and pickup arrangement with you before booking.",
            ),
        ],
        "source": ("MD Anderson patient drop-off directions", "https://www.mdanderson.org/patients-family/becoming-our-patient/getting-to-md-anderson.html"),
        "extra_sources": (
            ("MD Anderson Texas Medical Center building addresses", "https://www.mdanderson.org/about-md-anderson/our-locations/texas-medical-center.html"),
        ),
    },
    "southwest-houston": {
        "name": "Southwest Houston",
        "trip_guide": ("dialysis-and-reoccuring-transportation", "Arrange dialysis and recurring transportation"),
        "title": "Recurring dialysis and wheelchair transportation in Southwest Houston",
        "intro": "Plan private-pay dialysis rides from Alief or Sharpstown. Count the trips you need each week and check wheelchair availability and late returns in Southwest Houston.",
        "sections": [
            (
                "Pickups in Southwest Houston",
                "We take trip requests near our 77035 base and across Southwest Houston. If you’re calling from an apartment or senior community, give us the neighborhood, pickup ZIP and the entrance a van can reach.",
            ),
            (
                "Appointments in Alief and Sharpstown",
                "Harris Health’s El Franco Lee Health Center serves Alief at 8901 Boone Road, ZIP 77099. Memorial Hermann Southwest Hospital is at 7600 Beechnut Street, ZIP 77074. Give us the street and building from your appointment notice so we plan for the right campus.",
            ),
            (
                "How can I arrange recurring dialysis rides?",
                "Ask your center for the time you must arrive and the approximate time you can leave. Call with the first date, treatment days and any exceptions. We’ll check both directions for each date and tell you which trips we can confirm.",
            ),
            (
                "If treatment or therapy runs late",
                "Before reserving a return, decide who will call when you’re ready and where you’ll meet the van. Ask how a change in treatment time affects the pickup window and whether waiting changes the price.",
            ),
            (
                "Boarding at home",
                "Let us know if you’ll ride in your wheelchair or use a passenger seat. Describe steps, gates or a long walk from the door, along with any transfer help or space for a companion. Staff check whether the vehicle and boarding plan fit.",
            ),
            (
                "What will my private-pay round trip cost?",
                "Call 713-423-4430 with both ZIPs and the dates you need. Ask for the round-trip fare and any waiting charges before reserving a series. For a ride paid through Medicaid, ask your health plan how to arrange its transportation benefit.",
            ),
        ],
        "source": ("Harris Health El Franco Lee Health Center in Alief", "https://www.harrishealth.org/locations-hh/Pages/el-franco-lee-health-center.aspx"),
        "extra_sources": (
            ("Memorial Hermann Southwest Hospital directions and campus map", "https://memorialhermann.org/locations/southwest"),
        ),
    },
    "southeast-houston": {
        "name": "Southeast Houston",
        "trip_guide": ("outpatient-transportation", "Plan an outpatient or day-surgery ride"),
        "title": "Wheelchair rides home after a procedure in Southeast Houston",
        "intro": "Arrange private-pay transportation after a procedure in Southeast Houston. Check the hospital pickup window, wheelchair access and space for a companion.",
        "sections": [
            (
                "Gulfgate and Astoria Boulevard appointments",
                "Harris Health’s Gulfgate Health Center is on Office City Drive in ZIP 77012. Farther southeast, Memorial Hermann Southeast Hospital is at 11800 Astoria Boulevard in ZIP 77089. When you call, start with the actual destination and your pickup ZIP.",
            ),
            (
                "Which building on the Southeast campus?",
                "The main hospital and nearby medical plazas have different street numbers on Astoria Boulevard. Ask the department for the building, suite and passenger entrance. For a wheelchair trip, also ask which entrance is accessible at your check-in time.",
            ),
            (
                "Plan a ride home after outpatient surgery",
                "Check the surgery center’s discharge instructions before you book. If a responsible adult must sign you out or accompany you home, arrange that person and tell us they’ll ride along. Ask the center who can contact the driver when you’re ready.",
            ),
            (
                "Wheelchair or ambulatory clinic pickup",
                "Tell us whether you will remain in your wheelchair or use a passenger seat with a walker or cane. For a pickup at home, describe the path to the van. For a pickup at the clinic, agree on the entrance with staff.",
            ),
            (
                "Going across Houston after your appointment",
                "A return to another neighborhood or a second appointment changes the route. Give us the final destination and arrival deadline when you request the ride. We’ll check whether the full itinerary fits the schedule.",
            ),
            (
                "Get a private-pay quote for both directions",
                "Call 713-423-4430 with your date, clinic address and return plan. If the release time is open, ask how waiting and pickup changes are priced. Agree on the fare and available pickup arrangements before the day of your visit.",
            ),
        ],
        "source": ("Harris Health Gulfgate Health Center location", "https://www.harrishealth.org/locations-hh/Pages/gulfgate-health-center.aspx"),
        "extra_sources": (
            ("Memorial Hermann Southeast Hospital directions and campus map", "https://memorialhermann.org/locations/southeast"),
        ),
    },
    "bellaire": {
        "name": "Bellaire",
        "trip_guide": ("wheelchair-transportation", "Check wheelchair vehicle fit and boarding"),
        "title": "Wheelchair and senior transportation from Bellaire, TX",
        "intro": "Request a private-pay wheelchair ride from Bellaire, TX 77401 to the Texas Medical Center. Check the round-trip quote with a companion joining for the ride home.",
        "sections": [
            (
                "Picking up a rider in Bellaire",
                "Bellaire is included in our Houston-area service. For a pickup in 77401, tell us the street, destination and time you need to be there. If a family member is arranging the trip, agree on who will meet the rider and who can confirm changes.",
            ),
            (
                "Medical appointments on Bellaire Boulevard",
                "Houston Methodist Primary Care Group lists suites 250 and 390 at 4710 Bellaire Boulevard in 77401. Check the suite on your appointment notice and ask the office which entrance to use. For a return pickup, agree where your companion and driver will meet.",
            ),
            (
                "Senior activities at Bellaire City Hall",
                "The city’s L.I.F.E. program for adults 50 and older is based at 7008 South Rice Avenue. If you’re attending an activity, check its event listing for the meeting place and end time. Then ask us about a private ride for that date.",
            ),
            (
                "Making room for a family companion",
                "Tell us if the rider will travel in a wheelchair or transfer to a passenger seat and whether a walker or folding chair is coming along. Ask about space for a family member before deciding who will accompany the rider.",
            ),
            (
                "Can I arrange a round trip to the Medical Center?",
                "Give us the Bellaire pickup address and the Houston facility’s building and check-in time. For the return to Bellaire, discuss whether the visit has a fixed finish time or someone will call when the rider is ready.",
            ),
            (
                "How do I get a price for a Bellaire ride?",
                "Call 713-423-4430 with the stops, date, assistance needs and return details. Ask what the private-pay price includes, including any waiting time. We check the schedule for your full trip and confirm the reservation directly.",
            ),
        ],
        "source": ("City of Bellaire L.I.F.E. program and activity calendar", "https://www.bellairetx.gov/729/LIFE-Seniors"),
        "extra_sources": (
            ("Houston Methodist primary care location directory", "https://www.houstonmethodist.org/pcg/"),
        ),
    },
    "west-houston-memorial": {
        "name": "West Houston / Memorial",
        "trip_guide": ("hospital-transport-for-outpatient-services", "Arrange hospital transportation for an outpatient visit"),
        "title": "Wheelchair transportation in West Houston and Memorial City",
        "intro": "Plan a private-pay wheelchair ride to a Memorial City appointment. Check the entrance on Frostwood Drive, arrange the return and ask for a West Houston quote.",
        "sections": [
            (
                "Appointments at Memorial City in 77024",
                "Memorial Hermann Memorial City’s East Tower is at 921 Gessner Road. A referral may instead name a medical plaza on Gessner or Frostwood. Read us the full street number and building name so your West Houston ride ends at the correct entrance.",
            ),
            (
                "What will a round trip cost?",
                "Ask for a quote for your pickup ZIP, check-in time and return window. For example, “I need a wheelchair van to West Pavilion by 8 a.m. and a ride back with my daughter. What does the price include if discharge runs late?”",
            ),
            (
                "When an appointment includes a second stop",
                "If imaging and a specialist visit are in different buildings, give us both addresses, the time between appointments and any help needed to board. Ask which legs can be scheduled and what each adds to the private-pay fare.",
            ),
            (
                "Getting home from day surgery",
                "Ask the procedure team whether a responsible adult must collect you and stay with you after discharge. Arrange that person separately, tell us if they’ll ride with you, and agree on who will call when the facility releases you.",
            ),
            (
                "Choosing a wheelchair van or ambulatory ride",
                "Tell us if you’ll travel seated in your wheelchair or transfer to a vehicle seat. Give the dimensions of a power chair if available and describe any boarding help you’ll need. We check the fit before confirming a Memorial-area pickup.",
            ),
            (
                "Can I request a same-day pickup?",
                "Call 713-423-4430 to check availability before you leave for the appointment. If you already have a ride there, give the return entrance, the earliest time you could be ready and the ZIP you’re going to. Wait for us to confirm the vehicle and pickup.",
            ),
        ],
        "source": ("Memorial Hermann Memorial City patient entrances and parking", "https://memorialhermann.org/locations/memorial-city/patients-visitors"),
        "extra_sources": (
            ("Memorial City campus address and map", "https://memorialhermann.org/locations/memorial-city"),
        ),
    },
    "north-northwest-houston": {
        "name": "North / Northwest Houston",
        "trip_guide": ("rehabilitation-appointment-transportation", "Plan rides to rehabilitation appointments"),
        "title": "Medical transportation in North and Northwest Houston",
        "intro": "Ask about private-pay wheelchair rides to Willowbrook, recurring therapy trips and pickup after a procedure at Kelsey-Seybold’s North Houston Campus.",
        "sections": [
            (
                "Willowbrook or Northwest Health Center?",
                "Houston Methodist Willowbrook Hospital is at 18220 State Highway 249 in 77070. Harris Health’s Northwest Health Center is at 1100 West 34th Street in 77018. Give us the name and address from your appointment so we can plan the correct route.",
            ),
            (
                "What should I say when I call?",
                "“My procedure is at the North Houston Campus. My sister will meet me there and ride back with me. I’ll stay in my wheelchair. Can you check space for both of us and quote the trip home if the release time changes?”",
            ),
            (
                "How do I book recurring transportation to therapy?",
                "List the first evaluation separately. If it’s at Willowbrook and the next visits are on West 34th Street, request a quote for each route. For two weekly visits with a ride home each time, ask us to confirm all four one-way trips.",
            ),
            (
                "Getting to the right building at Willowbrook",
                "Check the hospital’s campus map against the department on your appointment notice. If you will board in a wheelchair after the visit, ask the department for the accessible passenger exit and share that meeting point when arranging your return.",
            ),
            (
                "Wheelchair or ambulatory transportation?",
                "Tell us whether you’ll ride in your chair or use a passenger seat. If you need a wheelchair space only on the way home, mention it when requesting the quote. Include your chair dimensions, any walker and the number of companions.",
            ),
            (
                "How do I check the fare and schedule?",
                "Call 713-423-4430 with your pickup ZIP, destination, arrival time and any return dates. We’ll review vehicle fit and quote the private-pay route. If either end is outside Houston, give us both addresses before you plan around that trip.",
            ),
        ],
        "source": ("Houston Methodist Willowbrook location and campus map", "https://www.houstonmethodist.org/locations/willowbrook/"),
        "extra_sources": (
            ("Kelsey-Seybold North Houston Campus Surgery Center directions", "https://www.kelsey-seybold.com/find-a-location/north-houston-campus-surgery-center"),
            ("Harris Health Northwest Health Center location", "https://www.harrishealth.org/locations-hh/Pages/northwest-health-center.aspx"),
        ),
    },
}

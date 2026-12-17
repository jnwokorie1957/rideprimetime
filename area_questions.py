"""Trip questions and planning examples for the service area pages."""

AREA_QUESTIONS = {
    "houston": (
        "Wheelchair Transportation in Houston, TX",
        "Can I get a same-day wheelchair ride to the Texas Medical Center?",
        "Call to check both trips before relying on a same-day ride. For a last-minute opening, give us the time you must be inside the clinic, your pickup ZIP and the building on the appointment letter. We’ll check whether a vehicle that fits your chair can get you there in time.",
        "If a test moves you from MD Anderson’s Main Building to Mays Clinic, ask staff which exit you’ll use. Tell us about that change before the return pickup. For a power chair, have its dimensions ready when you call.",
        ("wheelchair-transportation", "Wheelchair van and boarding options"),
        ("booking-power-wheelchair-ride-houston", "What to measure on a power chair"),
    ),
    "southwest-houston": (
        "Southwest Houston Dialysis and Wheelchair Rides",
        "How much should I budget for dialysis transportation each week?",
        "For three appointments with a ride home each day, ask for a quote covering six one-way trips. A single pickup price leaves out half the schedule. Give us the date and check-in time for each visit, even if you usually go on the same days.",
        "For example, a family member might drive you from Alief on Monday mornings but need us for the return. In that case, ask for five rides that week. Check whether a late finish changes the price and which dates we can confirm.",
        ("wheelchair-transportation", "Planning a wheelchair pickup"),
        ("comparing-private-pay-medical-ride-quotes-houston", "Compare what each quote covers"),
    ),
    "southeast-houston": (
        "Southeast Houston Rides Home After Surgery",
        "Can I book a ride home after an outpatient procedure if I don’t know the pickup time?",
        "Ask the surgery center how it handles discharge before requesting a ride. If it requires a responsible adult, arrange for that person to be there. Confirm whether they must stay during the procedure and ride home with you. A driver alone may not meet the facility’s policy.",
        "For an Astoria Boulevard appointment, ask the nurse which building and exit your companion should use. Give us the expected release window, then agree on who will call when you’re ready and what happens if the procedure runs late.",
        ("hospital-transport-for-outpatient-services", "Hospital pickup and discharge planning"),
        ("houston-outpatient-procedure-ride-home", "Checklist for the ride home"),
    ),
    "bellaire": (
        "Bellaire, TX Wheelchair and Senior Transportation",
        "Can I ride with my parent from Bellaire to a medical appointment?",
        "Ask us to confirm a seat for you on each leg before you book. Tell us if your parent will stay in a wheelchair or use a passenger seat, and mention any walker or folding chair that needs to travel with you.",
        "If you’ll meet your parent at the Texas Medical Center and ride back to Bellaire together, the passenger count changes on the way home. Ask for the price with that extra seat and agree on the pickup entrance before you separate.",
        ("ambulatory-transportation-nemt", "Rides for passengers who use a walker or cane"),
        ("bringing-a-companion-on-a-medical-ride-in-houston", "Plan a ride with a companion"),
    ),
    "west-houston-memorial": (
        "West Houston Wheelchair Rides to Memorial City",
        "Where should my wheelchair van drop me off at Memorial City?",
        "Ask for the building name as well as the street address. Memorial Hermann lists both West Pavilion and Medical Plaza North at 930 Frostwood Drive. Read the building and suite from your appointment notice to the clinic and ask for the accessible passenger entrance.",
        "If you have a morning appointment in one building and a test in another, confirm the last exit before scheduling the trip back. Tell us if you need a second vehicle stop so we can include it in your quote.",
        ("outpatient-transportation", "Plan an outpatient appointment ride"),
        ("finding-right-entrance-houston-medical-campus-ride", "Find the right hospital entrance"),
    ),
    "north-northwest-houston": (
        "North and Northwest Houston Wheelchair Rides",
        "How do I schedule recurring rides to physical therapy near Willowbrook?",
        "Start with the first appointment and the clinic’s full address. A first evaluation may have a different check-in time or length from the sessions that follow. Ask for a separate pickup window for that day and a list of later dates we can confirm.",
        "If your first visit is near Willowbrook and follow-ups are at a clinic on West 34th Street, request a price for each route. Tell us if your return requires a wheelchair space even when you can ride in a passenger seat on the way there.",
        ("ambulatory-transportation-nemt", "Compare passenger seating and wheelchair rides"),
        ("planning-recurring-medical-rides-houston", "Build a recurring ride schedule"),
    ),
}

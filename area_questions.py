"""Trip questions and planning examples for the service area pages."""

AREA_QUESTIONS = {
    "houston": (
        "Same-Day Wheelchair Transportation in Houston, TX",
        "How do I check for a same-day wheelchair ride to a Houston appointment?",
        "Call with your pickup ZIP, the earliest you can leave and the time you must be inside the clinic. If you’ll stay in your wheelchair, have its dimensions ready. Ask which pickup time and vehicle we can confirm before you accept a last-minute appointment.",
        "Suppose a Texas Medical Center appointment opens at 2 p.m. but check-in is at 1:30. Give us the earlier time. If you arrive at MD Anderson’s Main Building and finish at Mays Clinic, request a quote with a different pickup point for the ride home. Confirm both trips before you go.",
        ("wheelchair-transportation", "Wheelchair van and boarding options"),
        ("booking-power-wheelchair-ride-houston", "What to measure on a power chair"),
    ),
    "southwest-houston": (
        "Dialysis Transportation in Southwest Houston",
        "How do I get a weekly quote for recurring dialysis transportation?",
        "Count each ride you need, including trips home. Three round trips mean six rides. For each date, list your pickup location, dialysis center, check-in time and likely finish time. Ask us to confirm each direction before you count on a repeating schedule.",
        "For example, a relative takes you from Alief on Monday and you only need a ride home. On Wednesday and Friday you need both trips. Ask for a five-ride quote and mark which pickups are confirmed. If you’ll leave from Sharpstown on Friday, give us that address for Friday’s quote.",
        ("wheelchair-transportation", "Planning a wheelchair pickup"),
        ("comparing-private-pay-medical-ride-quotes-houston", "Compare what each quote covers"),
    ),
    "southeast-houston": (
        "Hospital Discharge Rides in Southeast Houston",
        "Can I request a ride home before I know my hospital discharge time?",
        "Ask the hospital for an estimated release window and the exit you’ll use. Call to check whether a pickup is available in that window, who should confirm when you’re ready and how much notice the driver needs. Ask what happens to the quote if your discharge runs late.",
        "For a trip from Memorial Hermann Southeast on Astoria Boulevard to a home near Gulfgate, the person taking you in may leave before discharge. If the facility requires a responsible adult, check who must be there and arrange a seat for them. A driver alone may not meet that requirement.",
        ("hospital-transport-for-outpatient-services", "Hospital pickup and discharge planning"),
        ("houston-outpatient-procedure-ride-home", "Checklist for the ride home"),
    ),
    "bellaire": (
        "Wheelchair Transportation in Bellaire, TX",
        "Can a companion join a medical ride just for the trip back to Bellaire?",
        "Ask for the extra seat on the return when you request a quote. Give the passenger count for each direction and tell us if the rider will stay in a wheelchair or transfer to a seat. If the chair folds, mention the space you’ll need to bring it along.",
        "For a parent traveling from 77401 to the Texas Medical Center, try asking, “Can you take one rider in a power chair to the clinic and bring two of us back to Bellaire? I’ll meet my parent there.” Confirm the accessible exit and decide which of you will call when the visit ends.",
        ("ambulatory-transportation-nemt", "Rides for passengers who use a walker or cane"),
        ("bringing-a-companion-on-a-medical-ride-in-houston", "Plan a ride with a companion"),
    ),
    "west-houston-memorial": (
        "Memorial City Wheelchair Rides in West Houston",
        "Which entrance should I use at 930 Frostwood Drive?",
        "Check the building on your appointment notice. Memorial Hermann lists two entrances at this address. West Pavilion faces Garage 2 and has a sign for Outpatient Surgery. Medical Plaza North has its own entrance. Ask your clinic to confirm the accessible drop-off for your suite.",
        "For example, if you arrive at Medical Plaza North but leave from West Pavilion after a test, give us both names. Ask the last department where a wheelchair van can meet you and who will call when you are ready.",
        ("wheelchair-transportation", "Check wheelchair van fit and boarding"),
        ("finding-right-entrance-houston-medical-campus-ride", "Find the right hospital entrance"),
    ),
    "north-northwest-houston": (
        "North & Northwest Houston Medical Transportation",
        "How do I arrange a ride home from Kelsey-Seybold’s North Houston surgery center?",
        "Ask the surgery team at 15655 Cypress Woods Medical Drive in 77014 where your companion should meet you. Check whether a responsible adult must stay during the procedure and ride home with you. A driver alone may not meet the center’s discharge requirements.",
        "For a private-pay pickup, give Ride Primetime your estimated release window, the passenger exit and the number of people riding back. If a family member drives you there, ask for a one-way quote home. Confirm who will call us if the time changes.",
        ("hospital-transport-for-outpatient-services", "Plan a ride home after an outpatient procedure"),
        ("planning-recurring-medical-rides-houston", "Build a recurring ride schedule"),
    ),
}

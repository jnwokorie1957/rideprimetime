"""Original Houston-wide planning content, prepared locally for owner review.

Facility references checked against official directories on 2026-10-20.
They describe destinations, never a partnership or guaranteed route.
"""

CONTENT = {
    'services/wheelchair-transportation': (
        'Wheelchair transportation in Houston', 'WHEELCHAIR VAN RIDES',
        'Need a wheelchair van for a Houston appointment? Check boarding help, chair fit, your pickup entrance and the private-pay fare for both directions.',
        [
            ('Can I stay in my wheelchair?', 'Tell us if you plan to travel in a manual or power chair. Have the overall width and length ready, including footrests or other attachments. We’ll check the van, ramp and space needed for your trip.'),
            ('Where will the driver meet me?', 'Describe the route from the door to the van, including steps, slopes and gates. Ask which parts the driver can help with and who will meet you inside the destination. Agree on a pickup point the van can reach.'),
            ('Can someone ride with me?', 'Let us know how many passengers will come each way. If a relative plans to meet you at the clinic and ride back, confirm their seat and the return fare before booking.'),
            ('What if the appointment runs late?', 'Ask the clinic which door to use when you leave. Agree on who will call, how much notice to give and what changes to pickup timing could mean for your quote.'),
        ]),
    'service-areas-covered': (
        'Wheelchair and ambulatory transportation in Houston and Bellaire', 'SERVICE AREAS',
        'Find wheelchair and ambulatory transportation by Houston neighborhood or in Bellaire. Check private-pay fares for dialysis, surgery pickup and clinic visits.',
        [
            ('Which pickups can I request?', 'We serve north, south, east, west and central Houston, as well as Bellaire. If your trip extends farther, call with both addresses so we can check the route before you make plans.'),
            ('Which type of ride should I ask for?', 'Ask for wheelchair transportation if you travel in your chair. If you travel in a passenger seat, ask for an ambulatory ride and mention any walker, cane or boarding help you need.'),
            ('Can I book a round trip or repeating visits?', 'For outpatient transportation, use the check-in time on your appointment letter. Ask the clinic which entrance to use on arrival, who can call when you are ready to leave, and whether an adult must accompany you home. For recurring dialysis or therapy, give us the dates so we can check both legs of each ride.'),
            ('How do I check the fare and availability?', 'Call 713-423-4430 with the pickup ZIP, destination, date and return plan for a private-pay quote. Your ride is confirmed once you and our team agree on the price, pickup and assistance arrangements.'),
        ]),
    'services/ambulatory-transportation-nemt': (
        'Ambulatory rides for Houston appointments.', 'AMBULATORY TRANSPORTATION',
        'Private-pay, non-emergency transportation for passengers who can travel seated and whose boarding and assistance needs fit our service. Plan a Houston clinic visit or day-surgery journey directly with Ride Primetime.',
        [
            ('Describe how you will board', 'Tell us whether you walk independently or use a cane, walker or other mobility aid. Discuss steps at the pickup point, assistance needs, seating and any companion before booking. Being ambulatory does not by itself establish that a particular trip is suitable.'),
            ('Book the arrival and return together', 'Use the facility\'s check-in time when requesting the outward trip. Ask how a variable discharge time can be handled, who will contact us and whether waiting is included in the quote. Confirm any waiting arrangements and the return pickup before travel.'),
            ('A ride is not a discharge escort', 'For a procedure involving sedation, ask the surgery center what it requires of a responsible adult, including accompaniment and care after arrival home. A driver does not automatically meet that requirement. Arrange the required adult separately and confirm the plan with the facility.'),
            ('Confirm suitability after a procedure', 'Follow the facility\'s discharge instructions and let its team decide whether ordinary seated transportation is appropriate. Ride Primetime does not provide medical monitoring or replace emergency transportation. Do not use an online inquiry as discharge approval.'),
            ('Ask for your private-pay quote', 'Call with the date, pickup and destination areas, arrival time, mobility needs and return plan. Confirm the fare and cancellation terms directly. Please do not email medical records or insurance numbers.'),
        ]),
    'services/dialysis-and-reoccuring-transportation': (
        'Dialysis transportation in Houston', 'RECURRING APPOINTMENTS',
        'Plan private-pay wheelchair or ambulatory rides to dialysis in Houston. Ask for a weekly quote and confirm each visit, return pickup and schedule change.',
        [
            ('Build a complete weekly request', 'Have the center name, pickup area, required arrival time, days of the week and first and last dates ready. Share holiday changes and appointments that run on a different schedule. We review the series for scheduling and trip suitability.'),
            ('What if dialysis ends later than expected?', 'Suppose your usual pickup is at 11 a.m. but the center expects you to be ready closer to noon. Agree in advance on who will call us, which exit to use and how to confirm a new time. Ask whether the change affects the fare.'),
            ('Can I book just the rides home?', 'If someone drives you to the center on Monday, Wednesday and Friday, ask for three one-way pickups. If you also need a ride there on Friday, request a round trip for that date and a one-way return for each of the others.'),
            ('Plan for changing mobility needs', 'Discuss whether the passenger travels in a wheelchair or walks with assistance, along with any companion. If needs change, contact us before the next ride so suitability can be reviewed. Clinical questions and treatment decisions belong with the care team.'),
            ('Confirm dates, fares and changes', 'Request a quote for the proposed schedule and ask how cancellations, missed visits, waiting and rescheduling are handled. Keep a record of the dates actually accepted. This is private-pay transportation; insurance or Medicaid reimbursement is not promised.'),
            ('Keep a workable backup plan', 'Ask the center or your support person about alternatives if a trip cannot be accepted or the schedule changes. Confirm the full route and requested schedule before booking. Call 911 for a medical emergency.'),
        ]),
    'services/hospital-transport-for-outpatient-services': (
        'Houston hospital pickup after an outpatient visit', 'HOSPITAL OUTPATIENT TRANSPORTATION',
        'Arrange Houston wheelchair or ambulatory transportation for a planned hospital outpatient visit. Building access and return coordination matter as much as the street address.',
        [
            ('Identify the actual destination', 'Confirm the building name, street address, department, floor or suite and approved drop-off entrance with the hospital. A large campus may have several entrances; a general hospital name is not enough to agree on a meeting point.'),
            ('Use the check-in time', 'Discuss when the hospital wants you to arrive, rather than relying only on the procedure time. Ask about wheelchair access between the entrance and department and arrange any needed assistance inside the building separately.'),
            ('What if I leave through a different entrance?', 'For example, your ride may drop you at the main lobby for imaging, but staff may direct you to a discharge exit across campus. Have your companion confirm the building, street and passenger pickup door with us before leaving the department.'),
            ('Confirm the whole journey', 'Agree on pickup, return, companion arrangements and private-pay pricing. If the hospital requires a responsible adult after sedation, arrange that person separately; booking a driver does not automatically satisfy the requirement.'),
        ]),
    'services/outpatient-transportation': (
        'Transportation home after outpatient surgery in Houston', 'OUTPATIENT & DAY SURGERY',
        'Arrange a private-pay wheelchair or ambulatory ride after a Houston procedure. Confirm the facility’s escort rules, companion seating and return pickup window.',
        [
            ('Before booking a day-surgery ride', 'Ask the center for its check-in time, exact entrance and transportation or escort requirements. Tell Ride Primetime about boarding needs and any adult traveling with you. The center must approve your discharge arrangement; transportation alone does not guarantee acceptance.'),
            ('Separate the driver from the responsible adult', 'A driver does not automatically satisfy a surgery center\'s responsible-adult discharge requirement. Ask whether your adult must check in, remain on site, accompany you home or stay with you afterward. Arrange the required person separately and follow the center\'s instructions.'),
            ('Use the correct campus', 'Kelsey-Seybold lists several ambulatory surgery campuses, so confirm the exact campus on your appointment instructions. Its directory lists Bay Area ASC as opening in 2027; do not treat it as a currently open surgery destination.'),
            ('How do I book without a release time?', 'For example, the center may ask you to arrive at 7 a.m. and give you a release window of 11 a.m. to 1 p.m. Ask whether a return in that window is available. Agree on when your companion should call and how a delay would affect the pickup and fare.'),
            ('For appointments without sedation', 'Clinic reviews, imaging and other outpatient visits still need an agreed arrival and return plan. Confirm mobility and access needs directly. Keep medical records out of email and use the facility for clinical instructions.'),
        ]),
    'services/texas-medical-center-transportation': (
        'Houston rides to the Texas Medical Center.', 'TEXAS MEDICAL CENTER',
        'Plan private-pay wheelchair and ambulatory transportation between Houston neighborhoods and the Texas Medical Center. Start with your appointment building, arrival time and return needs so the full journey can be reviewed.',
        [
            ('A campus name is only the beginning', 'Bring the address and department from your appointment instructions when you call. Confirm the building, suite and accessible entrance with the facility. A drop-off at a hospital entrance may be different from the place where your clinic or surgery center expects you.'),
            ('An example of why details matter', 'Memorial Hermann lists its Surgery Center in Texas Medical Center at 6400 Fannin Street, Suite 1500, in Memorial Hermann Medical Plaza. Use its official directions and ask the center which entrance and meeting point apply to your appointment.'),
            ('Plan your arrival, not just your drive', 'Give us the required check-in time and discuss the outward pickup. Account for reaching the department after drop-off with the facility or your companion. We do not publish guaranteed travel times or promise pickups without reviewing the route and schedule.'),
            ('Make the ride home part of the plan', 'Tell us whether the appointment has a fixed finish time or an uncertain release. Agree on a contact process and return pickup point. For surgery, arrange the facility-required responsible adult separately; the driver is not automatically an approved discharge escort.'),
            ('Houston-wide routes, confirmed individually', 'Our coverage extends across Houston. The date, route, wheelchair fit, boarding assistance and companion arrangements must be confirmed. Coverage does not promise unlimited availability or medical supervision.'),
            ('Start with a short planning call', 'Call with the general pickup area, date, building, check-in time and mobility needs. Ask for a private-pay quote covering the agreed journey. Facility names are destination references only; Ride Primetime does not claim a partnership or endorsement.'),
        ]),
    'services/rehabilitation-appointment-transportation': (
        'Keep rehabilitation rides on the calendar.', 'REHABILITATION APPOINTMENTS',
        'Discuss Houston transportation for physical therapy, occupational therapy and other scheduled rehabilitation visits. Plan wheelchair or ambulatory travel around the actual clinic location and accepted appointment dates.',
        [
            ('Confirm the outpatient location', 'A rehabilitation provider may operate at several sites. Use the location on the appointment confirmation, not just the health-system name. TIRR Memorial Hermann describes both inpatient and outpatient care; confirm the specific outpatient clinic with its scheduling team.'),
            ('Bring the appointment series', 'Share the days, check-in times, expected visit length and date range. Identify any reassessment visits with different times. We review each requested ride against the requested schedule before confirming recurring transportation.'),
            ('Discuss access and mobility', 'Tell us about wheelchair fit, mobility aids, boarding assistance and any companion. Ask the clinic about access from its drop-off point to the therapy area. If assistance needs change during the course of therapy, review the travel plan before the next trip.'),
            ('Coordinate changes early', 'Let us know if the clinic moves an appointment, adds a session or changes the location. Ask how cancellations and waiting affect the fare. A series of appointments does not create an automatic standing reservation.'),
            ('Transportation supports the visit', 'Your rehabilitation team sets treatment and clinical instructions. Ride Primetime provides non-emergency transportation, not therapy, medical supervision or emergency transfer. Confirm private-pay pricing and the return arrangement directly.'),
        ]),
    'services/facility-coordinators': (
        'A clear ride request for facility coordinators.', 'FOR FACILITIES & CARE COORDINATORS',
        'Help a passenger or family plan private-pay transportation across Houston. Call Ride Primetime to discuss a specific outpatient, dialysis or rehabilitation route; an inquiry is not an accepted referral or confirmed reservation.',
        [
            ('Start with logistics', 'For an initial availability check, provide the general pickup and destination areas, appointment date, required arrival time, wheelchair or ambulatory needs and whether a companion travels. Avoid sending patient records or detailed health information through the public email link.'),
            ('Confirm the responsible contact', 'Identify who is authorized to arrange the trip, who agrees to the private-pay fare and who will communicate changes. Before sharing personal pickup details, confirm with the passenger how the booking should be coordinated and ask us how to provide the needed information.'),
            ('Keep discharge requirements with the facility', 'The facility determines whether the passenger may leave and what escort or responsible adult is required. A driver does not automatically satisfy a surgery center\'s responsible-adult requirement. Arrange that person separately and confirm the handoff point with the facility.'),
            ('Make recurring requests specific', 'For dialysis or rehabilitation, list the requested dates and check-in times, along with expected schedule changes. A request for a series is reviewed date by date, and unconfirmed dates should remain open in your planning.'),
            ('Close the loop before the visit', 'Confirm the accepted date, route, fare, pickup arrangement, return plan and point of contact. If timing or assistance requirements change, review suitability again. Do not promise transport to a passenger until Ride Primetime has directly confirmed it.'),
            ('Independent private-pay service', 'This page does not establish a facility contract, referral partnership, insurance arrangement or priority access. We do not provide medical supervision or emergency transportation. Call 911 for an emergency.'),
        ]),
}

TITLES = {
    'service-areas-covered': 'Medical Transportation Areas in Houston and Bellaire',
    'services/ambulatory-transportation-nemt': 'Houston Ambulatory Transportation for Appointments',
    'services/dialysis-and-reoccuring-transportation': 'Houston Dialysis and Recurring Appointment Transportation',
    'services/outpatient-transportation': 'Houston Outpatient and Day-Surgery Transportation',
    'services/hospital-transport-for-outpatient-services': 'Houston Hospital Outpatient Transportation',
    'services/texas-medical-center-transportation': 'Texas Medical Center Wheelchair and Ambulatory Rides',
    'services/rehabilitation-appointment-transportation': 'Houston Rehabilitation Appointment Transportation',
    'services/facility-coordinators': 'Houston Ride Planning for Facility Coordinators',
}

TOPICS = [
    ('services/texas-medical-center-transportation', 'Texas Medical Center rides'),
    ('services/outpatient-transportation', 'Outpatient and day-surgery rides'),
    ('services/ambulatory-transportation-nemt', 'Ambulatory transportation'),
    ('services/dialysis-and-reoccuring-transportation', 'Dialysis and recurring rides'),
    ('services/rehabilitation-appointment-transportation', 'Rehabilitation appointments'),
    ('services/facility-coordinators', 'Facility coordinator planning'),
]

SOURCES = {
    'service-areas-covered/north-northwest-houston': [('Kelsey-Seybold: North Houston surgery campus directory', 'https://www.kelsey-seybold.com/medical-services-and-specialties/surgery/surgery-center')],
    'services/texas-medical-center-transportation': [('Memorial Hermann: Surgery Center in Texas Medical Center', 'https://memorialhermann.org/locations/surgery-center-texas-medical-center')],
    'services/outpatient-transportation': [('Kelsey-Seybold: surgery center directory', 'https://www.kelsey-seybold.com/medical-services-and-specialties/surgery/surgery-center'), ('Kelsey-Seybold: patient and discharge instructions', 'https://www.kelsey-seybold.com/medical-services-and-specialties/surgery/surgery-center/general-instructions-for-asc-patients')],
    'services/rehabilitation-appointment-transportation': [('TIRR Memorial Hermann: rehabilitation services', 'https://memorialhermann.org/services/specialties/tirr')],
}

def apply_content(pages):
    result=[];seen=set()
    for slug,title,kicker,desc,items in pages:
        result.append((slug,*CONTENT[slug]) if slug in CONTENT else (slug,title,kicker,desc,items))
        seen.add(slug)
    result.extend((slug,*value) for slug,value in CONTENT.items() if slug not in seen)
    return result

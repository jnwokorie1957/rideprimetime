"""Public, private-pay quote guide. Prices come from the rider's own quote."""

import json

COST_PATH = '/wheelchair-transportation-cost-houston/'
COST_TITLE = 'Wheelchair Transportation Cost in Houston, TX'
COST_DESCRIPTION = ('Get a private-pay quote for a Houston wheelchair van. Count one-way and round trips, '
                    'budget for repeat visits and check the cost of waiting or a late pickup.')
COMPARE_PATH = '/articles/comparing-private-pay-medical-ride-quotes-houston/'


def cost_head(origin, wheelchair):
    url = origin + COST_PATH
    page = {
        '@type': 'WebPage',
        '@id': url + '#page',
        'url': url,
        'name': COST_TITLE + ' | Ride Primetime',
        'description': COST_DESCRIPTION,
        'breadcrumb': {'@id': url + '#breadcrumb'},
        'publisher': {'@type': 'Organization', 'name': 'Ride Primetime', 'url': origin + '/'},
    }
    crumbs = {
        '@type': 'BreadcrumbList',
        '@id': url + '#breadcrumb',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': origin + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Wheelchair transportation', 'item': origin + wheelchair},
            {'@type': 'ListItem', 'position': 3, 'name': 'Houston ride costs'},
        ],
    }
    graph = json.dumps({'@context': 'https://schema.org', '@graph': [page, crumbs]}, separators=(',', ':'))
    return (f'<script type="application/ld+json">{graph}</script>'
            '<link rel="stylesheet" href="/assets/ride-cost.css?v=20261217">'
            '<script src="/assets/ride-cost.js?v=20261217" defer></script>')


def cost_page(route, phone):
    wheelchair = route('services/wheelchair-transportation')
    booking = route('book-today')
    dialysis = route('services/dialysis-and-reoccuring-transportation')
    outpatient = route('services/outpatient-transportation')
    return f"""
<section class="wrap cost-intro">
  <div class="cost-trail"><a href="/">Home</a> / <a href="{wheelchair}">Wheelchair transportation</a> / Houston ride costs</div>
  <div class="cost-grid">
    <div>
      <h1>Wheelchair transportation cost in Houston</h1>
      <p class="lead">Ride Primetime quotes each private-pay trip individually. Call with your pickup area, destination, check-in time and wheelchair details. Ask for the total for every ride you need, including the trip home.</p>
      <div class="actions">
        <a class="button" href="tel:+17134234430">Call {phone} for a quote</a>
        <a class="button secondary" href="#trip-planner">Plan my trip cost</a>
      </div>
    </div>
    <div class="hero-art vehicle-photo"><img src="/assets/ride-primetime-ramp.jpg" width="1024" height="683" alt="A wheelchair beside the extended rear ramp of a Ride Primetime van"></div>
  </div>
</section>
<section id="trip-planner" class="cost-band">
  <div class="wrap cost-grid">
    <div>
      <h2>How many rides do I need?</h2>
      <p>Count one round trip when we take you there and back. Count a one-way ride when a family member handles the other direction.</p>
      <p><strong>For example,</strong> if you have three appointments this week and your daughter drives you to the first one, ask us to quote two round trips and one ride home. That’s five one-way rides in all.</p>
      <p>Once you have a quote, enter the amounts for one round trip and one single ride. Use a separate calculation for any dates with a different price.</p>
      <p class="cost-private">Your entries stay on this page. Call us to confirm the fare and availability.</p>
    </div>
    <div class="cost-panel" id="ride-budget" hidden>
      <h3>Plan with your own quote</h3>
      <div class="cost-inputs">
        <label>Round trips<input id="round-count" type="number" inputmode="numeric" min="0" max="999" step="1" value="1" autocomplete="off"></label>
        <label>One-way rides<input id="single-count" type="number" inputmode="numeric" min="0" max="999" step="1" value="0" autocomplete="off"></label>
        <label>Per round trip ($)<input id="round-price" type="number" inputmode="decimal" min="0" max="999999" step="0.01" placeholder="Optional" autocomplete="off"></label>
        <label>Per one-way ride ($)<input id="single-price" type="number" inputmode="decimal" min="0" max="999999" step="0.01" placeholder="Optional" autocomplete="off"></label>
      </div>
      <div class="cost-results" role="status" aria-live="polite" aria-atomic="true">
        <strong id="ride-count"></strong><span id="ride-total"></span>
      </div>
      <button class="cost-reset" type="button" id="reset-rides">Reset planner</button>
    </div>
    <noscript><p>Multiply each quoted price by the number of trips at that rate and add the amounts. Call <a href="tel:+17134234430">{phone}</a> to check the total and any extra charges.</p></noscript>
  </div>
</section>
<section class="section wrap cost-questions">
  <h2>What should my quote cover?</h2>
  <div class="cards">
    <article class="card"><h3>Pickup and drop-off</h3>
    <p>For a visit to the Texas Medical Center, name the building and passenger entrance. If you need a stop at a second clinic, ask for the full route price before booking.</p></article>
    <article class="card"><h3>Wheelchair and boarding</h3>
    <p>Tell us whether you use a manual or power chair, its dimensions and how you’ll reach the van. Ask about boarding help, equipment fit and space for a companion.</p></article>
    <article class="card"><h3>Waiting and the ride home</h3>
    <p>Compare a return at a set time with a pickup after the clinic calls. Ask how a delayed release, a different entrance or a cancellation would affect your total.</p></article>
  </div>
  <div class="location-links">
    <a href="/our-vehicle/">See the ramp and van interior</a>
    <a href="/articles/booking-power-wheelchair-ride-houston/">Measure a power chair</a>
    <a href="{COMPARE_PATH}">Compare two ride quotes</a>
  </div>
</section>
<section class="section wrap prose cost-examples">
  <h2>What should I ask when I call?</h2>
  <p>“I’m leaving Bellaire for a 9 a.m. appointment at the Texas Medical Center. I’ll stay in my wheelchair. My sister will join me for the ride back. What would both rides cost if the clinic can only give us a pickup window?”</p>
  <h3>For repeated appointments</h3>
  <p>Have each date and arrival time ready. If a relative can drive on certain days, specify which rides you still need. Ask for the price and confirmation for each date. <a href="{dialysis}">Plan recurring dialysis transportation</a>.</p>
  <h3>For an outpatient procedure</h3>
  <p>Check the facility’s responsible-adult policy first. If a companion must go home with you, confirm a seat for them and ask who will call the driver at discharge. <a href="{outpatient}">Arrange a ride after outpatient surgery</a>.</p>
  <div class="actions"><a class="button" href="tel:+17134234430">Call {phone}</a><a class="button secondary" href="{booking}">Request a private-pay quote</a></div>
</section>"""

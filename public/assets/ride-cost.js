(() => {
  'use strict';
  const planner = document.getElementById('ride-budget');
  const roundTrips = document.getElementById('round-count');
  const oneWayRides = document.getElementById('single-count');
  const roundFare = document.getElementById('round-price');
  const oneWayFare = document.getElementById('single-price');
  const rideCount = document.getElementById('ride-count');
  const rideTotal = document.getElementById('ride-total');
  const dollars = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });

  function updatePlan() {
    const fields = [roundTrips, oneWayRides, roundFare, oneWayFare];
    const invalid = fields.find(field => !field.validity.valid);
    for (const field of fields) {
      field.setAttribute('aria-invalid', String(!field.validity.valid));
    }
    if (invalid) {
      rideCount.textContent = 'Check your entries';
      rideTotal.textContent = invalid.step === '1'
        ? 'Use whole counts between 0 and 999.'
        : 'Use a price from $0 to $999,999 with up to two decimal places.';
      return;
    }

    const rounds = Number(roundTrips.value);
    const singles = Number(oneWayRides.value);
    const count = rounds * 2 + singles;
    rideCount.textContent = count + (count === 1 ? ' one-way ride' : ' one-way rides') + ' in total';
    if (count === 0) {
      rideTotal.textContent = 'Add a round trip or a one-way ride to begin.';
    } else if ((rounds && !roundFare.value) || (singles && !oneWayFare.value)) {
      rideTotal.textContent = 'Enter a quoted price for each type of trip you selected to see your budget.';
    } else {
      const cents = rounds * Math.round(Number(roundFare.value) * 100)
        + singles * Math.round(Number(oneWayFare.value) * 100);
      rideTotal.textContent = 'Your budget comes to ' + dollars.format(cents / 100)
        + '. Check any additional charges with the provider.';
    }
  }

  planner.addEventListener('input', updatePlan);
  document.getElementById('reset-rides').addEventListener('click', () => {
    roundTrips.value = '1';
    oneWayRides.value = '0';
    roundFare.value = '';
    oneWayFare.value = '';
    updatePlan();
    roundTrips.focus();
  });
  updatePlan();
  planner.hidden = false;
})();

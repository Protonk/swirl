(() => {
  'use strict';
  const el = id => document.getElementById(id);
  const deliveries = JSON.parse(el('deliveries').textContent);
  const stories = {
    kept: [
      'They met.',
      'The visitor made 55 and held (28,55). The other two made the table. One of them brought (55,34). Adding those three slips made your (138,144).',
      'Both entries divide by three. Every sum on this slip will earn a stamp.'
    ],
    passed: [
      'The visitor walked on.',
      'The visitor made 55, then spent (28,55) on one more sum. The other two met each other. You received the visitor’s (83,55).',
      'Your slip alone cannot rule out a visit. Try the next delivery. Look at the same marks again.'
    ],
    other: [
      'They met, after all.',
      'The visitor met one traveller and they made (138,144). You received the other traveller’s slip. Three more moves had taken it from (13,21) to (89,55).',
      'Compare (89,55) with (83,55) from the missed visit. The entries differ by six on one side. All their future stamps and blanks agree.'
    ]
  };
  const names = Object.keys(deliveries);
  let index = 0, delivery, takeStep, last;
  function display(label, headline, reason, question) {
    el('label').textContent = label;
    el('answer').textContent = headline;
    el('reason').textContent = reason;
    el('question').textContent = question;
  }
  function card(id, mark) {
    const node = el(id);
    node.className = mark === null ? 'card' : mark ? 'card hit' : 'card blank';
    node.querySelector('b').textContent = mark ? '3' : '';
    node.querySelector('strong').textContent = mark === null ? 'No receipt' : mark ? 'Stamped' : 'Blank';
  }
  function deal() {
    delivery = deliveries[names[index]].map(BigInt);
    takeStep = last = null;
    card('previous', null);
    card('present', null);
    el('open').hidden = false;
    el('another').hidden = true;
    el('step').disabled = el('delay').disabled = false;
    el('delay').textContent = 'Let the slip travel once before taking it';
    display('Dido’s standing order', 'Look for two stamps.',
      'Keep the last receipt. If it and the next one both carry a 3, you can sign for a visit.',
      'Make a move. You can give up the slip to see where it came from.');
  }
  el('delay').onclick = () => {
    delivery = Slips.move(delivery);
    el('delay').textContent = 'Let it travel once more';
    el('question').textContent = 'The slip moved on without you. Take it now or let it travel again.';
  };
  el('step').onclick = () => {
    if (!takeStep) {
      takeStep = Appointment.take(delivery);
      el('delay').disabled = true;
      el('delay').textContent = 'The slip stays in your hand';
    }
    const [mark, report] = takeStep();
    card('previous', last);
    card('present', mark);
    const label = 'Dido’s hand';
    if (report) {
      display(label, 'I can sign for the visit.', 'Two stamps in succession. The visitor met someone at 55.',
        'Would you still see them if you took the slip much later?');
    } else if (mark) {
      display(label, 'Keep this stamp.', 'One stamp is possible on a slip that missed the appointment.',
        'Make another move on this slip. Can you earn a second stamp?');
    } else {
      display(label, 'Leave it open.', 'A blank breaks the pair. This slip gives you no grounds to sign.',
        'That leaves room for someone else to have kept the appointment. You may keep moving or open the record.');
    }
    last = mark;
  };
  el('open').onclick = () => {
    el('step').disabled = el('delay').disabled = true;
    el('delay').textContent = 'Slip surrendered';
    el('open').hidden = true;
    el('another').hidden = false;
    el('another').textContent = index === names.length - 1 ? 'Try the first delivery again' : 'Take the next covered slip';
    display('Dealer’s record · departure', ...stories[names[index]]);
    takeStep = delivery = last = null;
    el('another').focus({preventScroll:true});
  };
  el('another').onclick = () => {
    index = (index + 1) % names.length;
    deal();
    el('step').focus();
  };
  deal();
})();

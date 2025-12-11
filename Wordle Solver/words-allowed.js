// Minimal allowed list including solutions plus extra guesses.
// For better results, replace with a full 12k allowed list later.
window.WORDS_ALLOWED = Array.from(new Set([
  // common openers
  'adieu','arise','crane','soare','stare','slate','trace','roate','irate','arose',
  // add a variety of consonant-rich guesses
  'crony','clash','track','proud','sling','stone','sound','pound','trice','brink','flair','glent','prank','spike','wrath','glyph',
  // plus solutions
  ...window.WORDS_SOLUTIONS
]));



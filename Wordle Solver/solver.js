// Utilities
function sanitizeWord(input) {
  return (input || "").toLowerCase().replace(/[^a-z]/g, "").slice(0, 5);
}

function isFiveLetter(word) {
  return /^[a-z]{5}$/.test(word);
}

// Feedback simulator: returns pattern as array of 'g' | 'y' | 'b'
function simulateFeedback(guess, answer) {
  const result = Array(5).fill('b');
  const answerCounts = new Map();
  for (let i = 0; i < 5; i++) {
    const ch = answer[i];
    answerCounts.set(ch, (answerCounts.get(ch) || 0) + 1);
  }
  // Greens first
  for (let i = 0; i < 5; i++) {
    if (guess[i] === answer[i]) {
      result[i] = 'g';
      answerCounts.set(guess[i], answerCounts.get(guess[i]) - 1);
    }
  }
  // Yellows
  for (let i = 0; i < 5; i++) {
    if (result[i] === 'g') continue;
    const ch = guess[i];
    const remaining = answerCounts.get(ch) || 0;
    if (remaining > 0) {
      result[i] = 'y';
      answerCounts.set(ch, remaining - 1);
    }
  }
  return result;
}

function patternToString(pattern) {
  return pattern.join("");
}

function isWordConsistentWithClue(word, guess, pattern) {
  return patternToString(simulateFeedback(guess, word)) === patternToString(pattern);
}

function filterCandidates(candidates, clues) {
  if (clues.length === 0) return candidates;
  return candidates.filter((w) => clues.every((c) => isWordConsistentWithClue(w, c.guess, c.pattern)));
}

// Scoring strategies
function scoreUniqueness(word) {
  const set = new Set(word.split(""));
  return set.size + (set.has('e') ? 0.05 : 0);
}

function computeLetterFrequencies(candidates) {
  const counts = Array(5).fill(null).map(() => Object.create(null));
  const total = candidates.length || 1;
  for (const w of candidates) {
    for (let i = 0; i < 5; i++) {
      const ch = w[i];
      counts[i][ch] = (counts[i][ch] || 0) + 1;
    }
  }
  const freq = counts.map((posCounts) => {
    const obj = Object.create(null);
    for (const ch in posCounts) obj[ch] = posCounts[ch] / total;
    return obj;
  });
  return freq;
}

function scoreFrequency(word, positionalFreq) {
  let score = 0;
  const seen = new Set();
  for (let i = 0; i < 5; i++) {
    const ch = word[i];
    if (seen.has(ch)) continue;
    seen.add(ch);
    score += (positionalFreq[i][ch] || 0);
  }
  return score;
}

function entropyOfGuess(guess, candidates) {
  // Partition candidates by feedback pattern
  const bucketCounts = new Map();
  for (const ans of candidates) {
    const pat = patternToString(simulateFeedback(guess, ans));
    bucketCounts.set(pat, (bucketCounts.get(pat) || 0) + 1);
  }
  const total = candidates.length || 1;
  let entropy = 0;
  for (const count of bucketCounts.values()) {
    const p = count / total;
    entropy += -p * Math.log2(p);
  }
  return entropy;
}

function rankSuggestions(guessPool, candidates, strategy) {
  if (candidates.length === 0) return [];
  if (strategy === 'uniqueness') {
    return guessPool.map((w) => [w, scoreUniqueness(w)])
      .sort((a, b) => b[1] - a[1]);
  }
  if (strategy === 'frequency') {
    const posFreq = computeLetterFrequencies(candidates);
    return guessPool.map((w) => [w, scoreFrequency(w, posFreq)])
      .sort((a, b) => b[1] - a[1]);
  }
  // entropy
  return guessPool.map((w) => [w, entropyOfGuess(w, candidates)])
    .sort((a, b) => b[1] - a[1]);
}

// UI logic
const feedbackStates = ['b', 'y', 'g'];

function createFeedbackGrid(container) {
  container.innerHTML = '';
  for (let i = 0; i < 5; i++) {
    const cell = document.createElement('div');
    cell.className = 'feedback-cell b';
    cell.dataset.state = 'b';
    cell.textContent = 'B';
    cell.tabIndex = 0;
    cell.addEventListener('click', () => {
      const idx = feedbackStates.indexOf(cell.dataset.state);
      const next = feedbackStates[(idx + 1) % feedbackStates.length];
      cell.dataset.state = next;
      cell.className = 'feedback-cell ' + next;
      cell.textContent = next.toUpperCase();
    });
    container.appendChild(cell);
  }
}

function readFeedbackGrid(container) {
  const arr = [];
  for (const child of container.children) arr.push(child.dataset.state || 'b');
  return arr;
}

function renderClues(listEl, clues, onDelete) {
  listEl.innerHTML = '';
  clues.forEach((c, idx) => {
    const row = document.createElement('div');
    row.className = 'clue';
    const left = document.createElement('div');
    const right = document.createElement('div');
    right.className = 'pattern';
    left.innerHTML = `<span class="word">${c.guess}</span>`;
    c.pattern.forEach((p) => {
      const d = document.createElement('span');
      d.className = 'p ' + p;
      right.appendChild(d);
    });
    const del = document.createElement('button');
    del.textContent = 'Remove';
    del.addEventListener('click', () => onDelete(idx));
    row.appendChild(left);
    row.appendChild(right);
    row.appendChild(del);
    listEl.appendChild(row);
  });
}

async function loadWordLists() {
  // Try multiple sources for resilience; expect newline or JSON arrays
  const sources = {
    solutions: [
      'https://raw.githubusercontent.com/hexorx/wordlewords/master/wordle-answers-alphabetical.txt',
      'https://raw.githubusercontent.com/tabatkins/wordle-list/main/words',
    ],
    allowed: [
      'https://raw.githubusercontent.com/hexorx/wordlewords/master/wordle-allowed-guesses.txt',
      'https://raw.githubusercontent.com/tabatkins/wordle-list/main/words',
    ],
  };

  async function fetchList(urls) {
    for (const url of urls) {
      try {
        const res = await fetch(url, { mode: 'cors' });
        if (!res.ok) continue;
        const text = await res.text();
        // If JSON array
        if (text.trim().startsWith('[')) {
          const arr = JSON.parse(text);
          return arr.map((w) => String(w).toLowerCase()).filter((w) => /^[a-z]{5}$/.test(w));
        }
        // Newline separated list
        const arr = text.split(/\r?\n/).map((w) => w.trim().toLowerCase()).filter((w) => /^[a-z]{5}$/.test(w));
        if (arr.length > 0) return arr;
      } catch (_) {
        // try next source
      }
    }
    return null;
  }

  const [remoteSolutions, remoteAllowed] = await Promise.all([
    fetchList(sources.solutions),
    fetchList(sources.allowed),
  ]);

  if (Array.isArray(remoteSolutions) && remoteSolutions.length > 1000) {
    window.WORDS_SOLUTIONS = remoteSolutions;
  }
  if (Array.isArray(remoteAllowed) && remoteAllowed.length > 5000) {
    // Ensure allowed contains solutions
    const set = new Set(remoteAllowed);
    for (const s of window.WORDS_SOLUTIONS || []) set.add(s);
    window.WORDS_ALLOWED = Array.from(set);
  } else if (Array.isArray(window.WORDS_SOLUTIONS)) {
    // Fallback: at least ensure allowed includes solutions
    const existing = Array.isArray(window.WORDS_ALLOWED) ? window.WORDS_ALLOWED : [];
    const set = new Set(existing);
    for (const s of window.WORDS_SOLUTIONS) set.add(s);
    window.WORDS_ALLOWED = Array.from(set);
  }
}

function saveState(state, ui) {
  try {
    const toSave = {
      clues: state.clues,
      listType: ui.wordListSelect.value,
      strategy: ui.scoreStrategy.value,
    };
    localStorage.setItem('wordle-solver-state', JSON.stringify(toSave));
  } catch (_) {}
}

function restoreState(ui) {
  try {
    const raw = localStorage.getItem('wordle-solver-state');
    if (!raw) return null;
    const parsed = JSON.parse(raw);
    if (parsed.listType && ui.wordListSelect) ui.wordListSelect.value = parsed.listType;
    if (parsed.strategy && ui.scoreStrategy) ui.scoreStrategy.value = parsed.strategy;
    if (Array.isArray(parsed.clues)) return { clues: parsed.clues };
  } catch (_) {}
  return null;
}

async function main() {
  const guessInput = document.getElementById('guessInput');
  const feedbackGrid = document.getElementById('feedbackGrid');
  const addClueBtn = document.getElementById('addClueBtn');
  const cluesList = document.getElementById('cluesList');
  const computeBtn = document.getElementById('computeBtn');
  const suggestionsEl = document.getElementById('suggestions');
  const resetBtn = document.getElementById('resetBtn');
  const wordListSelect = document.getElementById('wordListSelect');
  const scoreStrategy = document.getElementById('scoreStrategy');

  createFeedbackGrid(feedbackGrid);

  // Load remote word lists (non-blocking for UI); fall back to embedded lists
  await loadWordLists();

  const restored = restoreState({ wordListSelect, scoreStrategy });
  const state = restored || { clues: [] };

  function updateCluesUI() {
    renderClues(cluesList, state.clues, (idx) => {
      state.clues.splice(idx, 1);
      updateCluesUI();
      saveState(state, { wordListSelect, scoreStrategy });
    });
  }

  addClueBtn.addEventListener('click', () => {
    const guess = sanitizeWord(guessInput.value);
    if (!isFiveLetter(guess)) {
      alert('Enter a 5-letter guess');
      return;
    }
    const pattern = readFeedbackGrid(feedbackGrid);
    if (pattern.length !== 5) return;
    state.clues.push({ guess, pattern });
    guessInput.value = '';
    createFeedbackGrid(feedbackGrid);
    updateCluesUI();
    saveState(state, { wordListSelect, scoreStrategy });
  });

  resetBtn.addEventListener('click', () => {
    state.clues = [];
    guessInput.value = '';
    createFeedbackGrid(feedbackGrid);
    updateCluesUI();
    suggestionsEl.innerHTML = '';
    saveState(state, { wordListSelect, scoreStrategy });
  });

  computeBtn.addEventListener('click', () => {
    const listType = wordListSelect.value;
    const baseList = listType === 'all' ? window.WORDS_ALLOWED : window.WORDS_SOLUTIONS;
    let candidates = filterCandidates(baseList, state.clues);
    const guessPool = listType === 'all' ? window.WORDS_ALLOWED : candidates;
    const strat = scoreStrategy.value;

    const t0 = performance.now();
    const ranked = rankSuggestions(guessPool, candidates, strat).slice(0, 50);
    const t1 = performance.now();

    suggestionsEl.innerHTML = '';
    ranked.forEach(([w, s], i) => {
      const li = document.createElement('li');
      li.innerHTML = `<span class="word">${w}</span> <span class="muted">— ${s.toFixed(3)}</span>`;
      suggestionsEl.appendChild(li);
    });
    const li = document.createElement('li');
    li.className = 'muted';
    li.textContent = `Searched ${guessPool.length} words over ${candidates.length} candidates in ${(t1 - t0).toFixed(0)}ms`;
    suggestionsEl.appendChild(li);

    saveState(state, { wordListSelect, scoreStrategy });
  });
}

window.addEventListener('DOMContentLoaded', main);



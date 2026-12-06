# Fluent at Work

A phone app for C1-level professional English: sentence frames for meetings, presentations and emails, IPA pronunciation under every word, spaced review, a repetition radar, a vocabulary section for reading news, and an AI conversation partner you can talk to out loud.

## Install on Android

1. Open the app's GitHub Pages address in **Chrome**.
2. Tap **Install app** in the top bar, or Chrome's **⋮ menu → Install app**.
3. Open **Settings** in the app, paste your Claude API key (from console.anthropic.com) and tap **Save and test**.
4. Allow the microphone when Chrome asks.

## Vocabulary

Open **More → Vocabulary** (or the Vocabulary tile on Home).

- **Level test**: about 48 single words from common to rare, adaptive across 1,000-word frequency bands, with made-up words to correct for guessing. It estimates your vocabulary size (about 1k to 18k words), your level and the approximate share of a news article you would understand. Retake it any time.
- **Learn**: lessons of 8 words taken from the frequency list starting just above your level. Each card has IPA, a meaning for news and general writing, collocations, a news-style sentence and audio (your phone's voice). "I already know it" skips a word for good.
- **Read**: paste an article, or have Claude write a short news passage from words you mostly know plus a few new ones. Words you don't know are highlighted, with the share of known words. Tap a word for its meaning in context and add it to your list. Then answer four comprehension questions, graded by Claude.
- **News**: pick a topic (or "Trending today") and Claude searches the web for recent articles and features rich in C1/C2 vocabulary (Claude web search tool). You get the real title, source, date and link, a condensed summary to read here (not the full article) and an "Open original" link. In the reader, advanced words are highlighted separately from other new words; tap any word to learn it in place, add it to learning or mark it known. Comprehension questions are optional. Needs a Claude API key with web search enabled for your organisation (console.anthropic.com).
- **Practise**: spaced review of the words you are learning: type the word, meaning in context, collocation. A couple of known words are spot-checked each round; a miss puts a word back into learning.
- **Statuses**: new, learning, known, mastered. Known and mastered words are never shown as new again. Back up or restore progress with **Export JSON / Import JSON** (merging never deletes).

Word cards, passages, news search, questions and grading use your Claude API key (Settings). If a request fails, the app shows the API's own error message and a Try again button. The level test, the reading highlights, the quizzes and the review of cards already made work without it.

### Word list data

`vocab-data.json` holds the 18,900 most frequent English base word forms, ranked, plus made-up words for the test. It is built by `tools/build-vocab.py` from [wordfreq](https://github.com/rspeer/wordfreq) 3.1.1 (English "large" list; data licensed **CC BY-SA 4.0**) filtered with WordNet 3.0 (Princeton; permissive licence) to keep real base forms. `vocab-data.json` is therefore shared under **CC BY-SA 4.0** (https://creativecommons.org/licenses/by-sa/4.0/) with attribution to wordfreq and WordNet. The app code is not affected by that licence.

## Privacy

- Your progress (including vocabulary), drafts and API key are stored only on your phone (browser storage).
- Your messages go to Anthropic's Claude API for feedback and replies.
- Voice input uses Chrome's built-in speech recognition, which sends audio to Google's speech service.

## Files

- `index.html`: the whole app (HTML, CSS and JavaScript in one file)
- `manifest.webmanifest`, `icons/`: install metadata and icons
- `vocab-data.json`: ranked word list for the Vocabulary section (CC BY-SA 4.0), `tools/build-vocab.py` rebuilds it
- `sw.js`: service worker for offline loading. Bump `CACHE` when you change the app.

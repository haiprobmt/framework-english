#!/usr/bin/env python3
"""Builds vocab-data.json for the Vocabulary section.

Source of the ranking: the `wordfreq` package, English "large" list (a blend of Wikipedia, subtitles, news,
books, web text, Twitter, Reddit). Its data is licensed CC BY-SA 4.0 (https://github.com/rspeer/wordfreq);
the code is Apache 2.0. WordNet 3.0 (Princeton licence, permissive) is used only to keep base word forms
that are real words: no inflections ("running"), no proper nouns, no slang that is not a lemma.
The output is therefore a derivative of CC BY-SA data and is shared under CC BY-SA 4.0 (see vocab-data.json "license").

Run (in a virtualenv):
  pip install wordfreq==3.1.1 nltk==3.9.1
  python -c "import nltk; nltk.download('wordnet')"
  python tools/build-vocab.py
"""
import json, random, re, os
from wordfreq import top_n_list
from nltk.corpus import wordnet as wn

N = 20000
words = top_n_list('en', 90000, wordlist='large')
rank_all = {w: i for i, w in enumerate(words)}


def lowercase_lemma(w):
    """True if WordNet has the word as a lowercase lemma (so not a proper noun like 'london')."""
    return any(l.name() == w for s in wn.synsets(w) for l in s.lemmas())


out = []
for i, w in enumerate(words):
    if len(out) >= N:
        break
    if not re.fullmatch(r'[a-z]{2,}', w):
        continue
    if i < 350:                       # function words and the very top of the list: keep as they are
        if len(w) >= 2 and w not in ('ll', 've', 're', 'don', 'isn', 'didn', 'doesn', 'won', 'wasn', 'couldn', 'wouldn', 'aren', 'shouldn', 'haven', 'hasn', 'ain', 'hadn', 'weren', 'mustn', 'needn', 'ok'):
            out.append(w)
        continue
    base = wn.morphy(w)
    if base != w or not lowercase_lemma(w):
        continue
    out.append(w)

# Drop regular -ing / -ed forms whose base word is already in the list (bringing, cutting, weighing, discharged...).
have = set(out)
def regular_form(w):
    for suf in ('ing', 'ed'):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            stem = w[:-len(suf)]
            if stem in have or stem + 'e' in have or (len(stem) > 2 and stem[-1] == stem[-2] and stem[:-1] in have):
                return True
    return False
out = [w for i, w in enumerate(out) if i < 350 or not regular_form(w)]

# Pseudo-words for the yes/no vocabulary test: letter-bigram Markov chains over real words, kept only if the
# result is not a word in the big list or in WordNet. Fixed seed, so the file is reproducible.
random.seed(2026)
pool = [w for w in out[:6000] if len(w) >= 5]
bigram = {}
for w in pool:
    s = '^' + w + '$'
    for a, b, c in zip(s, s[1:], s[2:]):
        bigram.setdefault(a + b, []).append(c)
nonwords = set()
while len(nonwords) < 160:
    s = '^' + random.choice(pool)[:2]
    while not s.endswith('$') and len(s) < 11:
        s += random.choice(bigram.get(s[-2:], ['$']))
    w = s.strip('^$')
    if 5 <= len(w) <= 10 and w not in rank_all and not wn.synsets(w) and not any(w.startswith(x) and x in rank_all for x in (w[:-1], w[:-2])):
        nonwords.add(w)

data = {
    'v': 1,
    'words': ' '.join(out),
    'nonwords': ' '.join(sorted(nonwords)),
    'source': 'wordfreq 3.1.1 (English large list), filtered with WordNet 3.0 to base word forms',
    'license': 'CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/ . Based on wordfreq by Robyn Speer et al. (https://github.com/rspeer/wordfreq) and WordNet 3.0 (Princeton University).',
}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vocab-data.json')
with open(path, 'w', encoding='utf8') as f:
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
print(len(out), 'words,', len(nonwords), 'non-words,', os.path.getsize(path), 'bytes')
for r in (0, 999, 2999, 4999, 9999, 14999, len(out) - 1):
    print(r + 1, out[r])

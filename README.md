# TripAdvisor hotel reviews: text preprocessing

A preprocessing walk-through on hotel reviews: `main.py` takes each review
through the usual NLP cleaning steps, prints the first rows after every
step, and ends by counting the most common words.

`TODO(you):` name the course or tutorial, and where the CSV comes from (it
looks like a 109-row sample of the Kaggle "TripAdvisor Hotel Reviews" set).

## Data

`tripadvisor_hotel_reviews.csv`: 109 reviews with a 1–5 star `Rating`
(1★: 10, 2★: 12, 3★: 12, 4★: 37, 5★: 38). The ratings are loaded but not used
by the script.

## Steps in `main.py`

| Step | Column | How |
|---|---|---|
| Lowercase | `Reviews_lowercase` | `str.lower()` |
| Remove punctuation | `Cleaned_reviews` | regex `[^\w\s]` → "" |
| Remove stopwords | `stopped_reviews` | NLTK English list, **keeping "not"** so "not clean" does not become "clean" |
| Tokenise | `tokenize_reviews` | NLTK `word_tokenize` |
| Stem | `Stemmed_reviews` | Porter stemmer ("staying" → "stay", "parking" → "park") |
| Lemmatise | `lemmatizer_reviews` | WordNet lemmatiser ("rooms" → "room") |
| Count words | – | `nltk.ngrams(..., 1)` over all lemmatised tokens, then `value_counts()` |

Stemming chops word endings by rule and can produce non-words
("beautiful" → "beauti"). Lemmatising looks words up in a dictionary and
returns real words, but without a part-of-speech tag WordNet treats every
word as a noun, so verb forms like "stayed" and "booked" are left as they are. The script
computes both and uses the lemmas for the word counts.

## Run it

```bash
pip install pandas nltk
python main.py
```

The first run downloads the NLTK data it needs (`punkt_tab`,
`stopwords`, `wordnet`).

## Next steps not done yet

- Use the ratings: compare the top words in 1–2★ reviews with 4–5★ reviews.
- Count two-word phrases (`nltk.ngrams(..., 2)`), which say more than single
  words ("front desk", "not clean").

`TODO(you):` if you used AI coding assistants on this, add the line "Built with help from AI coding assistants."

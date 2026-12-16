# Blind Date With a Book

Discover a book through clues. Search by story or feeling, compare three anonymous picks, then unwrap one to see the title, cover and a reading link.

## Quick start

Use Python 3.12. Run from this directory.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

The default mode needs no model service or credentials. Run python test_demo.py for offline checks.

## Publish on Streamlit Community Cloud

1. Create an empty public GitHub repository named blind-date-books. Upload the extracted contents of this folder at the repository root, including search.npz and catalog.py. Keep secrets.toml off GitHub.
2. Visit https://share.streamlit.io/ and connect GitHub. Create an app from the repository, main branch, app.py. Choose Python 3.12 under Advanced settings. Deploy.
3. Open the resulting URL in a private window. Try “A psychological thriller with an unreliable narrator”, reveal a book, toggle the note and start over.
4. Optional generative mode: create a key at https://console.groq.com/keys and put the following in the hosted app's Secrets settings. Replace the example privately. Never post a key in the repository or chat.

       GROQ_API_KEY = "your-private-key"

Without a key, Why this book? shows labeled match details from profile metadata. With a key, clicking it sends the reader’s request and profile to Groq for generation using openai/gpt-oss-20b. The interface discloses this before use. Quotas and charges depend on your provider account. A public endpoint can exhaust your quota. Use a free-only project and monitor usage. The rest of the app works if the model is unavailable.

To run your original local Nomic + Gemma setup, open Ollama with nomic-embed-text and gemma3:12b installed. Run:

    BOOK_OLLAMA=1 python -m streamlit run app.py

## Retrieval

The default shelf contains 41 curated profiles. The expanded catalog adds 7,699 community-tagged records including 14 additional hand-written profiles. Only profiles with original story clues support personalized notes. Named genres automatically search the expanded set. The wider search uses genre rules, a keyword shortlist and semantic reranking. Mood rules add relevant terms. Results can vary on ties.

The portable index uses TF-IDF and truncated SVD with 128 dimensions. Rebuild after catalog changes with python -m pip install scikit-learn then python build_index.py. The included index avoids training at startup. Local Ollama mode uses Nomic embeddings with the same portable fallback. The model sees a brief profile, not the whole novel. Notes and reader tags may be inaccurate.

## Attribution

shelves.json is adapted from Goodbooks-10k by Zygmunt Zając, https://github.com/zygmuntz/goodbooks-10k (books.csv, tags.csv and book_tags.csv). The adapted dataset is distributed under the same Creative Commons Attribution-ShareAlike 4.0 International license, https://creativecommons.org/licenses/by-sa/4.0/ . Changes include English-language and original-year filters (1950–2017), normalized title deduplication, tag filtering and aggregation, field selection, ISBN validation and ISBN-10 conversion. 7,144 records have checksum-valid ISBNs. The author field may include other contributors. The year refers to original publication and may differ from the linked edition. No cover files or publisher blurbs are bundled.

Classic catalog metadata from https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz . Cover lookup and search links use https://openlibrary.org . Revealing a book can request its cover from Open Library or Project Gutenberg.

## Genre update

An explicit supported genre automatically searches both collections. The first recognized genre (preferring longer names) filters records by category before ranking. Reader labels may be incomplete. Six existing thrillers now have original clues and reading notes. Three have explicit unreliable-narration metadata. An unreliable narrator request prioritizes those profiles within the selected genre. Other tropes and complex exclusions are not strict filters. The full dataset is unchanged. The test suite covers the exact thriller prompt with and without mock embeddings.

The romance and horror update adds eight hand-written clues to existing titles. It filters specific romance tropes and supernatural or paranormal tags, and interprets several fear-related requests as horror. These are rule-based heuristics using reader tags. They cannot guarantee a particular reaction. Some wider entries still have only tags.

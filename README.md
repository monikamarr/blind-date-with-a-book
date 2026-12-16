# Blind Date With a Book

### AI-powered book discovery through semantic search and anonymous recommendations

[Live Demo](https://blind-date-with-a-book.streamlit.app/) · [Portfolio](https://monikamarr.github.io/)

Blind Date With a Book is an interactive book recommendation application that helps readers discover books based on natural language descriptions, emotional context, literary preferences and personal experiences.

Inspired by the concept of a blind date, the application presents three anonymous book recommendations before revealing their titles, authors and covers.

The project explores how natural language processing, hybrid information retrieval and generative AI can create a more personalized book discovery experience.

## How It Works

Users describe what they would like to read in their own words.

For example:

> I want a psychological thriller with an unreliable narrator and unexpected twists.

> I want a cozy story about friendship, small towns and finding somewhere I belong.

> I recently lost my job and feel like I'm falling behind everyone else my age.

The recommendation engine interprets the request, identifies relevant books and presents three anonymous recommendations.

Readers select the description that resonates with them before discovering the book's identity and exploring why it was recommended.

## Key Features

- **Natural Language Search** — Search using conversational descriptions instead of predefined categories.
- **Semantic Retrieval** — Identify conceptually related books using vector representations.
- **Hybrid Search** — Combine keyword matching, semantic similarity and rule-based filtering.
- **Mood-Based Recommendations** — Interpret emotional context and personal situations to suggest relevant reading.
- **Genre and Trope Detection** — Recognize preferences such as psychological thrillers, supernatural horror, slow-burn romance and enemies-to-lovers.
- **Anonymous Recommendations** — Present three book profiles without revealing titles or authors.
- **AI-Generated Reading Notes** — Generate personalized explanations grounded in retrieved book profiles when generative mode is enabled.
- **Graceful Fallbacks** — Maintain recommendation functionality when external language models are unavailable.
- **Book Discovery Links** — Retrieve available cover images and provide links to explore selected books.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit, HTML, CSS |
| Natural Language Processing | TF-IDF, Latent Semantic Analysis |
| Machine Learning | Scikit-learn, NumPy |
| Dimensionality Reduction | Truncated SVD |
| Information Retrieval | Keyword search, semantic similarity, reranking |
| Generative AI | Groq API, GPT-OSS 20B |
| Local AI Inference | Ollama, Gemma 3, Nomic Embed Text |
| Data Storage | JSON, NumPy NPZ |
| Deployment | Streamlit Community Cloud |

## Dataset

The recommendation engine searches a catalog of **7,740 books**, combining curated literary profiles with community-generated reading metadata.

| Dataset component | Count |
|---|---:|
| Total searchable books | 7,740 |
| Curated book collection | 41 |
| Expanded catalog | 7,699 |
| Books with original narrative profiles | 55 |
| Semantic vector dimensions | 128 |

The catalog combines classic literature and contemporary fiction across multiple genres.

### Data Sources

- Goodbooks-10k
- Project Gutenberg
- Open Library
- Manually curated book profiles

Book representations incorporate available metadata such as:

- Genres
- Themes
- Emotional tone
- Reader-generated tags
- Literary tropes
- Publication information
- Original narrative clues

The application supports recommendations without requiring access to the full text of copyrighted books.

## Recommendation Architecture

```mermaid
flowchart TD
    A[User Request] --> B[Query Processing]
    B --> C[Genre and Trope Detection]
    B --> D[Mood Interpretation]

    C --> E[Candidate Filtering]
    D --> E

    E --> F[Keyword Retrieval]
    F --> G[Semantic Reranking]

    H[Precomputed Vector Index] --> G
    I[Book Metadata] --> G

    G --> J[Top Three Recommendations]
    J --> K[Anonymous Book Profiles]
    K --> L[User Selection]
    L --> M[Book Reveal]

    M --> N[Why This Book?]
    N --> O[Optional LLM Generation]
    N --> P[Metadata-Based Explanation]
```

The architecture separates recommendation retrieval from language generation, allowing the application to identify relevant books independently of external generative AI services.

## Natural Language Processing

### 1. Query Interpretation

Users can describe books through genres, themes, emotional states, character relationships or personal circumstances.

The application processes incoming requests using a combination of:

- Text normalization
- Genre recognition
- Keyword extraction and matching
- Mood-based query expansion
- Literary trope detection
- Rule-based intent interpretation

For example, a request describing career uncertainty may be expanded to include concepts associated with identity, belonging, personal growth and new beginnings.

This helps bridge the vocabulary gap between conversational user requests and structured book metadata.

### 2. TF-IDF Vectorization

Term Frequency-Inverse Document Frequency (TF-IDF) converts textual book representations into numerical feature vectors.

The technique assigns greater importance to terms that are informative within individual book profiles while reducing the influence of frequently occurring terms across the catalog.

This provides a foundation for identifying relevant books through textual similarity.

### 3. Latent Semantic Analysis

Truncated Singular Value Decomposition (SVD) reduces the high-dimensional TF-IDF representation into a 128-dimensional latent semantic space.

Dimensionality reduction helps:

- Capture relationships between frequently co-occurring concepts
- Reduce the dimensionality of sparse text representations
- Improve computational efficiency
- Support similarity matching beyond exact keyword overlap

The resulting vector representations are precomputed and stored in a compressed NumPy index.

### 4. Hybrid Retrieval

The recommendation engine combines lexical retrieval, semantic similarity and structured filtering.

Different retrieval strategies address different types of user requests.

| Retrieval method | Purpose |
|---|---|
| Keyword matching | Identify explicit terms and preferences |
| Semantic similarity | Identify related themes and concepts |
| Genre filtering | Restrict candidates to relevant categories |
| Trope detection | Recognize specific narrative preferences |
| Mood expansion | Incorporate emotional and situational context |
| Reranking | Prioritize relevant candidates |

Explicitly recognized genres trigger a search across the expanded catalog. More open-ended emotional requests can benefit from the richer descriptions available in the curated collection.

This hybrid approach helps preserve specific user requirements while supporting exploratory recommendations.

## Retrieval-Augmented Generation

The application includes an optional Retrieval-Augmented Generation (RAG) component that produces personalized reading notes.

After a user selects a recommendation, the application can retrieve the corresponding book profile and provide it to a language model alongside the original request.

The generation pipeline consists of:

1. Retrieving the selected book's narrative profile.
2. Combining relevant metadata with the user's original request.
3. Constructing a context-grounded prompt.
4. Generating a personalized explanation of the recommendation.
5. Displaying the reading note alongside the selected book.

Generated explanations are grounded in available book metadata and original narrative profiles.

Books containing only community-generated tags use metadata-based match details to reduce unsupported plot claims.

### Example

**User request**

> I want something comforting about finding belonging and starting over.

**Recommended book**

*Anne of Green Gables* — L. M. Montgomery

**Retrieved context**

- Small-town setting
- Found family
- Friendship
- Belonging
- New beginnings

**Illustrative reading note**

> A quiet farmhouse, unexpected friendships and a young girl's determination to find a place she can call home make this a gentle companion for anyone navigating a new beginning.

## Model Configurations

The application supports multiple execution modes to balance recommendation quality, infrastructure requirements and operating costs.

| Configuration | Retrieval | Explanation |
|---|---|---|
| Default | TF-IDF and Truncated SVD | Metadata-based matching |
| Cloud AI | TF-IDF and Truncated SVD | GPT-OSS 20B through Groq |
| Local AI | Nomic embeddings with portable fallback | Gemma 3 12B through Ollama |

Core recommendation functionality remains available without model credentials or a continuously running inference service.

## Data Engineering

The expanded catalog was developed through a preprocessing pipeline that transforms raw book and community-tag datasets into searchable records.

Processing steps include:

- Filtering by language and publication year
- Normalizing book titles
- Removing duplicate records
- Cleaning and aggregating reader-generated tags
- Selecting relevant metadata fields
- Validating ISBN identifiers
- Converting eligible ISBN-10 identifiers
- Constructing searchable text representations
- Generating TF-IDF vectors
- Applying dimensionality reduction
- Exporting a precomputed search index

Precomputing the retrieval index eliminates the need to refit the vectorizer and dimensionality reduction model during application startup.

## Engineering Challenges

### Balancing Semantic Relevance and Explicit Preferences

Semantic similarity can retrieve books with related emotional themes while overlooking explicit genre requirements.

For example, a request for a psychological thriller could retrieve reflective fiction about uncertainty or identity without satisfying the requested genre.

The retrieval pipeline incorporates genre-aware candidate filtering before semantic reranking to improve adherence to explicit preferences.

### Handling Sparse Metadata

Community-generated tags provide broad catalog coverage but often lack sufficient narrative context for detailed explanations.

The application distinguishes between curated narrative profiles and tag-only records, adapting its presentation and explanation strategy to the available evidence.

### Reducing Unsupported AI-Generated Claims

Language models can introduce unsupported plot details when provided with limited context.

The application restricts personalized generation to books with original narrative profiles and provides metadata-based explanations when richer context is unavailable.

### Maintaining Availability

External inference services introduce dependencies on network availability, credentials and usage limits.

Separating retrieval from generation allows the recommendation engine to remain functional when generative AI services are unavailable.

## Testing and Validation

The project includes automated offline regression tests covering recommendation behavior, including genre-specific queries and unreliable narrator preferences.

Representative test scenarios include:

| User request | Expected behavior |
|---|---|
| Psychological thriller with an unreliable narrator | Prioritize relevant thriller profiles |
| Slow-burn enemies-to-lovers romance | Apply romance and trope-aware filtering |
| Genuinely terrifying supernatural fiction | Prioritize horror and supernatural metadata |
| Cozy story about friendship and belonging | Retrieve thematically relevant profiles |
| Career uncertainty and personal comparison | Identify relevant emotional themes |

These scenarios support qualitative evaluation of retrieval behavior.

Automated regression checks can be executed with:

```bash
python test_demo.py
```

The test suite also includes mocked embedding scenarios, allowing retrieval behavior to be checked without running a local language model.

## Project Structure

```text
blind-date-with-a-book/
├── .streamlit/
│   └── config.toml
├── app.py
├── catalog.py
├── build_index.py
├── books.json
├── shelves.json
├── search.npz
├── test_demo.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface and recommendation workflow |
| `catalog.py` | Catalog management and retrieval logic |
| `build_index.py` | Vectorization and search index generation |
| `books.json` | Curated book profiles |
| `shelves.json` | Expanded book catalog and reader metadata |
| `search.npz` | Precomputed semantic search index |
| `test_demo.py` | Automated regression tests |
| `config.toml` | Application appearance and configuration |

## Local Development

### Clone the repository

```bash
git clone https://github.com/monikamarr/blind-date-with-a-book.git
cd blind-date-with-a-book
```

### Create a virtual environment

Python 3.12 is recommended.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
python -m streamlit run app.py
```

The application includes a precomputed search index and supports default retrieval without external model credentials.

### Rebuild the search index

After modifying the book catalog:

```bash
python -m pip install scikit-learn
python build_index.py
```

### Optional Local AI Inference

Install Ollama and retrieve the required models:

```bash
ollama pull nomic-embed-text
ollama pull gemma3:12b
```

With Ollama running, start the application in local AI mode:

```bash
BOOK_OLLAMA=1 python -m streamlit run app.py
```

### Optional Cloud AI Inference

Cloud-based reading notes can be enabled through the `GROQ_API_KEY` Streamlit secret.

Credentials should be stored securely and excluded from version control. When readers request a generated note, their query and the selected book profile are shared with the configured inference provider.

## Limitations

- Recommendation quality depends on the completeness and accuracy of available book metadata.
- Community-generated tags may contain subjective or inconsistent classifications.
- The expanded catalog has limited coverage of recent publications.
- Rule-based genre and trope detection cannot capture every combination of literary preferences.
- Latent Semantic Analysis captures statistical relationships between terms but has limited contextual understanding compared with transformer-based embeddings.
- AI-generated reading notes may contain inaccuracies.
- Recommendation quality has not yet been evaluated against a large, independently labeled relevance dataset.

## Future Improvements

- Introduce transformer-based sentence embeddings for default semantic retrieval.
- Evaluate retrieval quality using Precision@K, Recall@K and NDCG.
- Incorporate user feedback into recommendation reranking.
- Implement recommendation diversity through Maximal Marginal Relevance.
- Expand the catalog with more recent publications.
- Support multi-genre requests and complex exclusion criteria.
- Introduce a dedicated vector database for larger-scale retrieval.
- Develop automated evaluation for generated reading notes and factual grounding.

## Data Sources and Attribution

### Goodbooks-10k

The expanded catalog in `shelves.json` is adapted from [Goodbooks-10k](https://github.com/zygmuntz/goodbooks-10k) by Zygmunt Zając.

Source files include:

- `books.csv`
- `tags.csv`
- `book_tags.csv`

Modifications include English-language and original publication year filtering (1950–2017), normalized title deduplication, tag filtering and aggregation, field selection, ISBN validation and ISBN-10 conversion.

The resulting dataset contains 7,144 records with checksum-valid ISBNs.

The adapted dataset is distributed under the same [Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/).

Author metadata may include additional contributors. Publication years refer to original publication dates and may differ from linked editions.

### Project Gutenberg

Classic literature metadata is sourced from the [Project Gutenberg Catalog](https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz).

### Open Library

Book cover retrieval and external discovery links are supported through [Open Library](https://openlibrary.org/).

Cover images may be requested from Open Library or Project Gutenberg when a recommendation is revealed. No cover image files or publisher descriptions are bundled with the application.

## Author

**Monika Marek**

[Portfolio](https://monikamarr.github.io/) · [GitHub](https://github.com/monikamarr)

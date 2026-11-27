# Inputs and reuse

Run with Python 3.12 and the two dependencies pinned in requirements.txt. Retrieve the original assets into the local paths and verify each SHA-256 in manifest.json. Keep raw inputs local; they are **not** part of the release. Then run counts.py, now.py and wild_sensitivity.py from their directory. The all-conversation WildChat counts are in the groups field of wild-sensitivity.json; they also appear separately in wild-counts.json. counts.csv is the shared derived aggregate.

- Corpus of News on the Web and GloWbE: the provider's free samples and terms are available at https://www.corpusdata.org/formats.asp . Do not infer redistribution rights from free downloads. No raw text or publisher-level cells are distributed.
- ICE Nigeria: University of Münster open data record (DOI 10.17879/26968583686); source terms are shown on the record. The counted portion is written text without speaker tags. No transcripts, speaker metadata or original text are redistributed.
- HC3: original Hello-SimpleAI release, English all.jsonl, at the manifest's fixed commit. This note republishes no questions or replies.
- WildChat-1M: original Allen Institute release, training shard 0 at the manifest's fixed commit. May contain sensitive or offensive material. Only model/time and language/role/text supplied to the counter; no record-level data are exported.
- PubMed samples: Juzek and Ward, COLING 2025 release; see the repository's source-text caveats. No abstracts are reproduced.

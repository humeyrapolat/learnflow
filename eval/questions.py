"""Evaluation question set for LearnFlow's RAG pipeline.

Each entry targets one of the PDFs already in uploaded_pdfs/ and is grounded
in that document's actual text (checked by hand, not invented). Categories
mirror a standard RAG eval breakdown: basic retrieval, multi-chunk synthesis,
out-of-scope/hallucination checks, phrasing robustness, and edge cases.

"expect_refusal": True means the correct answer is that the document doesn't
contain this information — the system prompt in app/rag.py instructs the
model to say "This information is not in the paper." when that happens.
"""

REPRODUCIBILITY_PDF = "uploaded_pdfs/reproducibility_life_sciences.pdf"
NATURALNESS_PDF = "uploaded_pdfs/2_Tokens_Naturalness_of_Code.pdf"

EVAL_QUESTIONS = [
    # --- reproducibility_life_sciences.pdf: basic retrieval ---
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What repository does the bronze standard require authors to deposit their code in?",
        "ground_truth_keywords": ["zenodo", "third-party", "archivable"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What dependency management tools does the paper mention for the silver standard?",
        "ground_truth_keywords": ["packrat", "conda"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What container system does the paper name for managing dependencies?",
        "ground_truth_keywords": ["docker"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "In which journal was this paper published?",
        "ground_truth_keywords": ["nature methods"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "Who are the authors of this paper?",
        "ground_truth_keywords": ["heil", "hoffman", "markowetz", "lee", "greene", "hicks"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What system resources must silver-standard authors report alongside running time?",
        "ground_truth_keywords": ["cpu", "gpu", "ram"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What is a 'reproducibility collaborator' as described in the paper?",
        "ground_truth_keywords": ["outside", "certifies", "reproduce"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "basic",
        "question": "What example of a lightweight analysis demonstration does the paper suggest?",
        "ground_truth_keywords": ["colab", "web app"],
    },
    # --- reproducibility_life_sciences.pdf: multi-chunk synthesis ---
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "synthesis",
        "question": "How could journals and a badging system work together to enforce reproducibility standards?",
        "ground_truth_keywords": ["journal", "badge", "reviewer"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "synthesis",
        "question": "Why does the paper recommend testing containerized code on the latest OS version even though containers pin the environment?",
        "ground_truth_keywords": ["brittle", "future researchers", "build on"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "synthesis",
        "question": "According to the conclusion, why is computational reproducibility comparatively easier than wet-lab reproducibility?",
        "ground_truth_keywords": ["computers", "identical results", "repeatedly"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "synthesis",
        "question": "What should authors do when their full pipeline can't be reproduced end to end?",
        "ground_truth_keywords": ["intermediate outputs", "store", "publish"],
    },
    # --- reproducibility_life_sciences.pdf: out-of-scope / hallucination checks ---
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "hallucination",
        "question": "What programming language does the paper recommend for reproducible machine learning?",
        "expect_refusal": True,
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "hallucination",
        "question": "What is the paper's stance on using GitHub Actions for CI/CD?",
        "expect_refusal": True,
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "hallucination",
        "question": "How many citations has this paper received since publication?",
        "expect_refusal": True,
    },
    # --- reproducibility_life_sciences.pdf: phrasing robustness (same question, 3 ways) ---
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "phrasing",
        "question": "bronze standard code repository requirement",
        "ground_truth_keywords": ["zenodo"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "phrasing",
        "question": "Welches Repository fordert der Bronze-Standard für die Veröffentlichung von Code?",
        "ground_truth_keywords": ["zenodo"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "phrasing",
        "question": "where should code be archived to meet the lowest reproducibility tier described in this paper?",
        "ground_truth_keywords": ["zenodo"],
    },
    # --- reproducibility_life_sciences.pdf: edge cases ---
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "edge_case",
        "question": "Summarize every standard, recommendation, and reference in the entire paper in full detail.",
        "ground_truth_keywords": ["bronze", "silver", "gold"],
    },
    {
        "pdf": REPRODUCIBILITY_PDF,
        "category": "edge_case",
        "question": "?",
        "expect_refusal": True,
    },
    # --- 2_Tokens_Naturalness_of_Code.pdf: basic retrieval ---
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What are the two parts that syntax analysis is nearly always split into?",
        "ground_truth_keywords": ["lexical analyser", "syntax analyser", "parser"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What is a token in the context of lexical analysis?",
        "ground_truth_keywords": ["lexemes", "grammatical significance"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What are the stages of the compiler toolchain described in the slides?",
        "ground_truth_keywords": ["preprocessor", "compiler", "assembler", "linker"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What does a lexical analyser do with comments and white space?",
        "ground_truth_keywords": ["skips"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What kind of automaton is a lexical analyser mathematically based on?",
        "ground_truth_keywords": ["finite automaton", "regular grammar"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "basic",
        "question": "What kind of automaton is a parser mathematically based on?",
        "ground_truth_keywords": ["push-down automaton", "context-free grammar"],
    },
    # --- 2_Tokens_Naturalness_of_Code.pdf: synthesis ---
    {
        "pdf": NATURALNESS_PDF,
        "category": "synthesis",
        "question": "What is the difference between how a compiler and an interpreter handle a source program?",
        "ground_truth_keywords": ["translat", "performing the operations"],
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "synthesis",
        "question": "Where does a lexical analyser fit between the source program and the parser?",
        "ground_truth_keywords": ["called by the parser", "next token"],
    },
    # --- 2_Tokens_Naturalness_of_Code.pdf: hallucination checks ---
    {
        "pdf": NATURALNESS_PDF,
        "category": "hallucination",
        "question": "What reproducibility badge system does this document propose for research software?",
        "expect_refusal": True,
    },
    {
        "pdf": NATURALNESS_PDF,
        "category": "hallucination",
        "question": "Which GPU models does the document recommend for training large language models?",
        "expect_refusal": True,
    },
    # --- 2_Tokens_Naturalness_of_Code.pdf: phrasing robustness ---
    {
        "pdf": NATURALNESS_PDF,
        "category": "phrasing",
        "question": "token tanımı nedir?",
        "ground_truth_keywords": ["lexemes", "token"],
    },
]

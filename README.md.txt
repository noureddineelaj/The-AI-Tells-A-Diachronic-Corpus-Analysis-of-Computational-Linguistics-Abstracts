The AI Tells: A Diachronic Corpus Analysis of Computational Linguistics Abstracts
This repository contains the data, methodology, and results for a Discourse Analysis Project completed during the Summer Semester 2026 within the Data and Discourse Studies program at the Technical University Darmstadt. 
Author: Noureddine El Ajouri 
Supervisor: Prof. Marcus Müller 
Project Overview
While foundational research focuses on AI detection, this study investigates how large language models (LLMs) are reshaping scholarly prose. By exploring how researchers absorb AI stylistic signatures, this project measures syntactic leveling and the potential loss of unique authorial voices. 
Using the empirical framework of Juzek and Ward (2024), this study operationalizes stylistic homogenization as a measurable variable through a 21-word lexicon of 'AI tells'. 
Research Questions
RQ 1: What is the rate of change in the use of specific “LLM-signature” words within abstracts published in computational linguistics between the pre-AI baseline (June 2018 – November 2021) and the post-AI era (December 2022 – May 2026)? 
RQ 2: In which syntactic contexts do these high-frequency terms occur in post-ChatGPT academic discourse? 
Dataset
The dataset comprises public, anonymized abstracts scraped from arXiv's computational linguistics (cs.CL) section. The data was programmatically balanced to ensure linguistic shifts are not artifacts of publication volume. As the data is fully public and anonymized, no ethical or privacy concerns apply. 
Total Extraction: 44,698 abstracts 
Pre-AI (2018–2021): 22,349 abstracts yielding 3.5M tokens 
Post-AI (2022–2026): 22,349 abstracts yielding 3.9M tokens 
Methodology & Tools
This project utilizes quantitative and qualitative workflow to analyze the 7.5 million-token corpus. 
Python & Pandas: Used for arXiv extraction, dataframe processing, and corpus equalization. 
AntConc + Regex: Employed for a simultaneous search of 21 target words (Regex OR) to find absolute frequencies (RQ1) and to conduct KWIC and Cluster/n-gram analysis for identifying surrounding syntactic patterns (RQ2). 
Key Results
The data confirms a massive shift in modern academic vocabulary, suggesting human writers are actively absorbing the stylistic syntax of LLMs. 
Frequency Spikes: Preliminary tests show that AI-signature vocabulary exploded in the post-AI era. The term underscore spiked from 6 to 219 uses, while the verb delve rose from 13 to 146. 
Syntactic Rigidity: Writers appear locked into automated sentence formulas rather than applying new words creatively. For example, the term advancements shot up from 118 to 889 uses, often locked into predictable introductory framing such as "Recent advancements in large" which repeated 122 times. 
Abstract Length: Post-AI abstracts are 10.7% longer on average. 
These findings indicate that researchers are actively synthesizing their unique author voices into a standardized, highly predictable AI dialect. 
Limitations & Mitigations
Domain Restriction: The dataset is restricted to computational linguistics (cs.CL), which may not represent all of academia perfectly. However, this deliberate control prevents organic, discipline-specific jargon shifts from artificially skewing the frequency data. 
Text Segment Focus: The study analyzes abstracts rather than full-text manuscripts. This is mitigated by the fact that abstracts are highly edited, standardized, and information-rich, making them ideal for measuring deliberate authorial stylistic choices.
# Latest Paper Scout Digest

Latest daily digest: [2027-01-02](2027-01-02.md).

# Paper Scout Digest - 2027-01-02

## Run Summary

- **Run ID:** 133
- **Candidates fetched:** 106
- **New unique papers:** 100
- **Relevant:** 10
- **Maybe relevant:** 1
- **Irrelevant:** 95
- **Source summary:** arxiv: 0, openalex: 100, semantic_scholar: 6

## Source Warnings

- arxiv failed for 'Engram language model': timeout error for https://export.arxiv.org/api/query?search_query=all%3AEngram+AND+all%3Alanguage+AND+all%3Amodel&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: The read operation timed out
- arxiv failed for 'conditional memory': http error for https://export.arxiv.org/api/query?search_query=all%3A%22conditional+memory%22&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Too Many Requests
- arxiv failed for 'n-gram memory transformer': http error for https://export.arxiv.org/api/query?search_query=all%3An+AND+all%3Agram+AND+all%3Amemory+AND+all%3Atransformer&start=0&max_results=25&sortBy=submittedDate&sortOrder=descending: request failed after 3 attempts: HTTP Error 429: Unknown Error
- openalex: incomplete discovery window for 'deepseek engram'; single-page record limit reached.
- openalex: incomplete discovery window for 'cross-model memory transfer'; single-page record limit reached.
- openalex: incomplete discovery window for 'hashed memory language model'; single-page record limit reached.
- openalex: incomplete discovery window for 'learned lookup memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'engram'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'conditional memory language model'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'frozen memory reader adaptation'; single-page record limit reached.
- semantic_scholar: incomplete discovery window for 'tokenizer-agnostic engram'; single-page record limit reached.

## Highly Relevant

### [KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents](https://arxiv.org/abs/2612.22802v2)

- **Authors:** Wenhui Sun, Ming Zhao, Jianhua Lu
- **Date:** 2026-12-14
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Reasoning and tool outputs can occupy over two-thirds of a coding agent's context. Long-horizon agents repeatedly pause for tool calls and resume with growing histories. Even while an agent waits, its key--value cache can occupy GPU memory needed by others. Evicting entries can make a request cheaper, yet the agent may spend the savings on extra requests to recover lost information. We present KV-CHEESE, a learned...

### [Beyond Successful Play: Diagnosing Opponent Modeling in Large Language Models](https://arxiv.org/abs/2610.17310v1)

- **Authors:** Hanbo Xie, Yue Zhao, Robert C. Wilson
- **Date:** 2026-10-12
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Language-model agents are expected to adapt to others whose behavior changes through interaction. Yet adaptation may rely on learned behavioral patterns rather than theory of mind (ToM): the ability to infer others' mental states, including beliefs and intentions. We introduce a benchmark and diagnostic framework for repeated hide-and-seek against algorithmic opponents with explicitly defined recursive belief upda...

### [When a Conceptor Complement Becomes Gain: Operator Geometry and Behavioral Attribution in Language Models](https://arxiv.org/abs/2610.16325v2)

- **Authors:** Shuhul Razdan, R Balamurugan
- **Date:** 2026-10-12
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** When a steering intervention changes a language model's behavior, which part of the intervention deserves the credit? We test this question for a target-centered, scaled conceptor complement by removing its fitted covariance filter while preserving the same target-specific center and gain. At the original aperture $α=.05$ and gain $β=2$, all 21 fitted maps across three models and seven targets expand every directi...

### [Engram Injection: A Study of Temporal Validity in Parametric Language-Model Memory](https://arxiv.org/abs/2610.15882v2)

- **Authors:** Sam Siavoshian, Omar Ramadan, Amin M. E-A. Diab, Amir K. Saeed, Benjamin A. Johnson, Benjamin M. Rodriguez
- **Date:** 2026-10-11
- **Source:** arxiv
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** A stored fact may stop being valid when a user changes a preference or an event replaces an earlier one. We study whether a language model can learn these changes in its parameters and answer correctly from only a question and the current time. Engram Injection stores facts in LoRA adapters and supplies the clock th...

### [Engram Injection: A Study of Temporal Validity in Parametric Language-Model Memory](https://arxiv.org/abs/2610.15882v2)

- **Authors:** Sam Siavoshian, Omar Ramadan, Amin M. E-A. Diab, Amir K. Saeed, Benjamin A. Johnson, Benjamin M. Rodriguez
- **Date:** 2026-10-11
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** A stored fact may stop being valid when a user changes a preference or an event replaces an earlier one. We study whether a language model can learn these changes in its parameters and answer correctly from only a question and the current time. Engram Injection stores facts in LoRA adapters and supplies the clock through FiLM conditioning on a frozen Qwen2.5-3B-Instruct model. We compare it with additive clock con...

### [A Sovereign, Indic-First, Reasoning Model](https://arxiv.org/abs/2610.15371v1)

- **Authors:** Sutanshu Saksena Raj, Prasanjith Pasunuti, Parijat Chatterjee, Daksh Maan, Purusharth Malik, Nayanjit Sarkar, et al.
- **Date:** 2026-10-11
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Gnani-Evon-v3.3-30B-A3B is a long-context hybrid Mamba-Transformer mixture-of-experts model for reasoning, instruction following, and tool use in English and eight Indian languages. Starting from NVIDIA's Nemotron-3-Nano-30B-A3B checkpoint, it retains the 52-layer backbone and changes the vocabulary, training data, and post-training objectives. An in-place expansion from 131,072 to 163,072 tokens reduces mean Indi...

### [Mine or Yours? Self-Other Confusion in Latent LLM Communication](https://arxiv.org/abs/2610.33020v3)

- **Authors:** Yunlong Xu
- **Date:** 2026-10-08
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** If two minds were linked, would each still know which thoughts are its own? We show that latent communication between language models can induce self-other confusion. Two copies of a model receive different instructions and make independent decisions. One then attends to both key-value caches. With overlapping token positions and equal weights, Qwen3-4B and Llama-3.1-8B correctly report a fact given only to their...

### [LifeFuse-Mem: Lifecycle-Aware Residual Fusion Against Temporary Instruction Overwriting for Long-Term Memory](https://arxiv.org/abs/2609.12436v2)

- **Authors:** Hanyu Zhao, Yuqian Feng, Zhenyu Song, Zihan Que, Yuanchao Cheng, Yance Jiao, et al.
- **Date:** 2026-09-11
- **Source:** openalex
- **Relevance:** relevant (10/100)
- **Reason:** Excluded: no substantive title/abstract evidence of Engram-style or related model-integrated conditional memory.
- **Tags:** untagged
- **Abstract summary:** Long-horizon personal AI agents must maintain a persistent state across sessions to honor user preferences and system policies. Yet the information they receive has different lifetimes: a system default should remain in force, whereas a user instruction may apply only to the current turn. When both are written into one compact memory, a temporary instruction can overwrite durable behavior and silently become a las...

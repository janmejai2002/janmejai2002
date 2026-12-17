<a href="https://janmejai.in">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Janmejai Singh Minhas. Applied AI, written while it is still wrong. Teardowns of how companies build and pay for AI, with the numbers." src="assets/hero-dark.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://janmejai.in"><b>janmejai.in</b></a> &nbsp;·&nbsp;
  <a href="https://janmejai.in/about/">About</a> &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/janmejai">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:janmejai2002@gmail.com">Email</a> &nbsp;·&nbsp;
  <a href="https://janmejai.in/rss.xml">RSS</a>
</p>

I build machine learning systems that have to survive contact with production, and I break other people's. Peer-reviewed medical imaging research. Adversarial red-teaming of frontier models on Gray Swan. Now an MBA at XLRI, which mostly means I read the 10-K before the press release.

What I write: **how real companies build and pay for AI, with the numbers.** No hype cycle, no vibes. If a vendor says "40% cheaper", I want the invoice.

<br>

<a href="https://github.com/janmejai2002/cordis">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/cordis-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/cordis-light.svg">
    <img alt="Cordis: your agent made the tests pass, Cordis checks how. Catches skipped tests, hollowed-out assertions and mocks on the function under test before they merge. pip install cordis-verify." src="assets/cordis-dark.svg" width="100%">
  </picture>
</a>

<p>
<a href="https://3harness.janmejai.in"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-3harness-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/card-3harness-light.svg"><img alt="3harness: Claude, Codex and Gemini as one coding team on a laptop." src="assets/card-3harness-dark.svg" width="49%"></picture></a>
<a href="https://janmejai.in/blog/how-this-blog-builds-itself/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-blog-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/card-blog-light.svg"><img alt="janmejai.in: a publication that runs itself." src="assets/card-blog-dark.svg" width="49%"></picture></a>
<a href="https://janmejai.in/tools/prompt-caching-calculator/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-caching-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/card-caching-light.svg"><img alt="Prompt caching calculator: the break-even call count for your workload." src="assets/card-caching-dark.svg" width="49%"></picture></a>
<a href="https://janmejai.in/tracker/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-tracker-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/card-tracker-light.svg"><img alt="AI claims tracker: public AI claims checked against the evidence." src="assets/card-tracker-dark.svg" width="49%"></picture></a>
</p>

### Start with these teardowns

- **[Uber's QueryGPT](https://janmejai.in/blog/uber-querygpt-text-to-sql-case-study/)**: routes each question to 7 vetted tables and 20 sample queries before writing a line of SQL. Query authoring drops from 10 minutes to 3.
- **[Pinterest's 4B student LLMs](https://janmejai.in/blog/pinterest-4b-journey-llm-gpu-cost-autopsy/)**: 775 requests a second on 100 L40S GPUs, and the 23% GPU cost surge that showed up in cost of revenue.
- **[Salesforce Agentforce](https://janmejai.in/blog/salesforce-agentforce-autopsy/)**: the $2 deflection trap, or how an AI support agent raises costs when deflection fails.
- **[Agents → skills](https://janmejai.in/blog/dont-build-agents-build-skills/)**: why Anthropic moved from custom agents to executable skill folders.

### Fresh off the blog

<!-- BLOG-POSTS:START -->
- **[Why 70% of Manufacturers Halt Scaling Working AI](https://janmejai.in/blog/why-70-percent-manufacturers-halt-scaling-working-ai/)**<br><sub>A 302-leader TCS and AMD study shows 86% of manufacturers lift margins with AI, yet 70% halt scaling because recurring and multi-site costs…</sub>
- **[RAG vs. Fine-Tuning: Knowledge Layer vs. Behavior](https://janmejai.in/blog/rag-vs-fine-tuning-knowledge-layer-vs-behavior/)**<br><sub>RAG injects current, citable facts at inference time; fine-tuning shapes behavior in weights. A 1M-token fine-tune is 10M times smaller…</sub>
- **[Why Frontier Coding Agents Break Written Skill Rules](https://janmejai.in/blog/why-frontier-coding-agents-break-written-skill-rules/)**<br><sub>Opus and Sonnet triggered 3,787 blocked tool calls in Hatamoto, while Superpowers cut Codex Sol from 65.5% to 54.8% and nearly tripled cost…</sub>
- **[How Wayfair Cut Multimodal Tag-Validation Costs by 94%](https://janmejai.in/blog/wayfair-multimodal-tag-validation-cost-autopsy/)**<br><sub>Wayfair's 1M-product AI tag pilot hit $400K. In-prompt batching and GPT-5-mini cut inference cost 94%, though recall fell 7 points.</sub>
- **[Anthropic on Decoupling Agent Brains, Hands, and Rust APIs](https://janmejai.in/blog/anthropic-managed-agents-brain-hands-rust-messages-api/)**<br><sub>Anthropic's Katelyn Lesse and Angela Jiang detail Managed Agents' brain-hands split, credential proxies, and a Rust API rewrite cutting CPU…</sub>
<!-- BLOG-POSTS:END -->

<sub>Refreshed daily from <a href="https://janmejai.in/rss.xml">the RSS feed</a>. Three beats: LLM cost and inference economics · agents, skills and MCP · AI company autopsies.</sub>

### Peer-reviewed

- [Fused framework for glaucoma diagnosis using OCT images](https://doi.org/10.1016/j.eswa.2022.117202), *Expert Systems with Applications* (Elsevier)
- [Denoising techniques for cephalometric X-ray images: a comprehensive review](https://doi.org/10.1007/s11042-023-17495-z), *Multimedia Tools and Applications* (Springer)

---

<p align="center">
  <sub>Mostly Python, TypeScript and Astro. Have numbers on an AI deployment, or a teardown you want to see?<br>
  <a href="mailto:janmejai2002@gmail.com">Email me</a> or find me on <a href="https://linkedin.com/in/janmejai">LinkedIn</a>.</sub>
</p>

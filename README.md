# rmkr-dev

Public GitHub profile for **[@rmkr-dev](https://github.com/rmkr-dev)**.


---

## Toolkit & site

- **[rmkr-dev.github.io](https://rmkr-dev.github.io)** — client-side utilities, AI Skillbook / Promptbook, and Focus Games
- **[Games Hub](https://rmkr-dev.github.io/games/)** — browser focus and puzzle games

---

## Public repositories

| Repo | Stack | Notes |
|------|-------|-------|
| [rmkr-dev.github.io](https://github.com/rmkr-dev/rmkr-dev.github.io) | HTML / CSS / JS | Static toolkit site |
| [ai-dev-guardrails](https://github.com/rmkr-dev/ai-dev-guardrails) | Python | AGENTS.md modules and DoD hygiene for Copilot / Claude / Codex |
| [agent-builder](https://github.com/rmkr-dev/agent-builder) | Python | Mother agent that emits reusable Copilot / Claude / Codex agents |
| [agentic-workflow-builder](https://github.com/rmkr-dev/agentic-workflow-builder) | Python | Compile agentic intent into executable workflows |
| [spring-boot-aks-blueprint](https://github.com/rmkr-dev/spring-boot-aks-blueprint) | Java 21 · Spring Boot 3.5 | Opinionated AKS service blueprint |
| [spring-security-jwt-starter](https://github.com/rmkr-dev/spring-security-jwt-starter) | Java · Spring Boot 4.1 · Spring Security | Drop-in Microsoft Entra ID starter (1.0 line): user and app-only JWTs, groups / app roles to `@Secured`, MVC and WebFlux, on-behalf-of calls |
| [rag-eval-gateway](https://github.com/rmkr-dev/rag-eval-gateway) | Java 21 · Spring Boot 4 | Provider-agnostic LLM gateway: OpenAI-compatible plus native Anthropic, Gemini and AWS Bedrock adapters, routing and fallback, streaming, built-in cost and latency reports, Entra ID auth, per-client budgets and rate limits, PII redaction, eval hooks that export llm-eval-harness fixtures, Kustomize for AKS |
| [gha-reusable-workflows](https://github.com/rmkr-dev/gha-reusable-workflows) | GitHub Actions | Reusable Java / Maven and Python CI workflows |
| [vuln-reachability-scorer](https://github.com/rmkr-dev/vuln-reachability-scorer) | Python | Topology-aware CVE prioritization CLI |
| [enterprise-github-template](https://github.com/rmkr-dev/enterprise-github-template) | Shell · Docs · CI | Production-ready GitHub repo template |
| [jwt-oauth-cli](https://github.com/rmkr-dev/jwt-oauth-cli) | Java · Picocli · Nimbus JOSE | Decode, verify, and sign JWTs; JWK / JWKS keygen; PKCE and OAuth 2.0 / OIDC flows locally |
| [data-transform-cli](https://github.com/rmkr-dev/data-transform-cli) | Python · Click · PyYAML | YAML ↔ JSON ↔ CSV ↔ NDJSON transforms, joins, and schema validation (v1.0) for shell pipelines |
| [llm-eval-harness](https://github.com/rmkr-dev/llm-eval-harness) | Python | Offline LLM eval harness (v1.0): golden fixtures, JSON / Markdown / JUnit reports |
| [sentinelmesh](https://github.com/rmkr-dev/sentinelmesh) | Go | Cloud-native observability, incident correlation, and AIOps mesh |
| [infraguard-SFT-dataset](https://github.com/rmkr-dev/infraguard-SFT-dataset) | Dataset · LLM | LoRA SFT dataset for Qwen |
| [java-spring-vuln-check](https://github.com/rmkr-dev/java-spring-vuln-check) | Java · Spring Boot | Intentionally vulnerable demo app |
| [nist-nvd-exporter](https://github.com/rmkr-dev/nist-nvd-exporter) | — | NIST NVD vulnerability list helper |
| [siebel-xml-comparator](https://github.com/rmkr-dev/siebel-xml-comparator) | Java | Compare Siebel XML sources |
| [multi-split-mapred-job](https://github.com/rmkr-dev/multi-split-mapred-job) | Java | Multi-action MapReduce / HBase job |
| [Parkinson-Prediction](https://github.com/rmkr-dev/Parkinson-Prediction) | Python | ML exploration repo |

Private repositories are omitted on purpose.

---

## Skills

<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=java,spring,python,go,azure,kubernetes,docker,githubactions,linux,postgres,git,bash,maven" alt="Skills" />
  </a>
</p>

Focus areas reflected in public work: Java / Spring on AKS, Spring Security with Microsoft Entra ID, Python CLIs and agent tooling, Go observability / AIOps, Azure / Kubernetes patterns, JWT / OAuth tooling, GitHub Actions, security and vuln prioritization, data transforms, LLM gateways with cost / latency tracking and PII redaction, and LLM-eval workflows.

---

## GitHub stats

Cards are generated from the GitHub API by [`scripts/generate-stats-svgs.py`](scripts/generate-stats-svgs.py) and cached on the [`output`](https://github.com/rmkr-dev/rmkr-dev/tree/output) branch — no third-party Vercel stats host.

<p align="center">
  <img height="160" src="https://cdn.jsdelivr.net/gh/rmkr-dev/rmkr-dev@output/github-stats.svg" alt="GitHub stats" />
  <img height="160" src="https://cdn.jsdelivr.net/gh/rmkr-dev/rmkr-dev@output/github-top-langs.svg" alt="Top languages" />
</p>

<p align="center">
  <img height="160" src="https://cdn.jsdelivr.net/gh/rmkr-dev/rmkr-dev@output/github-streak.svg" alt="GitHub streak" />
</p>

---

## Contribution snake

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rmkr-dev/rmkr-dev/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rmkr-dev/rmkr-dev/output/github-contribution-grid-snake.svg" />
    <img alt="github contribution grid snake animation" src="https://raw.githubusercontent.com/rmkr-dev/rmkr-dev/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

Generated by [Platane/snk](https://github.com/Platane/snk) via [`.github/workflows/snake.yml`](.github/workflows/snake.yml) onto the `output` branch on a daily schedule.

---

## Scripts

Helpers under [`scripts/`](scripts/):

| Script | Purpose |
|--------|---------|
| `list-public-repos.sh` | Print public repos for this account (JSON) |
| `check-readme-hygiene.sh` | Fail if README regains personal/contact patterns |
| `generate-stats-svgs.py` | Cache stats / langs / streak SVGs onto the `output` branch |

```bash
./scripts/list-public-repos.sh
./scripts/check-readme-hygiene.sh
```

---

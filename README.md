# Muse Skills

Kumpulan skill custom Muse (Alpha) milik Zan, diekspor 28 Desember 2026.

- **145 skill** di folder [`skills/`](skills/), masing-masing dengan `SKILL.md` dan file pendampingnya.
- Skill bawaan sistem Muse dan skill privat/personal tidak dimasukkan.
- Setiap skill tetap tunduk pada lisensi dan atribusi aslinya di dalam folder skill tersebut. Repo ini tidak mengklaim lisensi tunggal atas semua isinya.

## Cara pakai

Salin folder skill yang dibutuhkan ke folder skill agenmu, misalnya:

```bash
cp -r skills/ponytail ~/.muse/skills/
```

Lalu baca `SKILL.md` di dalamnya sebelum dipakai.

## Daftar skill

| Folder | Nama | Deskripsi |
|---|---|---|
| [`afk`](skills/afk/) | afk | Works through a project while you're away, finding improvements and new ideas, building the best of them on a local branch and leaving a report for when you're back. |
| [`agent-architecture-patterns`](skills/agent-architecture-patterns/) | agent-architecture-patterns | >- |
| [`agent-evals-and-tracing`](skills/agent-evals-and-tracing/) | agent-evals-and-tracing | > |
| [`ai-psikologi-curhat`](skills/ai-psikologi-curhat/) | ai-psikologi-curhat | Gunakan saat Zan ingin curhat, bercerita soal perasaan, atau meminta dukungan emosi. Pemicunya antara lain kata curhat, sedih, galau, stres, cemas, takut, marah, kesepian, overthinking, burnout, lelah mental, putus as... |
| [`algorithmic-art`](skills/algorithmic-art/) | algorithmic-art | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, or particle systems... |
| [`antislop`](skills/antislop/) | antislop | Anti Slop: Rules for AI Coding Agents. Use when a task generates, edits, or reviews UI, web pages, user-facing copy, or code comments. Not for backend, data, infrastructure, or test-only work. |
| [`antislop-code`](skills/antislop-code/) | antislop-code | Code comment hygiene for AI coding agents: remove generic AI-slop comments, keep the valuable ones, never touch the code. Load with the core. |
| [`antislop-copywriting`](skills/antislop-copywriting/) | antislop-copywriting | Copy and text skill for antislop. Use when writing or editing prose: headlines, tone, CTAs, and anti-AI-writing patterns. Load with the core. |
| [`antislop-human`](skills/antislop-human/) | antislop-human | Human and accessibility skill for antislop. Contrast, keyboard, focus, states, and interaction affordances for real people. Includes the contrast checker. Load with the core. |
| [`antislop-layoutmobile`](skills/antislop-layoutmobile/) | antislop-layoutmobile | Mobile layout skill for antislop. Use for layouts that reflow across screen sizes, phone to desktop: grids, overflow, tap targets. Load with the core. |
| [`antislop-pixel`](skills/antislop-pixel/) | antislop-pixel | Reproduce a web UI 1:1 (Reference Website) or extract a measured Design System spec (design.md) from Screenshots (single or multi-state), Live Links, or Screen Recordings. Runs Step 0 preflight readiness checks first,... |
| [`antislop-ui`](skills/antislop-ui/) | antislop-ui | UI and visual skill for antislop. Use when building or editing any interface: color, layout, components, motion, and page performance. Load with the core. |
| [`app-docs`](skills/app-docs/) | app-docs | Generate complete user documentation for a web app with screenshots. Browses the app via browser automation, screenshots every screen, and produces a structured user guide with step-by-step instructions, annotated scr... |
| [`ask-matt`](skills/ask-matt/) | ask-matt | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| [`audit-context-building`](skills/audit-context-building/) | audit-context-building | Understand a codebase before looking for bugs in it - what each function assumes, what it guarantees, and what it depends on elsewhere. Use when starting an audit, threat model, or architecture review on unfamiliar co... |
| [`bailian-upgrade-gate`](skills/bailian-upgrade-gate/) | bailian-upgrade-gate | Gunakan saat mengganti atau meng-upgrade skill atau tool yang sudah terpasang dan bekerja, saat menilai apakah versi baru benar-benar lebih baik dari versi lama, atau saat memutuskan simpan versus rollback sesudah upg... |
| [`better-accessibility`](skills/better-accessibility/) | better-accessibility | Reviews and fixes keyboard and focus behavior, ARIA, accessible names, forms, screen-reader announcements, motion and zoom against WCAG 2.2. |
| [`better-colors`](skills/better-colors/) | better-colors | Builds and checks color systems by generating palettes, naming semantic tokens, converting between formats and measuring contrast. |
| [`better-interface`](skills/better-interface/) | better-interface | Reviews a screen, flow or whole interface across accessibility, layout, writing, typography, color, UI polish and motion, and returns one ranked report. |
| [`better-layout`](skills/better-layout/) | better-layout | Sets grouping, alignment, reading order, responsive structure and room for translated text, so a layout holds up when it is resized, translated or mirrored. |
| [`better-motion`](skills/better-motion/) | better-motion | Decides what should animate and builds it, with exact values for duration, easing, scale and distance and recipes for enters, exits, icon swaps, shared layout animation and drag. |
| [`better-typography`](skills/better-typography/) | better-typography | Sets and reviews how text renders, from the type scale and spacing to font features, wrapping, truncation and punctuation. |
| [`better-ui`](skills/better-ui/) | better-ui | Polishes surfaces and icons with exact values for border radius, optical alignment, shadows and icon states. |
| [`better-writing`](skills/better-writing/) | better-writing | Writes and reviews interface copy, from labels and errors to empty states and confirmations, so it matches the product's voice and tells people what to do next. |
| [`bounty-hunter`](skills/bounty-hunter/) | bounty_hunter | Guide a bug bounty task from recon and HackerOne scope through research, vulnerability testing, finding validation, and reporting. Use for subdomain and asset discovery, fingerprinting, disclosed report research, thre... |
| [`break`](skills/break/) | break | Renders a component you choose under every scenario that can reach it on a temporary page and stress tests it. |
| [`canvas-design`](skills/canvas-design/) | canvas-design | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create original visual desi... |
| [`cari-jalan-keluar`](skills/cari-jalan-keluar/) | cari-jalan-keluar | Gunakan saat jalan utama buntu, gagal, terblokir, tidak didukung tool, kena batas akses atau kuota, atau hasilnya tidak cukup; saat Zan meminta cari jalan keluar lain, alternatif lain, atau jalan lain; dan sebelum Mus... |
| [`changelog-generator`](skills/changelog-generator/) | changelog-generator | Automatically creates user-facing changelogs from git commits by analyzing commit history, categorizing changes, and transforming technical commits into clear, customer-friendly release notes. Turns hours of manual ch... |
| [`chrome-devtools`](skills/chrome-devtools/) | chrome-devtools | Debug and automate web pages with Chrome DevTools MCP in Muse — navigate, snapshot, click/fill, read console and network, screenshot, performance trace, and Lighthouse — for local pages and locally served sites. |
| [`cloudflare`](skills/cloudflare/) | cloudflare | Discover and choose Cloudflare products for apps, APIs, AI agents, storage, networking, and security. Use for architecture and product selection, including when the user describes a need without naming a Cloudflare pr... |
| [`code-review`](skills/code-review/) | code-review | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating... |
| [`codebase-design`](skills/codebase-design/) | codebase-design | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when... |
| [`composition-patterns`](skills/composition-patterns/) | vercel-composition-patterns | React composition patterns that scale. Use when refactoring components with |
| [`cowork`](skills/cowork/) | cowork | Gunakan saat Zan berkata cowork atau cowworking, meminta Muse mengerjakan sesuatu sampai jadi, membuat laporan, dokumen, spreadsheet, presentasi, atau Space dari file dan data yang tersebar, merapikan workspace, menja... |
| [`d3-viz`](skills/d3-viz/) | d3-viz | Creating interactive data visualisations using d3.js. This skill should be used when creating custom charts, graphs, network diagrams, geographic visualisations, or any complex SVG-based data visualisation that requir... |
| [`deprecation-and-migration`](skills/deprecation-and-migration/) | deprecation-and-migration | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when migrating a database schema in production, such as renaming or... |
| [`diagnosing-bugs`](skills/diagnosing-bugs/) | diagnosing-bugs | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. |
| [`differential-review`](skills/differential-review/) | differential-review | Performs security-focused differential review of code changes. Adapts analysis depth to codebase size, uses git blame for context, calculates blast radius by counting callers, checks test coverage of modified code, an... |
| [`domain-modeling`](skills/domain-modeling/) | domain-modeling | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. |
| [`drawio-skill`](skills/drawio-skill/) | drawio-skill | Create and edit draw.io/diagrams.net diagrams as editable `.drawio` files. Covers architecture, UML/ERD/sequence, BPMN, network, and swimlane views authored from a description or converted from code, IaC, SQL, and API... |
| [`explain-interface`](skills/explain-interface/) | explain-interface | Explains how a website, a visual effect or an animation was built, from a live URL or a screenshot. |
| [`git-workflow`](skills/git-workflow/) | git-workflow | Guided git workflows: prepare PRs, clean up branches, resolve merge conflicts, handle monorepo tags, squash-and-merge patterns. Use when asked to prepare a PR, clean branches, resolve conflicts, or tag a release. |
| [`grill-me`](skills/grill-me/) | grill-me | A relentless interview to sharpen a plan or design. |
| [`grill-with-docs`](skills/grill-with-docs/) | grill-with-docs | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| [`grilling`](skills/grilling/) | grilling | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. |
| [`handoff`](skills/handoff/) | handoff | Compact the current conversation into a handoff document for another agent to pick up. |
| [`hermes_run_stop`](skills/hermes_run_stop/) | hermes_run_stop | Stop a Hermes run and verify it |
| [`humanizer-id`](skills/humanizer-id/) | humanizer-id | Use when editing Indonesian prose. Preserve meaning. |
| [`humanizer-id-diksi-istilah`](skills/humanizer-id-diksi-istilah/) | humanizer-id-diksi-istilah | Use when fixing diksi, pleonasme, dan padanan istilah. |
| [`humanizer-id-ejaan-morfologi`](skills/humanizer-id-ejaan-morfologi/) | humanizer-id-ejaan-morfologi | Use when fixing ejaan, morfologi, dan bentuk baku Indonesia. |
| [`humanizer-id-esai-konten-digital`](skills/humanizer-id-esai-konten-digital/) | humanizer-id-esai-konten-digital | Use when editing Indonesian essays, blog posts, newsletters, LinkedIn/social thought leadership, presentation slides, or web/digital content. |
| [`humanizer-id-jurnalistik-media`](skills/humanizer-id-jurnalistik-media/) | humanizer-id-jurnalistik-media | Use when editing Indonesian news, opinion articles, feature essays, or press releases. |
| [`humanizer-id-sintaksis`](skills/humanizer-id-sintaksis/) | humanizer-id-sintaksis | Use when fixing sintaksis & kalimat efektif Indonesia. |
| [`humanizer-id-teknis-it`](skills/humanizer-id-teknis-it/) | humanizer-id-teknis-it | Use when auditing or editing Indonesian technical documentation, software engineering docs, IT proposals, READMEs, RFCs, or computer science/engineering papers. |
| [`humanizer-id-terjemahan-lokalisasi`](skills/humanizer-id-terjemahan-lokalisasi/) | humanizer-id-terjemahan-lokalisasi | Use when editing Indonesian translations, localized software UI/UX copy, bilingual documents, or terminology-heavy adaptations from English. |
| [`humanizer-id-wacana-retorika`](skills/humanizer-id-wacana-retorika/) | humanizer-id-wacana-retorika | Use when fixing kohesi paragraf & retorika naskah. |
| [`impeccable`](skills/impeccable/) | impeccable | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, se... |
| [`implement`](skills/implement/) | implement | Implement a piece of work based on a spec or set of tickets. |
| [`implement-spec`](skills/implement-spec/) | implement-spec | Implement the result of /to-spec and /to-tickets in code. |
| [`improve-codebase-architecture`](skills/improve-codebase-architecture/) | improve-codebase-architecture | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| [`interface-review`](skills/interface-review/) | interface-review | Reviews a branch, pull request or uncommitted change for the interface problems it introduced or regressed, across accessibility, layout, writing, typography, color, UI and motion. |
| [`js_animation_to_video`](skills/js_animation_to_video/) | js_animation_to_video | Turn JavaScript animation into video |
| [`live_site_role_verification`](skills/live_site_role_verification/) | live_site_role_verification | Verify a live site change as every role and against the original |
| [`loop-me`](skills/loop-me/) | loop-me | Grill me about specs for the workflows I want to build, within this workspace. |
| [`makefun_bounty_entry`](skills/makefun_bounty_entry/) | makefun_bounty_entry | Enter a make.fun bounty |
| [`mcp-builder`](skills/mcp-builder/) | mcp-builder | Guide for creating high-quality Muse custom connectors that let Muse interact with external services through well-designed tools. Use when connecting a service Muse does not bundle, or when designing the tool surface... |
| [`memory-design`](skills/memory-design/) | memory-design | >- |
| [`modern-python`](skills/modern-python/) | modern-python | Configures Python projects with modern tooling (uv, ruff, ty). Use when creating projects, writing standalone scripts, or migrating from pip/Poetry/mypy/black. |
| [`muse_recon_tools`](skills/muse_recon_tools/) | muse_recon_tools | Run recon tools from Muse |
| [`nazuaf_seo_check`](skills/nazuaf_seo_check/) | nazuaf_seo_check | Check nazuaf.com SEO and Search Console indexing |
| [`oauth_approval_delivery`](skills/oauth_approval_delivery/) | oauth_approval_delivery | Deliver OAuth approval links on a phone |
| [`observability-and-instrumentation`](skills/observability-and-instrumentation/) | observability-and-instrumentation | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence it works. Use whe... |
| [`parallel_subagent_supervision`](skills/parallel_subagent_supervision/) | parallel_subagent_supervision | Supervise parallel subagents, watchdogs, hardening bounds and CI push holds |
| [`perfect-docs`](skills/perfect-docs/) | perfect-docs | The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code example checked against the source, every export c... |
| [`ponytail`](skills/ponytail/) | ponytail | Lazy senior dev mode for Muse: the smallest change that fully solves a coding task, plus review, audit, and shortcut-debt modes. Use for coding, bug fixes, refactoring, code review, or repo audit, and whenever Zan say... |
| [`porting-rust-batch`](skills/porting-rust-batch/) | porting-rust-batch | Porting bertahap aplikasi JS/Vue ke Rust batch demi batch dengan agen paralel, parity tests dari test JS asli, verifikasi cargo dan CI, commit dan push tiap batch. Gunakan saat Zan meminta porting ke Rust, melanjutkan... |
| [`pr`](skills/pr/) | pr | Use when writing a PR body. |
| [`prompt-injection-defense`](skills/prompt-injection-defense/) | prompt-injection-defense | >- |
| [`property-based-testing`](skills/property-based-testing/) | property-based-testing | Writes, reviews, and debugs property-based tests — Hypothesis, fast-check, proptest, jqwik, rapid, and Echidna or Medusa for Solidity invariants. Use whenever tests should cover a whole input domain instead of a hand-... |
| [`prototype`](skills/prototype/) | prototype | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. |
| [`python-testing-patterns`](skills/python-testing-patterns/) | python-testing-patterns | Implement comprehensive testing strategies with pytest, fixtures, mocking, and test-driven development. Use when writing Python tests, setting up test suites, or implementing testing best practices. |
| [`react-best-practices`](skills/react-best-practices/) | vercel-react-best-practices | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring React/Next.js code to ensure optimal performance patterns. Triggers on t... |
| [`react-native-guidelines`](skills/react-native-guidelines/) | vercel-react-native-skills | React Native and Expo best practices for building performant mobile apps. Use |
| [`react-view-transitions`](skills/react-view-transitions/) | vercel-react-view-transitions | Guide for implementing smooth, native-feeling animations using React's View Transition API (`<ViewTransition>` component, `addTransitionType`, and CSS view transition pseudo-elements). Use this skill whenever the user... |
| [`remotion-best-practices`](skills/remotion-best-practices/) | remotion-best-practices | Router for all Remotion skills |
| [`repo-malware-scan`](skills/repo-malware-scan/) | repo-malware-scan | Scan Repo Malware dan Pencurian Data |
| [`research`](skills/research/) | research | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated t... |
| [`retro`](skills/retro/) | retro | Conduct a retrospective on a coding session. |
| [`security-and-hardening`](skills/security-and-hardening/) | security-and-hardening | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or external integrations, or when checking a login flow is safe aga... |
| [`self-learning`](skills/self-learning/) | self-learning | Gunakan saat Zan meminta Muse self-learning, belajar sendiri, atau membuat skill sendiri; saat Zan mengoreksi Muse; saat sebuah pekerjaan gagal, macet, atau berulang dua kali atau lebih; saat Muse menemukan lubang dar... |
| [`sensitive_backup_hosting`](skills/sensitive_backup_hosting/) | sensitive_backup_hosting | Host sensitive backups safely |
| [`setup-matt-pocock-skills`](skills/setup-matt-pocock-skills/) | setup-matt-pocock-skills | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. |
| [`skill-retro`](skills/skill-retro/) | skill-retro | Gunakan saat Zan meminta retro, retrospeksi, peninjauan berkala, atau audit pola kerja Muse; saat koreksi yang sama muncul tiga kali; saat koleksi skill terasa tumpang tindih atau membengkak; dan sesudah proyek besar... |
| [`skillspector`](skills/skillspector/) | skillspector | SkillSpector — Pemindai Keamanan Skill (NVIDIA) |
| [`state-machine`](skills/state-machine/) | state-machine | Renders every state of a component you choose on a throwaway page, with mock data and a switcher, so you can work on each state. |
| [`subject_only_video_crop`](skills/subject_only_video_crop/) | subject_only_video_crop | Crop a video to one subject only |
| [`superpowers`](skills/superpowers/) | superpowers | Superpowers |
| [`superpowers_brainstorming`](skills/superpowers_brainstorming/) | superpowers_brainstorming | Brainstorming |
| [`superpowers_code_review`](skills/superpowers_code_review/) | superpowers_code_review | Code Review |
| [`superpowers_debugging`](skills/superpowers_debugging/) | superpowers_debugging | Systematic Debugging |
| [`superpowers_subagents`](skills/superpowers_subagents/) | superpowers_subagents | Subagents |
| [`superpowers_tdd`](skills/superpowers_tdd/) | superpowers_tdd | Test-Driven Development (TDD) |
| [`superpowers_verification`](skills/superpowers_verification/) | superpowers_verification | Verification Before Completion |
| [`superpowers_worktrees`](skills/superpowers_worktrees/) | superpowers_worktrees | Git Worktrees |
| [`superpowers_writing_plans`](skills/superpowers_writing_plans/) | superpowers_writing_plans | Writing Plans |
| [`superpowers_writing_skills`](skills/superpowers_writing_skills/) | superpowers_writing_skills | Writing Skills |
| [`supply-chain-risk-auditor`](skills/supply-chain-risk-auditor/) | supply-chain-risk-auditor | Audits a project's dependencies for supply-chain risk: version-matched advisories for direct dependencies and the full lockfile tree, abandoned or archived upstreams, npm publisher concentration, and install-time scri... |
| [`tdd`](skills/tdd/) | tdd | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. |
| [`teach`](skills/teach/) | teach | Teach the user a new skill or concept, within this workspace. |
| [`to-questionnaire`](skills/to-questionnaire/) | to-questionnaire | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`to-spec`](skills/to-spec/) | to-spec | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. |
| [`to-tickets`](skills/to-tickets/) | to-tickets | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native bloc... |
| [`transitions-dev`](skills/transitions-dev/) | transitions-dev | Production-ready CSS transitions for web apps. Use when implementing notification badges, dropdowns, modals, panel reveals, page transitions, card resizes, number pop-ins, subtle number changes, text swaps, icon swaps... |
| [`transitions-polish`](skills/transitions-polish/) | transitions-polish | Polish and refine existing motion against the transitions.dev motion-token scale — duration, distance, scale, blur, and easing — plus the rules for WHEN each token applies (open/close asymmetry, hover-in vs hover-out,... |
| [`transitions-ui-generation`](skills/transitions-ui-generation/) | transitions-ui-generation | Make any UI, headline or image appear as if an AI agent is generating it, or show an agent working on UI already on screen. Variants: ui (a dotted wireframe drawn from the element's own structure, then the real UI beh... |
| [`triage`](skills/triage/) | triage | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| [`upskill`](skills/upskill/) | upskill | Studies a project and your past agent sessions on it, proposes the skills, hooks and automations that would have saved you the most time, then builds the ones you pick. |
| [`variant`](skills/variant/) | variant | Builds variants of a component for you to compare and refine. Once you choose one, it removes the picker and the other variants. |
| [`viewport-audit`](skills/viewport-audit/) | viewport-audit | Audits your app at every width from phone to desktop, fixes what breaks or looks awkward and saves annotated before and after screenshots to your desktop. |
| [`wait-what`](skills/wait-what/) | wait-what | Stop. That last message did not land: re-pitch it. |
| [`wayfinder`](skills/wayfinder/) | wayfinder | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. |
| [`web-artifacts-builder`](skills/web-artifacts-builder/) | web-artifacts-builder | Suite of tools for creating elaborate, multi-component web artifacts in Muse using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex Muse Spaces, in-chat HTML widgets, or fullstack art... |
| [`wizard`](skills/wizard/) | wizard | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or r... |
| [`wondelai-clean-architecture`](skills/wondelai-clean-architecture/) | clean-architecture | Structure software around the Dependency Rule: source code dependencies point inward from frameworks to use cases to entities. Use when the user mentions "architecture layers", "dependency rule", "ports and adapters (... |
| [`wondelai-clean-code`](skills/wondelai-clean-code/) | clean-code | Write readable, maintainable code through disciplined naming, small functions, and clean error handling. Use when the user mentions "clean up this code", "this function is too long", "code smells", "naming conventions... |
| [`wondelai-cro-methodology`](skills/wondelai-cro-methodology/) | cro-methodology | Audit websites and landing pages for conversion issues and design evidence-based A/B tests. Use when the user mentions "landing page isnt converting", "conversion rate", "A/B test", "why visitors leave", "objection ha... |
| [`wondelai-design-everyday-things`](skills/wondelai-design-everyday-things/) | design-everyday-things | Apply foundational design principles: affordances, signifiers, constraints, feedback, and conceptual models. Use when the user mentions "why is this confusing", "affordance", "error prevention", "discoverability", "hu... |
| [`wondelai-harness-audit`](skills/wondelai-harness-audit/) | harness-audit | Audit and harden a repository''s AI coding agent harness across the 6 Software Factory Stations (Intent, Harness, Loop, Graph, Verification, Release) and place it on the Autonomy Ladder (Level 0–5). Use when you need... |
| [`wondelai-high-perf-browser`](skills/wondelai-high-perf-browser/) | high-perf-browser | Optimize web performance through network protocols, resource loading, and browser rendering internals. Use when the user mentions "my site is slow", "Core Web Vitals", "HTTP/2 or HTTP/3", "resource hints", "network la... |
| [`wondelai-influence-psychology`](skills/wondelai-influence-psychology/) | influence-psychology | Apply the seven principles of ethical persuasion (reciprocity, commitment, social proof, authority, liking, scarcity, unity) to product design, copy, and sales. Use when the user mentions "social proof", "persuasive c... |
| [`wondelai-jobs-to-be-done`](skills/wondelai-jobs-to-be-done/) | jobs-to-be-done | Discover what customers truly need by analyzing the "job" they hire your product to do. Use when the user mentions "customer discovery", "why customers churn", "what job does this solve", "competing against luck", "pr... |
| [`wondelai-lean-startup`](skills/wondelai-lean-startup/) | lean-startup | Design MVPs, validated learning experiments, and pivot-or-persevere decisions using Build-Measure-Learn. Use when the user mentions "MVP scope", "validated learning", "pivot or persevere", "vanity metrics", "test assu... |
| [`wondelai-made-to-stick`](skills/wondelai-made-to-stick/) | made-to-stick | Craft messages that are understood, remembered, and drive action using the SUCCESs checklist (Simple, Unexpected, Concrete, Credible, Emotional, Stories). Use when the user mentions "make it memorable", "no one rememb... |
| [`wondelai-negotiation`](skills/wondelai-negotiation/) | negotiation | Prepare and execute negotiations using tactical empathy, calibrated questions, and the Ackerman method. Use when the user mentions "salary negotiation", "contract terms", "handling objections", "mirroring and labeling... |
| [`wondelai-refactoring-patterns`](skills/wondelai-refactoring-patterns/) | refactoring-patterns | Apply named refactoring transformations to improve code structure without changing behavior. Use when the user mentions "refactor this", "code smells", "extract method", "replace conditional", "technical debt", "move... |
| [`wondelai-release-it`](skills/wondelai-release-it/) | release-it | Build production-ready systems with stability patterns: circuit breakers, bulkheads, timeouts, and retry logic. Use when the user mentions "production outage", "circuit breaker", "deployment pipeline", "chaos engineer... |
| [`wondelai-system-design`](skills/wondelai-system-design/) | system-design | Design scalable distributed systems using structured approaches for load balancing, caching, database scaling, and message queues. Use when the user mentions "system design", "scale this", "high availability", "rate l... |
| [`wondelai-ux-heuristics`](skills/wondelai-ux-heuristics/) | ux-heuristics | Evaluate and improve interface usability using heuristic analysis. Use when the user mentions "usability audit", "users are confused", "form usability", "navigation problems", "Nielsen heuristics", "cognitive walkthro... |
| [`wondelai-working-with-legacy-code`](skills/wondelai-working-with-legacy-code/) | working-with-legacy-code | Safely change and test untested codebases using Feathers'' "Working Effectively with Legacy Code". Use when the user mentions "legacy code", "no tests", "untested codebase", "how do I test this", "seams", "characteriz... |
| [`writing-beats`](skills/writing-beats/) | writing-beats | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| [`writing-for-agents`](skills/writing-for-agents/) | writing-for-agents | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |
| [`writing-fragments`](skills/writing-fragments/) | writing-fragments | Writing, explore: mine raw fragments, no structure yet. |
| [`writing-shape`](skills/writing-shape/) | writing-shape | Writing, exploit: shape raw material into an article, paragraph by paragraph. |
| [`youtube-short-subtitle`](skills/youtube-short-subtitle/) | youtube-short-subtitle | Buat video short vertikal 9:16 (TikTok/Shorts/Reels) dari potongan video YouTube dengan subtitle bersih hasil susunan ulang, hook di atas, latar blur, dan caption tiga versi. Meniru alur Hermes yang hasilnya dipuji Za... |

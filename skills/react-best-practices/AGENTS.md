# React Best Practices

**Version 1.0.0, Vercel Engineering, January 2026.** For agents and LLMs maintaining, generating, or refactoring React and Next.js code; optimized for automation and consistency.

70 rules in 8 categories, ordered by impact from critical to incremental; apply in category order. Per-rule impact can outrank its category (3.1 critical; 5.4, 6.2, 6.8, 6.10 high).

This file is the index: each rule in one line. Full explanation, incorrect/correct code, metrics, and caveats are in its `rules/` file, listed in Detail Files in rule order; open it with `muse.read` before applying a rule you are unsure about.

With React Compiler enabled, manual `memo()`/`useMemo()` (5.6, 5.9) and static-JSX hoisting (6.3) are generally unnecessary. Functional `setState` (5.11) still applies for correctness.

## 1. Eliminating Waterfalls — CRITICAL

Waterfalls are the #1 performance killer: each sequential `await` adds full network latency.

- **1.1 Check cheap conditions before async flags (HIGH).** Evaluate a cheap sync guard before awaiting the flag it is combined with; keep order only if the guard is expensive, flag-dependent, or side-effect order matters.
- **1.2 Defer await until needed (HIGH).** Move each `await` into the branch that actually uses it, including after early returns such as not-found checks.
- **1.3 Dependency-based parallelization (CRITICAL, 2-10×).** Use `better-all` so each task starts as early as possible, or chain promises manually with `Promise.all`.
- **1.4 Prevent waterfall chains in API routes (CRITICAL, 2-10×).** Start independent operations immediately, await late, even when a later fetch needs an earlier result.
- **1.5 `Promise.all()` for independent operations (CRITICAL, 2-10×).** No interdependencies means concurrent execution: one round trip instead of three sequential ones.
- **1.6 Strategic Suspense boundaries (HIGH).** Show wrapper UI immediately, stream data behind `<Suspense>`, share one promise with `use()` where useful. Not for layout-critical, SEO above-the-fold, or tiny fast queries, or where layout shift matters most.

## 2. Bundle Size Optimization — CRITICAL

Reducing initial bundle size improves Time to Interactive and Largest Contentful Paint.

- **2.1 Avoid barrel file imports (CRITICAL, 200-800ms import cost, slow builds).** Barrels can re-export up to 10,000 modules and tree-shaking does not help for external libraries. Next.js 13.5+: keep standard imports, `optimizePackageImports` rewrites them; elsewhere import directly, after verifying deep paths ship types (`lucide-react` deep imports are implicit `any`). Reported gains: 15-70% faster dev boot, 28% faster builds, 40% faster cold starts, faster HMR. Commonly affected: `lucide-react`, `@mui/material`, `@mui/icons-material`, `@tabler/icons-react`, `react-icons`, `@headlessui/react`, `@radix-ui/react-*`, `lodash`, `ramda`, `date-fns`, `rxjs`, `react-use`.
- **2.2 Conditional module loading (HIGH).** Load large data or modules only when the feature activates, guarded by `typeof window !== 'undefined'` so they stay out of the SSR bundle.
- **2.3 Defer non-critical third-party libraries (MEDIUM).** Analytics, logging, and error tracking load after hydration via `next/dynamic` with `ssr: false`; they do not block interaction.
- **2.4 Dynamic imports for heavy components (CRITICAL for TTI/LCP).** Lazy-load large components not needed on initial render with `next/dynamic`, for example a Monaco editor of roughly 300KB.
- **2.5 Prefer statically analyzable paths (HIGH).** Explicit maps of literal `import()` thunks and literal file paths. Hidden paths force broad bundles and widen Next.js output file tracing.
- **2.6 Preload based on user intent (MEDIUM).** Preload heavy bundles on hover/focus or when a feature flag enables them, with the `typeof window` guard, to cut perceived latency.

## 3. Server-Side Performance — HIGH

Eliminates server-side waterfalls and reduces response times.

- **3.1 Authenticate Server Actions like API routes (CRITICAL, security).** A `"use server"` function is a public endpoint: verify auth and authorization and validate input inside each action, not only in middleware or layouts.
- **3.2 Avoid duplicate serialization in RSC props (LOW; HIGH for primitive arrays).** Serialization deduplicates by reference, not value, so derived arrays/objects re-serialize. Send the original once, transform on the client, unless that is expensive or the original is unneeded there.
- **3.3 Avoid shared module state for request data (HIGH).** Module scope is process-wide; concurrent renders can race and leak one user's data into another's response. Keep request data in the render tree. Exceptions: immutable config, correctly keyed shared caches, non-request singletons.
- **3.4 Cross-request LRU caching (HIGH).** `React.cache()` is per-request; use a bounded, TTL'd LRU for data reused across requests, especially under Fluid Compute. Traditional serverless may need Redis instead.
- **3.5 Hoist static I/O to module level (HIGH).** Load fonts, logos, config, and templates once at module init. Not for per-request/user, runtime-changing, very large, or sensitive assets.
- **3.6 Minimize serialization at RSC boundaries (HIGH).** Props crossing to the client are serialized into HTML/RSC payloads; pass only fields the client uses.
- **3.7 Parallel data fetching with component composition (CRITICAL).** Sibling components fetching their own data run simultaneously; awaiting in the parent serializes them. The `children` variant also works.
- **3.8 Parallel nested data fetching (CRITICAL).** Chain each item's dependent fetch inside its own promise so one slow item does not block the rest.
- **3.9 Per-request deduplication with `React.cache()` (MEDIUM).** Deduplicate auth, DB, computation, and file work per request. Arguments compare by `Object.is`, so inline objects always miss. Next.js memoizes `fetch` itself; this is for non-`fetch` work.
- **3.10 Use `after()` for non-blocking operations (MEDIUM).** Logging, analytics, notifications, invalidation, and cleanup run after the response; `after()` fires even on failure or redirect, in Server Actions, Route Handlers, and Server Components.

## 4. Client-Side Data Fetching — MEDIUM-HIGH

Deduplication and efficient fetching cut redundant requests.

- **4.1 Deduplicate global event listeners (LOW).** One shared listener for N instances via `useSWRSubscription()` and a module-level callback map.
- **4.2 Use passive event listeners for scrolling (MEDIUM).** `{ passive: true }` on touch/wheel listeners that never `preventDefault()`; omit for custom swipe or zoom.
- **4.3 Use SWR for automatic deduplication (MEDIUM-HIGH).** SWR deduplicates, caches, and revalidates across instances; use its immutable variant for static data and `useSWRMutation` for mutations.
- **4.4 Version and minimize localStorage data (MEDIUM).** Version-prefix keys, store only needed fields, migrate old versions, always try-catch (incognito, quota, disabled). Never store tokens, PII, or internal flags.

## 5. Re-render Optimization — MEDIUM

Fewer re-renders, less wasted computation, better responsiveness.

- **5.1 Calculate derived state during rendering (MEDIUM).** Derive from props/state in render; do not store and sync via effect, or set state in effects for prop changes. Use derived values or keyed resets.
- **5.2 Defer state reads to the usage point (MEDIUM).** Do not subscribe to dynamic state such as `searchParams` or `localStorage` when it is only read inside callbacks; read it on demand there.
- **5.3 Do not wrap a simple primitive expression in `useMemo` (LOW-MEDIUM).** The hook and dependency comparison cost more than a few operators returning a primitive.
- **5.4 Don't define components inside components (HIGH).** An inner component is a new type each render, so React remounts it, destroying state and DOM. Pass props instead of closing over parent variables. Symptoms: inputs lose focus per keystroke, animations restart, effects re-run, scroll resets.
- **5.5 Extract default non-primitive parameter values to constants (MEDIUM).** A default array/object/function is a new instance each render and breaks `memo()`; hoist it to a constant such as `NOOP`.
- **5.6 Extract to memoized components (MEDIUM).** Move expensive work into a memoized child so the parent can return early, for example a loading skeleton, before computing it.
- **5.7 Narrow effect dependencies (LOW).** Depend on primitives (`user.id`), not whole objects, and compute derived booleans outside the effect so it runs on the boolean transition, not every width change.
- **5.8 Put interaction logic in event handlers (MEDIUM).** A side effect triggered by submit, click, or drag belongs in that handler, not modeled as state plus effect, which re-runs on unrelated changes and can duplicate the action.
- **5.9 Split combined hook computations (MEDIUM).** Independent tasks with different dependencies get separate `useMemo`/`useEffect` hooks, so changing one dependency does not recompute or re-run the others.
- **5.10 Subscribe to derived state (MEDIUM).** Subscribe to a derived boolean, such as a media query, instead of a continuous value such as window width, so re-renders happen on transitions only.
- **5.11 Use functional `setState` updates (MEDIUM).** Use `setItems(curr => ...)` when next state depends on current: stable callbacks, no stale closures. Direct updates suit static or prop-derived values.
- **5.12 Use lazy state initialization (MEDIUM).** Function form for expensive initial values so they compute once. Unnecessary for primitives or cheap literals.
- **5.13 Use transitions for non-urgent updates (MEDIUM).** Wrap frequent non-urgent updates, such as scroll position, in `startTransition` to keep the UI responsive.
- **5.14 Use `useDeferredValue` for expensive derived renders (MEDIUM).** Defer the query behind input, memoize the expensive work on the deferred value, optionally dim stale results.
- **5.15 Use `useRef` for transient values (MEDIUM).** Frequent values that should not re-render belong in a ref; keep state for UI.

## 6. Rendering Performance — MEDIUM

Optimizing rendering reduces the work the browser has to do.

- **6.1 Animate the SVG wrapper, not the SVG element (LOW).** Browsers may not GPU-accelerate SVG animation; animate a wrapping `<div>` instead.
- **6.2 CSS `content-visibility` for long lists (HIGH).** `content-visibility: auto` with `contain-intrinsic-size` defers off-screen layout and paint; for 1,000 messages the browser skips roughly 990 items, about 10× faster initial render.
- **6.3 Hoist static JSX elements (LOW).** Extract static JSX, especially large SVG nodes, outside components so it is not recreated every render.
- **6.4 Optimize SVG precision (LOW).** Reduce coordinate precision to about one decimal place, adjusted for viewBox size; automate with `npx svgo --precision=1 --multipass`.
- **6.5 Prevent hydration mismatch without flickering (MEDIUM).** For theme/preferences/auth from client storage, a synchronous inline script sets the DOM before hydration: no SSR breakage, no flash.
- **6.6 Suppress expected hydration mismatches (LOW-MEDIUM).** Only for intentionally different server/client values (IDs, dates, locale); never to hide bugs.
- **6.7 Use the `Activity` component for show/hide (MEDIUM).** `<Activity mode="visible|hidden">` preserves state and DOM for expensive components that toggle visibility often.
- **6.8 Use `defer` or `async` on script tags (HIGH).** Plain scripts block parsing. `defer`: parallel download, ordered, after parsing. `async`: runs when ready, unordered, for independent scripts. In Next.js use `next/script` strategies.
- **6.9 Use explicit conditional rendering (LOW).** Use a ternary, not `&&`, when the condition can be `0`, `NaN`, or another falsy value that renders.
- **6.10 Use React DOM resource hints (HIGH).** `prefetchDNS` later domains, `preconnect` immediate APIs/CDNs, `preload` critical resources, `preloadModule` likely navigation, `preinit`/`preinitModule` early styles/scripts.
- **6.11 Use `useTransition` over manual loading states (LOW).** `isPending` replaces manual loading bookkeeping, resets on throw, and new transitions cancel pending ones.

## 7. JavaScript Performance — LOW-MEDIUM

Hot-path micro-optimizations that add up.

- **7.1 Avoid layout thrashing (MEDIUM).** Batch writes then reads (or reads then writes); interleaving forces synchronous reflows. Prefer CSS classes.
- **7.2 Build index maps for repeated lookups (LOW-MEDIUM).** Repeated `.find()` by the same key becomes one `Map` build plus O(1) lookups; 1,000 orders × 1,000 users drops from 1M operations to 2K.
- **7.3 Cache property access in loops (LOW-MEDIUM).** Hoist repeated nested property lookups, and array length, out of hot loops.
- **7.4 Cache repeated function calls (MEDIUM).** Module-level `Map` keyed by input, or single-value cache invalidated on change; works outside components too.
- **7.5 Cache Storage API calls (LOW-MEDIUM).** Storage and cookie reads are synchronous and expensive; cache in memory, sync writes, invalidate on `storage` events and visibility return.
- **7.6 Combine multiple array iterations (LOW-MEDIUM).** One loop that fills several result arrays replaces multiple `.filter()`/`.map()` passes.
- **7.7 Defer non-critical work with `requestIdleCallback` (MEDIUM).** Analytics, saving, prefetching, and lazy init run in idle time, with `timeout` deadlines and chunking for large tasks; fall back to `setTimeout(cb, 1)`. Never for immediate or time-sensitive work.
- **7.8 Early length check for array comparisons (MEDIUM-HIGH).** Compare lengths before sorting or deep comparison; then `toSorted()` and return at first difference.
- **7.9 Early return from functions (LOW-MEDIUM).** Return as soon as the result is determined instead of scanning everything after an error is found.
- **7.10 Hoist RegExp creation (LOW-MEDIUM).** Hoist static patterns to module scope and memoize dynamic ones, escaping user query text. A global `/g` regex has mutable `lastIndex`, so reusing one across `test()` calls alternates results.
- **7.11 Use `flatMap` to map and filter in one pass (LOW-MEDIUM).** `flatMap` returning `[value]` or `[]` replaces `.map(...).filter(Boolean)` and its intermediate array.
- **7.12 Use a loop for min/max instead of sort (LOW).** One O(n) pass, not an O(n log n) sort. Spread `Math.min/max` suits small arrays only; it throws past roughly 124,000 elements in Chrome 143 and 638,000 in Safari 18.
- **7.13 Use `Set`/`Map` for O(1) lookups (LOW-MEDIUM).** Convert arrays used for repeated membership checks to a `Set` instead of `includes` per check.
- **7.14 Use `toSorted()` instead of `sort()` for immutability (MEDIUM-HIGH).** `sort()` mutates props/state. `toSorted()` (Chrome 110+, Safari 16+, Firefox 115+, Node 20+; else `[...items].sort(...)`); likewise `toReversed()`, `toSpliced()`, `with()`.

## 8. Advanced Patterns — LOW

Specific cases requiring careful implementation.

- **8.1 Do not put Effect Events in dependency arrays (LOW).** Its identity changes every render, so listing it re-runs the effect and trips the Hooks lint rule. Depend on reactive values; call it inside.
- **8.2 Initialize the app once, not per mount (LOW-MEDIUM).** Once-per-load init belongs behind a module guard or in the entry module, not `useEffect([])`.
- **8.3 Store event handlers in refs (LOW).** Keep subscriptions stable when callbacks change; on current React, `useEffectEvent` is the cleaner form of this pattern and always calls the latest handler.
- **8.4 `useEffectEvent` for stable callback refs (LOW).** Access the latest props and state in callbacks without adding them to dependency arrays, avoiding both effect re-runs and stale closures.

## References

https://react.dev · https://nextjs.org · https://swr.vercel.app · https://github.com/shuding/better-all · https://github.com/isaacs/node-lru-cache · https://vercel.com/blog/how-we-optimized-package-imports-in-next-js · https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast. Per-rule references are in the rule files.

## Detail Files

Each file holds its rule's full explanation, incorrect/correct code, caveats, and references. Open it with `muse.read` when applying or reviewing that rule. All paths are under `~/workspace/custom-skills/react-best-practices/rules/`, so only filenames are listed after the first two.

- `rules/_sections.md` — the 8 categories with their ordering, impact levels, filename prefixes, and descriptions. Open when adding or reorganizing rules.
- `rules/_template.md` — the template for a new rule file. Open when writing a rule.
- Waterfalls (1.1-1.6): async-cheap-condition-before-await.md, async-defer-await.md, async-dependencies.md, async-api-routes.md, async-parallel.md, async-suspense-boundaries.md
- Bundle (2.1-2.6): bundle-barrel-imports.md, bundle-conditional.md, bundle-defer-third-party.md, bundle-dynamic-imports.md, bundle-analyzable-paths.md, bundle-preload.md
- Server (3.1-3.10): server-auth-actions.md, server-dedup-props.md, server-no-shared-module-state.md, server-cache-lru.md, server-hoist-static-io.md, server-serialization.md, server-parallel-fetching.md, server-parallel-nested-fetching.md, server-cache-react.md, server-after-nonblocking.md
- Client (4.1-4.4): client-event-listeners.md, client-passive-event-listeners.md, client-swr-dedup.md, client-localstorage-schema.md
- Re-render (5.1-5.15): rerender-derived-state-no-effect.md, rerender-defer-reads.md, rerender-simple-expression-in-memo.md, rerender-no-inline-components.md, rerender-memo-with-default-value.md, rerender-memo.md, rerender-dependencies.md, rerender-move-effect-to-event.md, rerender-split-combined-hooks.md, rerender-derived-state.md, rerender-functional-setstate.md, rerender-lazy-state-init.md, rerender-transitions.md, rerender-use-deferred-value.md, rerender-use-ref-transient-values.md
- Rendering (6.1-6.11): rendering-animate-svg-wrapper.md, rendering-content-visibility.md, rendering-hoist-jsx.md, rendering-svg-precision.md, rendering-hydration-no-flicker.md, rendering-hydration-suppress-warning.md, rendering-activity.md, rendering-script-defer-async.md, rendering-conditional-render.md, rendering-resource-hints.md, rendering-usetransition-loading.md
- JavaScript (7.1-7.14): js-batch-dom-css.md, js-index-maps.md, js-cache-property-access.md, js-cache-function-results.md, js-cache-storage.md, js-combine-iterations.md, js-request-idle-callback.md, js-length-check-first.md, js-early-exit.md, js-hoist-regexp.md, js-flatmap-filter.md, js-min-max-loop.md, js-set-map-lookups.md, js-tosorted-immutable.md
- Advanced (8.1-8.4): advanced-effect-event-deps.md, advanced-init-once.md, advanced-event-handler-refs.md, advanced-use-latest.md

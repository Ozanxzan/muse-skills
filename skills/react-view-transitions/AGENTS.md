# React View Transitions

**Version 1.0.0** — Vercel Engineering

> Summary of `SKILL.md` and `references/`; edit those sources, not this summary, and open the detail file below before implementing that part.

Animate between UI states with the browser's native `document.startViewTransition`. Declare *what* with `<ViewTransition>`, trigger *when* with `startTransition` / `useDeferredValue` / `Suspense`, control *how* with CSS classes. Never call `startViewTransition` yourself. Unsupported browsers skip animations gracefully.

## Availability

- **Next.js:** App Router bundles React canary internally; `ViewTransition` works with no configuration. Do not install `react@canary` or add the old `experimental.viewTransition` flag. `npm ls react` may show a stable-looking version; that is expected.
- **Without Next.js:** use stable `react` and `react-dom` 19.3 or newer; `ViewTransition` and `addTransitionType` became stable in 19.3 and are absent from earlier stable versions.
- **Browsers:** Chromium 125+ (React needs the v2 object form of `startViewTransition`), Firefox 144+, Safari 18.2+.
- API authority: [React `<ViewTransition>` reference](https://react.dev/reference/react/ViewTransition), [Next.js view-transitions guide](https://nextjs.org/docs/app/guides/view-transitions), and for Next.js the matching guide under `node_modules/next/dist/docs/` — the installed version decides flags and signatures.

## When to Animate

Every `<ViewTransition>` should communicate a spatial relationship or continuity. If you cannot articulate what it communicates, do not add it.

Implement **all** applicable patterns, in this order — an implementation order, not a pick-one list. Skip a pattern only when the app has no use case for it.

| Priority | Pattern | Communicates |
|----------|---------|--------------|
| 1 | Shared element (`name`) | "Same thing — going deeper" |
| 2 | Suspense reveal | "Data loaded" |
| 3 | List identity (per-item `key`) | "Same items, new arrangement" |
| 4 | State change (`enter`/`exit`) | "Something appeared/disappeared" |
| 5 | Route change (page-level) | "Going to a new place" |

| Context | Animation |
|---------|-----------|
| Hierarchical navigation (list → detail) | Type-keyed `nav-forward` / `nav-back` |
| Ordered sequence (prev/next, carousel, pagination) | Directional: next from right, previous from left |
| Lateral navigation (tab-to-tab) | Bare `<ViewTransition>` fade, or `default="none"` |
| Suspense reveal | `enter`/`exit` string props |
| Revalidation / background refresh | `default="none"` — silent |

On lateral navigation directional slides falsely imply spatial depth.

## Core Mechanics

```jsx
import { ViewTransition } from 'react';
<ViewTransition><Component /></ViewTransition>
```

React auto-assigns a unique `view-transition-name` and calls `document.startViewTransition` itself.

| Trigger | Fires when |
|---------|-----------|
| `enter` | VT first inserted during a Transition |
| `exit` | VT first removed during a Transition |
| `update` | DOM mutations inside a VT, or the boundary changing size/position from an immediate sibling; with nested VTs, the innermost one |
| `share` | A named VT unmounts and another with the same `name` mounts in the same Transition |

Only `startTransition`, `useDeferredValue`, or `Suspense` activate VTs. Regular `setState` and `flushSync` do not animate.

**Placement rule:** enter/exit activate only if `<ViewTransition>` appears before any DOM nodes. A wrapper `<div>` around the VT suppresses enter/exit.

**Props** (`enter`, `exit`, `update`, `share`, `default`): `"auto"` (browser cross-fade), `"none"` (disabled), a CSS class name, or `{ [type]: value }` for type-specific animations. `default="none"` turns every trigger off unless explicitly listed. CSS targets `::view-transition-old(.class)`, `-new(.class)`, `-group(.class)`, and `-image-pair(.class)`.

### Transition types

`addTransitionType` tags a transition so VTs pick animations by context. Call it repeatedly to stack types; different VTs react to different types. Type maps work on `enter`, `exit`, and `share`, need not be symmetric (fade in, slide out), and in TypeScript `ViewTransitionClassPerType` requires a `default` key.

```jsx
startTransition(() => {
  addTransitionType('nav-forward');
  router.push('/detail/1');
});

<ViewTransition
  enter={{ 'nav-forward': 'nav-forward', 'nav-back': 'nav-back', default: 'none' }}
  exit={{ 'nav-forward': 'nav-forward', 'nav-back': 'nav-back', default: 'none' }}
  default="none"
>
  <Page />
</ViewTransition>
```

In multi-page apps extract a reusable `DirectionalTransition` wrapper — the single place to adjust when adding types.

- `router.back()` and browser back/forward carry **no types**: type-keyed animations resolve to `default` and do not play, while untyped shared-element morphs still apply. Use `router.push()` with an explicit URL for typed animations.
- Types exist during navigation but **not** during later Suspense reveals (separate, untyped transitions). Type maps for page enter/exit; simple string props for Suspense reveals.
- A shared pair forms only when both views render in the same Transition. If incoming content suspends, only its fallback exists then; resolved content animates separately on reveal.

### How multiple VTs interact

Every VT matching the trigger fires simultaneously in one `document.startViewTransition`; VTs in different transitions do not compete. Directional page slides (navigation) and Suspense reveals (data load) therefore coexist, with `default="none"` on both preventing cross-interference. Always pair `enter` with `exit`, and place directional VTs in page components, not layouts.

Use `default="none"` deliberately: without it, a bare VT cross-fades on **every** transition — Suspense resolves, deferred updates, background revalidations. Put it on named/shared elements and type-keyed page VTs. But it also disables `update` and `share`, so keyed list items and displaced siblings stay bare or set `update="auto"`, and a named pair needs an explicit `share` prop to morph.

**Nested limitation:** when a parent VT mounts/unmounts as one unit with nested VTs inside, only the outermost animates. A child VT inside a *persistent* parent fires normally. Per-item staggered animation during page navigation is unavailable in Next.js; upstream `parentEnter`/`parentExit` ([PR #36690](https://github.com/facebook/react/pull/36690)) are not in the Next.js client runtime — do not recommend them unless the installed runtime and docs include them.

## Shared Elements

Same `name` on an unmounting and a mounting VT morphs between them:

```jsx
<ViewTransition name={`photo-${id}`} share="morph" default="none"><img src={thumb} /></ViewTransition>
// other view, same name
<ViewTransition name={`photo-${id}`} share="morph"><img src={full} /></ViewTransition>
```

- Names must be globally unique (`photo-${id}`), and only one VT with a given name may be mounted at a time. A reusable component rendered in both a modal/popover and a page breaks the morph: make the name conditional via a prop, or move the named VT into the specific consumer.
- `share` takes precedence over `enter`/`exit`. For navigation paths where no pair forms, `enter`/`exit` fires instead — decide whether that fallback is wanted.
- Two silent failures: `default="none"` with no explicit `share` (share resolves to none), and type-keyed `share` where the navigation never adds the type. Every link that should morph must carry the type (`transitionTypes` on `next/link`, or `addTransitionType`).
- Never use a fade-out exit on pages with shared morphs — it dissolves the source mid-morph. Use a directional slide.
- The target must be in the DOM at navigation time. Behind an unresolved Suspense fallback no pair forms; render it above the data boundary, or cache/prefetch its data so it resolves in time. `share="auto"` gives the browser cross-fade; `share="morph"` uses the CSS recipe; `share="text-morph"` for text with large size changes (raster snapshots scale and ghost, e.g. `<h3>` → `<h1>`).

## Patterns

Code in `references/patterns.md`; the rules that break silently:

- **Enter/exit:** conditionally render the VT itself — `{show && <ViewTransition enter="fade-in" exit="fade-out"><Panel /></ViewTransition>}`. Without `Suspense`, swaps are treated as updates only.
- **List reorder:** keyed VT per item, triggered inside `startTransition`, no wrapper `<div>`s between list and VT. In a `useDeferredValue` search grid, per-item named VTs cross-fade on every keystroke unless `default="none"`.
- **List identity + shared element** are independent: nest an outer keyed VT (reorder) around an inner named VT (cross-route morph). Missing either layer silently drops that animation.
- **Layout displacement:** only content inside an activated boundary animates position; everything else teleports. Wrap the sibling below a growing/shrinking list in a bare VT, as a direct sibling of the changing content (a VT buried under a wrapper never activates). Padding a fixed-size list to a constant slot count avoids the displacement entirely.
- **Force re-enter:** `key={searchParams.toString()}` with `enter` and `default="none"`. Caution: keying a `<Suspense>` remounts it and refetches. Conversely, omitting `key` gives an update cross-fade without remount — use `key` only when content identity/state resets.
- **Suspense reveal:** bare VT around `<Suspense>` cross-fades; or fallback `exit="slide-down"` with content `enter="slide-up" default="none"`. String props only, `default="none"` on content so revalidation does not re-animate. A fallback/content `share` pair only when interpolation is wanted and does not distort geometry.
- **Suspense flicker:** an element rendered in both fallback and content fades against itself. Render it outside the boundary, or pin it with `viewTransitionName`. Never put a manual `viewTransitionName` on the root DOM node inside a VT — React's auto-name overrides it.
- **Isolating elements:** a real, unique `view-transition-name` pulls an element out of the `root` snapshot; `view-transition-name: none` is the CSS default and isolates nothing (a common flicker bug). Persistent chrome, floating popovers/menus, and third-party portals (name an always-mounted wrapper you own; name a dialog's backdrop separately from its panel) need a name plus isolation CSS, or `<ViewTransition default="none">` when no `z-index`/`display` control is needed (hand-name when it is). Named participants are skipped by hit-testing while a transition runs ([csswg#10930](https://github.com/w3c/csswg-drafts/issues/10930)): clicks fall through, so portal named popovers instead of rendering them inline in a clickable row, where mid-transition clicks read as outside-clicks and close them. Native top-layer (`popover`/`<dialog>`) settle-flicker is a browser limit.
- **Sliding indicator:** render one shared-name indicator only under the active tab, a distinct name per tab strip, state change inside `startTransition`. If the new tab suspends, indicator and `aria-current` wait for commit and the strip feels dead — drive controls from `useOptimistic`.
- **`useOptimistic`** values update before the snapshot, excluding controls (labels, sort buttons) from animation; keep animated content and list order on committed state.
- **`Activity`** preserves hidden-subtree state while VT animates it; compose for drawers/panels with scroll or form state worth keeping. Stateless elements gain nothing; Next.js layout chrome already persists without it.
- **Events:** `onEnter`/`onExit`/`onUpdate`/`onShare` receive `(instance, types)` with `instance.old/new/group/imagePair/name`; return a cleanup that cancels your animation. `onShare` takes precedence over `onEnter`/`onExit`.

**Timing:** direct toggle 100–200ms, route slide 150–250ms, Suspense reveal 200–400ms, shared morph 300–500ms.

## Implementation Workflow

Follow `references/implementation.md` step by step; start with the audit, do not skip it.

1. **Audit:** every `<Link>`/`router.push`, every `<Suspense>` and its fallback, every page, persistent elements (header/nav/sidebar/sticky controls), shared visuals across views, and skeleton-to-content control pairs. Produce a navigation map (route → destination, direction, VT pattern) and, per shared `name`, note where a pair forms and where it does not.
2. **CSS:** copy only the applicable recipes from `references/css-recipes.md`. Add live-root, persistent, backdrop, or floating rules only when the audit found those surfaces. Tune timing after structure works; keep cross-fades opacity-only and scope blur to an intentional morph.
3. **Isolate persistent elements** with `viewTransitionName` plus isolation CSS (backdrop-blur workaround if they use `backdrop-filter`). Skeleton and real versions of the same control share one name so they morph in place.
4. **Directional page transitions** in page components, never layouts, per the type-map rules above.
5. **Suspense reveals** per the pattern rules above.
6. **Shared elements** per the rules above; `default="none"` on list-side instances so filter/search updates do not cross-fade each item.
7. **Verify every navigation-map row:** VT mounts/unmounts or stays (same-route)? Pair forms, or fallback wanted? `default="none"` blocking a wanted animation? Persistent elements static? Suspense reveals independent of navigation? Fix failures via `references/troubleshooting.md`.

## CSS Recipes

`references/css-recipes.md` holds copy-ready CSS: timing variables (`--duration-exit: 150ms`, `--duration-enter: 210ms`, `--duration-move: 400ms`), fade, vertical slide, directional navigation (separate enter/exit classes and single-class `nav-forward`/`nav-back`), shared morph (via-blur), text morph, scale, sliding indicator, and isolation rules. Copy only what the app needs. Always add reduced motion to the global stylesheet:

```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(*), ::view-transition-new(*), ::view-transition-group(*) {
    animation-duration: 0s !important;
    animation-delay: 0s !important;
  }
}
```

Two trade-offs to decide consciously: `::view-transition { pointer-events: none; }` lets clicks through during animation but they can hit live elements under moving snapshots, and named participants stay un-hit-testable regardless. The live-root recipe (hide old root, no animation on new root) keeps unnamed content rendering and interactive instead of frozen behind a stale snapshot, but unnamed regions then swap instantly and need their own VT to fade; it pairs well with enter-only reveals and removes the main reason to hand-name static chrome — keep names only for elements that must stack above animating groups. Pinned groups layer by z-index (chrome 100, toasts/overlays 200).

## Next.js

Full detail in `references/nextjs.md`. Essentials:

- **No layout VT wrapping `{children}`** when pages have their own VTs — the nested page VTs mount/unmount as one unit with it and never fire. A bare layout VT works only if pages have none. Nesting is otherwise fine (list-item composition above).
- **`transitionTypes` on `next/link`** (shipped Next.js 16.2.0, not flag-gated; works in Server Components, no wrapper): `<Link href="/products/1" transitionTypes={['transition-to-detail']}>`. If `grep -r "transitionTypes" node_modules/next/dist/` finds nothing, fall back to `startTransition` + `addTransitionType` + `router.push()`. It replaces the manual `onNavigate` + `startTransition` + `addTransitionType` + `router.push()` pattern; reserve manual `startTransition` for non-link interactions (buttons, forms).
- **Programmatic:** `router.push(href, { transitionTypes: ['nav-forward'] })` from a Client Component. `router.push` options, `addTransitionType`, and `startTransition` require Client Components; `<ViewTransition>` and `<Link transitionTypes>` work in Server Components.
- **Content must be ready:** a shared morph needs the incoming content rendered as navigation commits. `<Link>` prefetches in production but dynamic routes may prefetch only a shell; set `prefetch={true}` and cache the data (`use cache` with Cache Components). Otherwise the fallback animates and content reveals later, untyped. Verify directional transitions in a production build with a cold client cache — dev mode does not prefetch.
- **Server filtering:** `startTransition(() => router.replace('?sort=...'))` activates keyed list VTs; `useOptimistic` for immediate control feedback.
- **`loading.tsx`** is an implicit Suspense boundary: `exit` VT on the skeleton there, `enter` + `default="none"` on page content, string props.
- **Same-route dynamic segments** (`/collection/[slug]`): enter/exit do not fire reliably; use `<ViewTransition key={slug} name="collection-content" share="auto" default="none">` inside `<Suspense>` without keying the Suspense, so old content stays visible while loading.
- **Routing-driven tabs:** optimistic `aria-current`, indicator keyed to committed `active` from the URL (code in `references/nextjs.md`).

## Troubleshooting

Symptom-driven detail in `references/troubleshooting.md`. The frequent causes:

- **Not activating:** VT after a DOM node, update outside `startTransition`, or a raw `viewTransitionName` (isolates only, never activates).
- **Duplicate name error:** names globally unique; reusable component on two surfaces — conditional name or move to consumer.
- **Unrelated content cross-fades:** bare VT fires on every trigger; `default="none"` and opt in per trigger.
- **Morph silently not firing:** `share` resolved to `none` (no `share` prop under `default="none"`, or type never added by the link). **Morph competing with page fade:** remove the fading exit.
- **Enter runs though fallback never showed:** add a host DOM element immediately outside that `Suspense` call site (not inside a reusable crossfade; skip if a host already exists).
- **Section teleports:** outside an activated boundary, `default="none"` killing `update`, or not an immediate sibling.
- **Popover flickers / closes on click:** captured in `root`, or named and skipped by hit-testing — real name, isolation, portal it.
- **Scroll hangs during animation:** the fixed `::view-transition` overlay's snapshots do not scroll; browser limit. Keep reveals short; gesture transitions (`useSwipeTransition`) are experimental.
- **Only updates animate:** conditionally render the VT, or wrap in `Suspense`. **Suspense reveal not animating:** type map used where types never arrive. **Same-route `update` not animating:** nested VT owns the mutation; use `key` + stable `name` + `share`.
- **Misc:** hash fragments cause scroll jumps (navigate without hash, scroll after); `border-radius` belongs on the captured element; skeleton controls need the real control's `viewTransitionName`; backdrop-blur needs its workaround; updates during an animation batch (A→B→C→D becomes B→D).

## Detail Files

Open with `muse.read` before implementing that part.

- `references/implementation.md` — seven-step audit-to-verification workflow, navigation-map format, per-step rules. Open when adding transitions to an existing app.
- `references/patterns.md` — searchable grid, card expand/collapse, type-safe helpers, isolation, sliding indicator, layout displacement, animated collapse, `Activity`, `useOptimistic`, events API, timing. Open when building a specific pattern.
- `references/css-recipes.md` — all copy-ready CSS: fade, slide, directional, morph, text-morph, scale, live root, isolation, reduced motion. Open when writing the stylesheet.
- `references/nextjs.md` — App Router setup, `transitionTypes`, prefetch/content readiness, `loading.tsx`, same-route segments, routing tabs, Server Components. Open for any Next.js work.
- `references/troubleshooting.md` — symptom-by-symptom debugging and runtime limitations. Open when an animation does not fire or misbehaves.

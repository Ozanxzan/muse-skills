# React Native Skills

**Version 1.0.0**, January 2026. For agents and LLMs maintaining, generating, or refactoring React Native codebases; guidance is optimized for automation and consistency.

36 rules in 14 sections, highest-impact sections first. This file states each rule; the full explanation with incorrect vs. correct code for every rule is in `rules/` (see Detail Files). Open a rule's detail file before applying it to non-trivial code. Where a rule's impact differs from its section's, the rule's is given.

## 1. Core Rendering — CRITICAL

Violations crash or break the UI.

- **1.1 Never `&&` with possibly falsy values (CRITICAL).** `{value && <C />}` renders `""` or `0` as text outside `<Text>` and crashes in production. Use a ternary with `null`, explicit `!!value`, or an early return (clearest). Lint: `react/jsx-no-leaked-render` (eslint-plugin-react).
- **1.2 Strings only inside `<Text>` (CRITICAL).** A string as a direct child of `<View>` crashes.

## 2. List Performance — HIGH

For virtualized lists (FlatList, LegendList, FlashList): smooth scrolling, fast updates. With the React Compiler enabled, manual `memo()`/`useCallback()` matter less, but object-reference rules still apply.

- **2.1 No inline objects in `renderItem` (HIGH).** Inline objects/styles create new references each render and break item memoization. Pass the item itself or primitives, derive styles inside the memoized child, hoist static styles to module scope.
- **2.2 Hoist callbacks to the list root (MEDIUM).** Create one callback instance at the root; each item calls it with its own id. Never build a per-item closure in `renderItem`.
- **2.3 Keep list items lightweight (HIGH).** No queries, expensive computation, or many Context reads inside items; fetch and precompute in the parent and pass primitives. For shared state, a Zustand selector (e.g. `useCartStore(s => s.items.has(id))`, `Set.has` built once at the root) re-renders only when that item's value changes, unlike Context. Minimize `useState`/`useEffect` in items.
- **2.4 Stable object references (CRITICAL).** Don't `map`/`filter` data into new objects before passing it to a virtualized list; virtualization keys off reference stability, so new references re-render all visible items. Transform inside the item and read dynamic values there via a Zustand selector, so typing re-renders only the ~20 visible items, not the parent. A new array is fine if inner object references are stable (e.g. `toSorted`). With the React Compiler, reading Context inside items is acceptable, slightly slower than a selector.
- **2.5 Pass primitives to list items (HIGH).** Pass only the primitive fields an item uses (`id`, `name`, `email`), not the whole object, so `memo()` shallow comparison works. For presses, hoist the callback or pass the id and handle it in the child.
- **2.6 Virtualize any list (HIGH).** Use LegendList or FlashList instead of `ScrollView` with mapped children, even for short lists (profiles, settings, feeds, search). Set `keyExtractor` and `estimatedItemSize`; wrap `renderItem` in `useCallback` when not using the React Compiler.
- **2.7 Compressed images in lists (HIGH).** Request thumbnails or CDN-resized images at 2x display size, never full-resolution. Use `expo-image` (or `SolitoImage`) for caching and placeholders.
- **2.8 Item types for heterogeneous lists (HIGH).** Give each item a `type` and pass `getItemType`, so layouts recycle in separate pools (a header never recycles into an image cell), with `getEstimatedItemSize` per type and `recycleItems`. TypeScript narrows the item type per branch.

## 3. Animation — HIGH

- **3.1 Animate `transform` and `opacity` only (HIGH).** They run on the GPU. Animating `width`, `height`, `top`, `left`, `margin`, or `padding` recalculates layout every frame. Collapse with `scaleY` + `transformOrigin: 'top'`, slide with `translateY`; `rotate` is also GPU-accelerated.
- **3.2 `useDerivedValue` over `useAnimatedReaction` (MEDIUM).** Derive shared values declaratively; reserve `useAnimatedReaction` for side effects (haptics, logging, `runOnJS`).
- **3.3 `GestureDetector` for animated press states (MEDIUM).** `Gesture.Tap()` worklets run on the UI thread; Pressable `onPressIn`/`onPressOut` round-trip through JS. Store the press state (0/1) in a shared value and derive scale via `interpolate`; call JS via `runOnJS`; use `.get()`/`.set()`.

## 4. Scroll Performance — HIGH

- **4.1 Never track scroll position in `useState` (HIGH).** Scroll events fire per frame and state updates thrash rendering. Use a Reanimated shared value with `useAnimatedScrollHandler` for animation, a ref for non-reactive tracking. Higher `scrollEventThrottle` is cheaper but less precise.

## 5. Navigation — HIGH

- **5.1 Native navigators (HIGH).** Stacks: `@react-navigation/native-stack` or expo-router's default stack, not `@react-navigation/stack`. Tabs: `react-native-bottom-tabs` (`createNativeBottomTabNavigator` from `@bottom-tabs/react-navigation`) or expo-router native tabs (`expo-router/unstable-native-tabs`), not `@react-navigation/bottom-tabs` when native feel matters. Native navigators use platform APIs (UINavigationController on iOS, Fragment on Android). Use native header options (`headerLargeTitleEnabled`, `headerSearchBarOptions`, blur) instead of a custom header component. On iOS, native tabs automatically apply `contentInsetAdjustmentBehavior` to each tab's root ScrollView; opt out with `disableAutomaticContentInsets`. Native navigation gives UI-thread transitions and gestures, iOS large titles and Android material design, scroll-to-top on tab tap, PiP avoidance, safe areas, and accessibility for free.

## 6. React State — MEDIUM

- **6.1 Minimize state, derive values (MEDIUM).** Store the fewest variables; compute totals, counts, `fullName`, etc. during render from state/props instead of syncing them with `useEffect`. Redundant state re-renders and drifts.
- **6.2 Fallback state, not initial state (MEDIUM).** `useState<T | undefined>(undefined)` plus `value = state ?? fallback`: `undefined` means the user hasn't chosen, so the value stays reactive when the prop or server data changes; once the user interacts, their choice persists.
- **6.3 Dispatch updaters (MEDIUM).** When next state depends on current state, use `setState(prev => ...)` to avoid stale closures; return `prev` unchanged to skip the re-render for object state. Primitive state needs no comparison; set it directly.

## 7. State Architecture — MEDIUM

- **7.1 State is ground truth (HIGH).** `useState` and shared values hold the actual state (`pressed`, `progress`, `isOpen`), never derived visual output (`scale`, `opacity`, `height`). Derive visuals by computation or `interpolate`: one source of truth, easier to extend with more effects, clearer to debug.

## 8. React Compiler — MEDIUM

Only when the React Compiler is enabled.

- **8.1 Destructure functions early in render (HIGH).** `const { push } = useRouter()`, destructured props. Dotting into objects (`router.push`, `props.onSave`) keys the compiler cache on objects that change each render and breaks memoization.
- **8.2 Shared values via `.get()`/`.set()` (LOW).** Not `.value`, which the compiler can't track.

## 9. User Interface — MEDIUM

- **9.1 Measuring views (MEDIUM).** `useLayoutEffect` for synchronous initial size (`getBoundingClientRect()` on RN 0.82+; `measure()` before), `onLayout` for updates. Compare size objects in a dispatch updater, never read state in the callback.
- **9.2 Styling (MEDIUM).** `borderCurve: 'continuous'` with every `borderRadius`; `gap` for space between elements, `padding` for space within, not margins on children; `experimental_backgroundImage: 'linear-gradient(...)'` instead of a gradient library; CSS `boxShadow` string instead of `shadow*` props or `elevation`; hierarchy from `fontWeight` and grayscale color, limiting distinct font sizes.
- **9.3 `contentInset` for dynamic ScrollView spacing (LOW).** Keyboard/toolbars/dynamic offsets go in `contentInset` (with matching `scrollIndicatorInsets`), which adjusts scroll bounds without layout recalculation. Static spacing can stay padding.
- **9.4 Safe areas via `contentInsetAdjustmentBehavior="automatic"` (MEDIUM)** on the root ScrollView, instead of a `SafeAreaView` wrapper or manual inset padding; iOS handles dynamic safe areas (keyboard, toolbars) and content scrolls behind the status bar naturally, with no layout shifts.
- **9.5 `expo-image` for images (HIGH),** not React Native `Image`: memory-efficient caching, blurhash `placeholder`, `contentFit`, `transition`, `priority`, `cachePolicy`, `recyclingKey` for lists. `SolitoImage` from `solito/image` for web + native.
- **9.6 Galeria for galleries/lightbox (MEDIUM).** `@nandorojo/galeria` gives native shared-element transitions, pinch and double-tap zoom, pan-to-close, with any image component; pair low-res thumbnails with high-res fullscreen urls; works inside FlashList.
- **9.7 Native menus (HIGH)** via zeego (`zeego/dropdown-menu`, `zeego/context-menu`, checkbox items, submenus) instead of custom JS menus: native accessibility and platform UX.
- **9.8 Native modals over JS bottom sheets (HIGH).** `<Modal presentationStyle="formSheet">` or React Navigation v7 `presentation: 'formSheet'` with `sheetAllowedDetents: 'fitToContents'`: built-in swipe-to-dismiss, keyboard avoidance, accessibility.
- **9.9 `Pressable`, not Touchable (LOW).** Never `TouchableOpacity`/`TouchableHighlight`. Inside scrollable lists use `Pressable` from `react-native-gesture-handler` (with its ScrollView) for gesture coordination; animated press states use rule 3.3.

## 10. Design System — MEDIUM

- **10.1 Compound components over polymorphic children (MEDIUM).** A component that accepts a string child must be a dedicated `*Text` component. Buttons and the like compose: `Button` + `ButtonText` + `ButtonIcon`, never `children: string | ReactNode` with type checks.

## 11. Monorepo — LOW

- **11.1 Native dependencies in the app directory (CRITICAL).** Autolinking scans only the app's `node_modules`; a native package listed only in a shared package won't link. The app's `package.json` must list it even if a shared package uses it.
- **11.2 One exact version per dependency (MEDIUM).** Same version in every package, exact pins without `^`/`~`; enforce with syncpack, or root overrides/resolutions (pnpm `overrides`, yarn resolutions, npm overrides) as a last resort.

## 12. Third-Party Dependencies — LOW

- **12.1 Import from the design-system folder (LOW).** Re-export dependencies there (`@/components/view`, `@/components/text`) and import from it in app code, so they can be customized or swapped globally later without touching call sites. Start by simply re-exporting.

## 13. JavaScript — LOW

- **13.1 Hoist `Intl` formatters (LOW-MEDIUM).** `Intl.DateTimeFormat`/`NumberFormat`/`RelativeTimeFormat` are expensive to construct; create them at module scope, or `useMemo` them when the locale is dynamic. Never inside render or loops.

## 14. Fonts — LOW

- **14.1 Load fonts natively at build time (LOW).** Embed with the `expo-font` config plugin instead of `useFonts`/`Font.loadAsync`, so fonts exist at launch with no loading state. After adding fonts, run `npx expo prebuild` and rebuild the native app.

## References

react.dev (state structure: https://react.dev/learn/choosing-the-state-structure), reactnative.dev, docs.swmansion.com/react-native-reanimated, docs.swmansion.com/react-native-gesture-handler, docs.expo.dev (image, font, native tabs), legendapp.com/open-source/list, github.com/nandorojo/galeria, zeego.dev.

## Detail Files

One file per rule in `~/workspace/custom-skills/react-native-guidelines/rules/`, each holding that rule's full explanation, incorrect vs. correct code examples, and per-rule links. Open the file for a rule with `muse.read` when applying that rule or when its statement above is not enough:

- Rendering: 1.1 `rendering-no-falsy-and.md`, 1.2 `rendering-text-in-text-component.md`
- Lists: 2.1 `list-performance-inline-objects.md`, 2.2 `list-performance-callbacks.md`, 2.3 `list-performance-item-expensive.md`, 2.4 `list-performance-function-references.md`, 2.5 `list-performance-item-memo.md`, 2.6 `list-performance-virtualize.md`, 2.7 `list-performance-images.md`, 2.8 `list-performance-item-types.md`
- Animation/scroll: 3.1 `animation-gpu-properties.md`, 3.2 `animation-derived-value.md`, 3.3 `animation-gesture-detector-press.md`, 4.1 `scroll-position-no-state.md`
- Navigation: 5.1 `navigation-native-navigators.md`
- State/compiler: 6.1 `react-state-minimize.md`, 6.2 `react-state-fallback.md`, 6.3 `react-state-dispatcher.md`, 7.1 `state-ground-truth.md`, 8.1 `react-compiler-destructure-functions.md`, 8.2 `react-compiler-reanimated-shared-values.md`
- UI: 9.1 `ui-measure-views.md`, 9.2 `ui-styling.md`, 9.3 `ui-scrollview-content-inset.md`, 9.4 `ui-safe-area-scroll.md`, 9.5 `ui-expo-image.md`, 9.6 `ui-image-gallery.md`, 9.7 `ui-menus.md`, 9.8 `ui-native-modals.md`, 9.9 `ui-pressable.md`
- Structure/config: 10.1 `design-system-compound-components.md`, 11.1 `monorepo-native-deps-in-app.md`, 11.2 `monorepo-single-dependency-versions.md`, 12.1 `imports-design-system-folder.md`, 13.1 `js-hoist-intl.md`, 14.1 `fonts-config-plugin.md`
- `_sections.md` and `_template.md` in the same folder — section definitions and the template for writing a new rule; open only when adding a rule.

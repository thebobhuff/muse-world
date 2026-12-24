# Beautiful Spaces

Build Muse spaces that look designed, not generated. The method pairs Aceternity UI animated components and backgrounds with a Coolors palette, Google Fonts, one spacing and type system, named style presets, and a demo showcase space that proves the stack works before any real space relies on it.

## Pick the kind of space first

- Build Aceternity work as a fullstack space, which Muse creates from the TypeScript space scaffold.

- Treat the verified fullstack stack as React 19 with TypeScript, Tailwind CSS v4, and a Bun build through the space SDK, with React Query, Recharts, and Zod already in the scaffold.

- Add ordinary npm dependencies through the builder by naming them in the build request, because shipped spaces already carry added packages such as lucide-react.

- Treat a static space as one self-contained HTML file with hand-written CSS and no build step, so React components cannot run in it.

- Recreate the Aceternity effect in CSS, canvas, or vanilla JavaScript when a space must stay static, and say plainly that it is a recreation rather than the component.

- Never promise a Vite project, a Next.js app, or a shadcn CLI install inside a space, because the space scaffold is none of those things.

## Know what is verified and what is not

- Trust these as verified in shipped spaces: React 19, Tailwind CSS v4 with the `@theme` token block, Google Fonts loading, CSS variable themes with a dark variant, and `prefers-reduced-motion` handling.

- Treat the `motion`, `clsx`, and `tailwind-merge` packages as unverified in spaces, because no shipped space carries them yet even though Aceternity requires all three.

- Ask the builder to add `motion`, `clsx`, and `tailwind-merge` to the space dependencies on the first Aceternity build, and check the finished build for them before claiming the stack works.

- Fall back to CSS transitions, CSS keyframe animations, and small canvas scripts when a build comes back without the motion packages, and tell the user which route the space actually took.

- Treat shadcn project structure as absent from spaces, because no shipped space has a components.json file or a shadcn utilities file.

- Copy component source from its page on ui.aceternity.com into the space source and adapt the imports to local files, instead of running the shadcn registry command the Aceternity site documents for Next.js projects.

## Set up the Aceternity foundation

- Create a utilities file in the space source with the `cn` helper Aceternity components import, once the `clsx` and `tailwind-merge` packages are present.

```ts
import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}
```

- Import animation primitives from `motion/react` in copied components, because Aceternity now builds on the Motion package that replaced Framer Motion.

- Keep every copied component in the space source tree where later edits can reach it, and record which Aceternity components a space uses in the build request for the next edit.

- Use only the free components by default, because the free tier covers 100 plus components and the blocks, templates, and full pages sit behind the paid All-Access plan.

- Ask the user before using any Pro block or template, and only use Pro source the user has actually bought.

- Respect the Aceternity licence in every space: end products for the user or clients are fine, and reselling or redistributing the component source is not.

- Never publish copied Aceternity source to a public repository, a public gist, or a shared template, because the licence forbids redistributing the source files even after modification.

## Ask for the style preset first

- Ask which style preset the space should use before building, and name the five presets so the user can pick by name.

- Default to Neon Grid, the professional cyberpunk video-game preset, when the user does not choose.

- Apply one preset per space and apply it whole, because mixing preset palettes, fonts, and background treatments is what makes a space look improvised.

- Let the user override any single piece of a preset, such as the accent color or the display font, while keeping the rest of the preset intact.

### Preset 1: Neon Grid (cyberpunk, default)

- Use #060913 for the page background and #0D1526 for surfaces such as cards and panels.

- Use #E6F6FF for text and #5F7191 for muted text, borders, and secondary detail.

- Use #00E5FF as the single neon accent for interactive elements, focus rings, and glows, and use #FF2E88 only as a second glow inside gradients, never for text or buttons.

- Pair Orbitron for display headings with Inter for body text and JetBrains Mono for labels, data, and small caps annotations.

- Run the Grid and Dot Backgrounds pattern under a Background Beams hero, with Spotlight on the primary card or call to action.

- Keep components angular with square or barely rounded corners, 1px borders in the accent at low opacity, glow shadows on primary actions only, and uppercase mono labels.

- Keep the look professional by holding the neon to edges, glows, and one accent, while the surfaces stay dark, flat, and quiet.

### Preset 2: Professional

- Use #F7F9FC for the page background and #FFFFFF for surfaces.

- Use #1A2332 for text and #64748B for muted text and borders.

- Use #2563EB as the accent for links, primary buttons, and active states, and nothing else bright anywhere on the page.

- Pair Inter for display headings and body text alike, with weight and size carrying the hierarchy instead of a second typeface.

- Use the Grid and Dot Backgrounds pattern at very low opacity, or a plain background with one soft Background Gradient Animation band behind the hero.

- Keep components rounded, softly shadowed, and calm, with fade and slide motion only and no glow effects.

- Reach for this preset for consulting, corporate, and client-facing spaces where the design should disappear behind the content.

### Preset 3: Executive

- Use #0B1220 for the page background and #131C2E for surfaces.

- Use #EDEAE2 for text and #7C8698 for muted text and hairline borders.

- Use #C6A15B as the restrained gold accent for rules, small caps labels, and the single primary action, and use it on under a tenth of any screen.

- Pair Playfair Display for display headings with Inter for body text.

- Use an Aurora Background at very low opacity in navy and gold tones, or the Scales pattern at hairline weight, and give sections generous empty space.

- Keep components squared or lightly rounded with hairline gold borders, wide padding, and quiet fades instead of movement.

- Reach for this preset for leadership, board, and investor-facing spaces.

### Preset 4: Premium

- Use #14100C for the page background and #1E1811 for surfaces.

- Use #F3EAD8 for text and #9A8B74 for muted text and fine lines.

- Use #D4AF6A as the gold accent, reserved for the primary action, one rule line per section, and sparkle highlights.

- Pair Cormorant Garamond for display headings with Montserrat for letterspaced uppercase labels and Inter for body text.

- Use a Background Gradient Animation in deep brown and gold tones at the slowest speed, with Sparkles in gold at low density over the hero only.

- Keep components finely lined with 1px borders, generous spacing, small caps labels, and glow only on the primary call to action.

- Reach for this preset for luxury, hospitality, and high-end product spaces, and build its light variant on warm cream #FAF5EA with the same gold.

### Preset 5: Studio Pop

- Use #FFF8EE for the page background and #FFFFFF for surfaces.

- Use #22223A for text and #8B8FA8 for muted text.

- Use #6C4CF1 as the accent, with #FF7A59 as its gradient partner for headings and highlights.

- Pair Bricolage Grotesque for display headings with Inter for body text.

- Use a Wavy Background or Background Gradient Animation in soft violet and coral, with Sparkles over the hero.

- Keep components chunky with large rounded corners, offset solid shadows, and bouncy spring motion on cards and buttons.

- Reach for this preset for playful, creator, and community spaces that should feel warm and energetic.

## Build the palette with Coolors

- Open the Coolors generator at coolors.co and press the spacebar to cycle five-color palettes until one fits the preset or the subject.

- Lock any color that is right with the lock icon on its column, then keep pressing the spacebar so the remaining colors rebuild around the locked ones.

- Start from Explore Palettes on Coolors when the subject has a known mood, filter the trending palettes by color or topic, and open the chosen one in the generator to adjust it.

- Set an exact brand color by clicking a column hex value and pasting the hex in, then lock that column before generating the rest.

- Pull a palette from a photo with the Coolors Image Picker when the user supplies an image that carries the mood.

- Export the finished palette as hex codes or a palette URL and paste the five hexes into the build request, because the build needs exact values rather than color names.

- Skip Coolors when a preset already supplies the palette and the user has not asked to change it.

## Assign the palette roles

- Assign the five hexes to fixed roles before building: page background, surface, text, muted, and accent.

- Derive surface tints, hover states, and border shades from the five palette colors instead of introducing new colors mid-build.

- Follow the 90-8-2 balance from the December 2026 UI kit starter: about 90 percent of a screen stays in background and surface tones, about 8 percent in secondary tones, and about 2 percent in the accent.

- Check text on background and text on surface in the Coolors Contrast Checker before building, and adjust the palette rather than the finished space when a pair fails.

- Require a contrast ratio of at least 4.5 to 1 for body text and at least 3 to 1 for large headings, matching WCAG AA.

- Repeat the contrast check for the dark variant of every palette, because a pair that passes on light often fails on dark.

- Feed animated background colors from the same palette, using the background and accent hexes, so the motion and the content never fight over hue.

## Set the design tokens

- Put the palette, fonts, type scale, and radius into the space theme file as CSS variables and Tailwind `@theme` tokens, following the pattern shipped spaces already use.

- Define background, surface, a second surface, text, muted, border, and accent variables for light mode, then redefine the same variables inside a `prefers-color-scheme: dark` block or a dark class for dark mode.

- Set the type scale once with explicit line heights: 12 on 16, 14 on 20, 16 on 24, 18 on 28, 20 on 28, 24 on 32, 30 on 36, and 36 on 40, matching the scale shipped in existing spaces.

- Keep body text at 16px with line height 1.5, and never set body copy below 14px.

- Cap body text line length at about 65 characters with a prose max width, and left-align long-form text.

- Build all spacing from the Tailwind spacing scale, whose steps are multiples of 4px, and reuse the same steps everywhere instead of one-off values.

- Standardize the spacing rhythm per space: section padding of 64 to 96px on desktop and 40px on mobile, card padding of 24px, and grid gaps of 16 or 24px.

- Pick one corner radius per preset and apply it to every card, button, and input, rather than mixing radii by component.

## Load Google Fonts

- Load Google Fonts in a fullstack space with a CSS import at the very top of the theme file, before the Tailwind import, as shipped spaces do.

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Orbitron:wght@500;600;700&display=swap');
```

- Load Google Fonts in a static space with link tags in the page head instead, which shipped static spaces use for families such as Poppins and Noto Sans.

- Always request `display=swap` in the font URL so text renders in the fallback stack while the font loads.

- Pair one display family with one body family per space, and add a mono family only when the preset calls for one.

- Give every font stack a system fallback, such as Georgia and Times New Roman behind a serif display face, or the system sans stack behind Inter, so a failed font load still looks deliberate.

- Register the families as theme tokens, for example a serif token in `@theme`, and use the tokens in components rather than raw family names.

- Verify the fonts actually render by inspecting the built space, because a mistyped family name fails silently and falls back without any error.

## Use the Aceternity animated backgrounds

- Choose one animated background per view from the verified Aceternity background components, and layer at most one subtle pattern over it.

- Use Aurora Background for a soft northern-lights wash behind heroes and quiet sections.

- Use Background Beams for glowing beams that travel along SVG paths, and Background Beams With Collision when the beams should burst on impact.

- Use Background Boxes for a full-width grid of boxes that highlight under the cursor.

- Use Background Cubes Grid for a 3D cube field that ripples under the pointer.

- Use Background Gradient for an animated gradient border or wash on a card, button, or panel, and Background Gradient Animation for a full-section gradient that slowly shifts position.

- Use Background Lines for SVG paths that animate in a wave pattern across a hero.

- Use Background Ripple Effect for a grid of cells that ripple outward from a click.

- Use Canvas Reveal Effect for a dot field that expands on hover to reveal what sits underneath.

- Use Cloud Shader for soft procedural clouds, Dither Shader for a retro pixel dither over images, and Raindrop Shader for rain sliding down glass over an image.

- Use Dotted Glow Background for a dot pattern with a soft glow pulse, and Grid and Dot Backgrounds for the plain grid, dot, or grid-with-dots patterns that sit quietly under content.

- Use Glowing Stars for a card background of stars that twinkle on hover, and Shooting Stars and Stars Background for a starfield with shooting stars.

- Use Hero Highlight for a background wash with a text highlight sweep, and Lamp for the lamp-beam section header effect.

- Use Meteor Effect for falling meteors across a container, and Sparkles for configurable floating sparkle particles as a background or a standalone accent.

- Use Noise Background for animated gradients with a film-grain texture, and Scales for a repeating diagonal, horizontal, or vertical line pattern.

- Use Spotlight or Spotlight New for a light cone that draws the eye to one element, and Vortex for the swirling particle vortex behind a call to action.

- Use Wavy Background for slow moving waves, Google Gemini Effect for the multi-path SVG line animation, and Cover for a beams-and-space wrap that speeds up on hover.

## Use the Aceternity animated components

- Animate hero text with Text Generate Effect for a word-by-word fade in, Typewriter Effect for typed text, or Flip Words, Container Text Flip, and Layout Text Flip for rotating words.

- Use Text Reveal Card for a mousemove reveal, Text Hover Effect for an outlined gradient text hover, Encrypted Text for a gibberish-to-text decode, and Canvas Text, Colourful Text, Squiggly Text, Text Flipping Board, and Pointer Highlight where the preset wants a louder text treatment.

- Lay out features with Bento Grid, Layout Grid, Feature Sections, and Hero Sections rather than hand-rolled grids.

- Build cards from Card Hover Effect, Card Spotlight, 3D Card Effect, Comet Card, Wobble Card, Glare Card, Evervault Card, Focus Cards, Expandable Cards, Draggable Card, Direction Aware Hover, Hover Border Gradient, Moving Border, Glowing Effect, and Card Stack.

- Move content with Infinite Moving Cards for a looping marquee, 3D Marquee for a tilted testimonial wall, Apple Cards Carousel and Carousel for galleries, Images Slider for a full-page image slider, and Animated Testimonials for rotating quotes.

- Navigate with Floating Dock, Floating Navbar, Resizable Navbar, Navbar Menu, Sidebar, Tabs, Sticky Banner, Notch, and Gooey Input.

- Drive scroll stories with Container Scroll Animation, Hero Parallax, Parallax Hero Images, Parallax Grid Scroll, Sticky Scroll Reveal, Tracing Beam, Timeline, and Macbook Scroll.

- Finish details with Animated Modal, Animated Tooltip, Tooltip Card, Link Preview, Magnetic Button, Stateful Button, Placeholders And Vanish Input, File Upload, Code Block, Terminal, Keyboard, World Map, the GitHub Globe and 3D Globe, Lens, Compare, SVG Mask Effect, Following Pointer, Loaders, Multi Step Loader, Image Generation Loader, ASCII Art, Pixelated Canvas, Webcam Pixel Grid, Chromatic Image, Liquid Glass, and Images Badge.

## Follow the component rules

- Use Aceternity for heroes, showcases, and marketing-style surfaces first, following the December 2026 UI kit research that places Aceternity and Magic UI as polish on top of a plainer component base.

- Keep data-heavy product UI, such as tables, forms, and dashboards, on the plain scaffold components and a UI kit starter pack, with Aceternity accents only.

- Run one animated background per view, because two moving backgrounds plus animated cards reads as noise and costs performance.

- Keep animated backgrounds behind content with a scrim or gradient overlay wherever text crosses them, and fade the background out at section edges with a mask.

- Slow every background down from its demo settings, cut particle counts on Sparkles, Vortex, and Wavy Background, and pause or simplify canvas effects on mobile widths.

- Respect `prefers-reduced-motion` in every space by stopping background animation and entrance motion for users who set it, following the pattern shipped spaces already use.

- Check that text over any animated background still meets the contrast minimums in both light and dark modes after the scrim is applied.

## Animate custom components with Motion

- Build custom animated components on the Motion package, imported from `motion/react`, which is the same library Aceternity components use internally.

- Treat Motion in spaces as unverified until a build actually ships it, and fall back to CSS transitions with the same durations and easings when the package is absent.

- Reuse one set of motion tokens in every custom component: durations of 0.2 seconds for micro-interactions, 0.3 for entrances, and 0.5 for large reveals.

- Reuse two easings only: the standard ease with control points 0.22, 1, 0.36, 1 for entrances, and ease-in-out for state changes.

- Reuse two spring configs only: a snappy spring at stiffness 300 and damping 30 for hovers and chips, and a gentle spring at stiffness 120 and damping 20 for cards and panels.

- Animate entrances with an initial state of opacity 0 and a 16px rise, animating to full opacity and no offset, staggered by 0.05 to 0.08 seconds across siblings.

- Add hover and tap states with the whileHover and whileTap props, keeping scale changes between 1.02 and 0.98 so controls feel responsive without jumping.

- Trigger scroll reveals with whileInView and a viewport setting that fires once, so sections settle as they arrive instead of replaying on every scroll pass.

- Use the layout prop and shared layout animation for elements that move between states, such as expanding cards, tab indicators, and reordering lists.

- Wrap conditional elements in AnimatePresence so exits finish before entrances start, and give every exiting element a shorter duration than its entrance.

- Read the reduced-motion setting with the useReducedMotion hook from Motion and swap transforms for plain opacity fades when it is on, alongside the CSS media query that covers the Aceternity pieces.

## Keep text readable

- Hold body text to a contrast ratio of at least 4.5 to 1 against whatever sits behind it, including animated backgrounds at their brightest frame.

- Place a scrim, meaning a solid or gradient overlay at 40 to 70 percent opacity in the background color, between any animated background and the text that crosses it.

- Keep display headings at a contrast ratio of at least 3 to 1, and never set body copy in the accent color unless that pair has passed the contrast check.

- Keep line height at 1.5 for body text and 1.1 to 1.25 for display headings, and add letter spacing only to small caps and mono labels.

- Limit a text block to about 65 characters per line on desktop and let it run full width on phone, where the screen sets the measure.

- Verify readability in light mode and dark mode separately, because the dark variant needs its own scrim strength and its own contrast pass.

## Design responsively

- Design mobile first: lay out the phone view as a single column, then add columns and width at larger breakpoints.

- Use the Tailwind breakpoints as the shared language: sm at 640px, md at 768px, lg at 1024px, xl at 1280px, and 2xl at 1536px.

- Design and check the desktop view at 1920 by 1080, which is the default desktop viewport for every space.

- Define an ultrawide breakpoint at 2560px and up by adding a custom breakpoint token in `@theme`, for example `--breakpoint-uw: 160rem`, so ultrawide classes sit beside the standard ones.

- Cap page content at a max width of 1600px and center it at every wider viewport, so content never stretches edge to edge on an ultrawide monitor such as 3440 by 1440.

- Keep the main content column between 1280 and 1440px at the 1920px desktop width, and let backgrounds, not content, fill the remaining space.

- Allow one wider grid only at the ultrawide breakpoint, such as moving a card grid from three columns to four, and change nothing else there.

- Reflow grids and card rows to one column on phone, two on tablet widths, and the full column count on desktop, using the spacing scale for gaps at every size.

- Collapse navigation to a compact bar or the Floating Dock on phone widths, and keep every nav target reachable with one hand.

- Size touch targets to at least 44px tall on phone widths, including nav items, chips, and icon buttons.

- Scale display type with the viewport using clamp, for example a hero heading that runs from 34px on phone to 56px at desktop, while body text stays at 16px at every width.

- Keep animated backgrounds full-bleed with cover behavior at every width, so they scale to 2560px and beyond without visible tiling, seams, or cutoff edges.

- Prefer gradient, SVG, and canvas backgrounds over raster images for that reason, and check any raster background at ultrawide before shipping it.

- Pin background layers behind content with absolute positioning and a lower stacking order, and clip overflow on the section so a moving background can never push the layout wider than the screen.

## Build the demo showcase space

- Build a real demo space with this skill the first time the skill is used, right after the stack setup, before building any space the user actually needs.

- Build the demo as a fullstack space on the same stack as real work: React, Tailwind CSS v4, the Aceternity components, the palette, and the fonts.

- Treat the demo as the acceptance test for the stack: if the Aceternity components render, the fonts load, and the animations run there, the stack works, and if any piece fails, fix the setup before promising it in a real space.

- Include a hero running one animated background with a Text Generate Effect headline, so the background and text treatments are visible in the first screen.

- Include a background gallery section that swaps between at least three animated backgrounds, such as Aurora Background, Background Beams, and Vortex, behind the same content.

- Include a component row with a Bento Grid, a set of Card Hover Effect or Card Spotlight cards, and one marquee or testimonial component.

- Include a palette section that shows the five palette colors as swatches with their hex values and their assigned roles.

- Include a type and spacing section that shows the display font, the body font, the type scale, and the standard section, card, and gap spacing in use.

- Include at least one custom component animated with Motion, such as an expanding card or a scroll-revealed panel, sitting beside the Aceternity components so both motion routes are demonstrated live.

- Include a working light mode and dark mode toggle that swaps the theme variables live, and check the contrast of both modes while it is on screen.

- Include a style switcher that applies each of the five presets live by swapping the palette, fonts, radius, and background treatment, so the user can preview every preset in one place.

- Inspect the finished demo at a phone width, at 1920 by 1080, and at an ultrawide width before showing it as done, and fix overflow, stretched content, and background cutoff at whichever width shows them.

- Say plainly which widths were actually rendered during inspection when a width cannot be rendered, rather than claiming a check that did not happen.

- Keep the demo as the copyable example afterwards: start new spaces from the demo structure and swap the content, palette, and preset.

## Follow the worked example structure

- Open with a hero: the preset animated background, a Text Generate Effect headline in the display font, one line of body copy capped at 65 characters, and one primary action with a Moving Border or the accent treatment.

- Follow with a Bento Grid feature section on the surface color, with card padding of 24px and gaps of 24px from the spacing scale.

- Add one animated band, such as Infinite Moving Cards or a Sparkles divider, between content sections rather than inside them.

- Close with a call to action over Vortex or Aurora Background, with a scrim behind the text and the accent on the single action.

- Hold the whole page inside the 1600px content cap, with section padding of 96px on desktop and 40px on phone, in both light and dark modes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Aceternity UI](https://ui.aceternity.com/) for the component catalog, per-component source, and the licence. Copy component code from each component page and check the licence page before using Pro material.

- [Coolors](https://coolors.co/) for generating, locking, and exporting palettes, exploring trending palettes, and running the contrast checker. Carry the five exported hex values into the build request.

- [Google Fonts](https://fonts.google.com/) for picking display and body pairings and copying the exact family names and weights for the font URL.

## Alternatives for better results

- Build the space from the demo showcase structure when one exists, because a proven structure beats a fresh layout for consistency across spaces.

- Reuse a UI kit starter pack for the plain component base, forms, and data UI, and reserve this skill for the visual layer on top.

- Ask for a palette from an image the user loves through the Coolors Image Picker when a spacebar session keeps missing the mood.

- Drop to a static space with recreated CSS effects when the space is a one-off page that will never change, and save the full stack for spaces that will grow.

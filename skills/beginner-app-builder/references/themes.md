# Theme References

Pick one theme per app and apply it everywhere. Each theme lists colors as hex codes, fonts by their Google Fonts names, and the layout and motion rules that make the theme read correctly. Load fonts from Google Fonts and set the palette as CSS variables or Tailwind theme values before building screens.

## Super premium luxury

- Think of the websites of houses like Cartier, Rolls-Royce, and Aman hotels. Quiet, expensive, and restrained, with nothing on screen that does not earn its place.

- Build the palette on near black #0A0A0A or deep charcoal #141414, ivory #F5F0E8 for light surfaces, and one metal accent only, either champagne gold #C6A15B or muted brass #B08D57.

- Set headlines in Playfair Display or Cormorant Garamond and body text in Inter or Jost, with uppercase micro labels spaced wide using letter spacing around 0.2em.

- Use very generous whitespace, hairline dividers in the accent at low opacity, and photography or product imagery as the main visual event on every screen.

- Keep motion slow and barely there, with fades and gentle rises over 600ms or longer, and avoid bright colors, heavy shadows, badges, and anything that looks like a sale sticker.

## Video game

- Think of esports broadcasts and AAA game menus. Dark, loud, high contrast, and built around stats, ranks, and rewards.

- Build the palette on a deep base such as #0B0E1A or #10131F, one neon accent such as cyan #00E5FF or acid green #A6FF00, and one hot secondary such as magenta #FF2E88 used sparingly.

- Set display type in Orbitron or Chakra Petch and body text in Rajdhani or Inter, with big bold numbers wherever the app shows scores, prices, or progress.

- Cut corners with clip-path angles instead of rounding them, frame panels with thin glowing borders and corner brackets in the style of a game HUD, and layer faint grid or scanline backgrounds behind content.

- Color code rarity or status the way games do, running grey for common, blue for rare, purple for epic, and gold for legendary.

- Keep motion fast and snappy at 150 to 300ms, with animated counters and progress bars, and give buttons a pressed or charged feeling rather than a soft fade.

## Neobrutalism

- Think of Gumroad and Figma community pages. Raw, flat, and confident, with thick black outlines and colors that clash on purpose.

- Build the palette on white #FFFFFF or warm cream #FFF6E9, pure black #000000 for every border and shadow, and two or three loud flat accents chosen from yellow #FFDC58, pink #FF90E8, blue #88AAEE, and green #7FBC8A.

- Set type in Archivo Black or Space Grotesk for headlines and Space Grotesk or Lexend Mega for body, at heavy weights and large sizes.

- Give every card, button, and input a solid black border of 2 to 3px, a hard offset shadow with no blur such as 4px 4px 0 #000000, and square or barely rounded corners.

- Use flat color only, with no gradients and no soft shadows anywhere, and make hover states physical, so the element moves toward its shadow and the shadow shrinks, like pressing a sticker down.

## Bento

- Think of Apple keynote slides and modern SaaS home pages built as a grid of rounded tiles, where the whole product explains itself in one screen of boxes.

- Build the palette on a soft neutral ground such as #F5F5F7 for light mode or #1D1D1F for dark mode, white or near black cards, and one brand accent, with muted pastel tints allowed to differ per card.

- Set all type in Inter at relaxed sizes, with one short headline and a few lines of supporting text per card at most.

- Lay the page out as a grid of rectangles with corner radius between 20 and 28px, mixing card sizes such as wide 2 by 1 tiles beside square 1 by 1 tiles, with even gaps around 16 to 24px.

- Give each card exactly one idea and one visual, such as a single icon, a small chart, one photo, or one short video loop, and keep cards readable in about five seconds each.

- Use soft low shadows and a subtle hover lift, and resist filling empty cards with extra text. An airy half empty card is correct for this theme.

## 3D animated

- Think of award winning product sites where a real time 3D object floats in the hero and the page feels like a place instead of a document.

- Build the palette on a deep gradient ground running from violet black #14101F to black, glass panels in white at 8 to 12 percent opacity with backdrop blur, and one gradient accent running from violet #7C3AED to cyan #06B6D4.

- Set display type in Space Grotesk or Sora and body text in Inter, large and light against the dark ground.

- Build the 3D with React Three Fiber or an embedded Spline scene, keep it to the hero and one or two key sections, and let it rotate slowly on its own and respond a little to the mouse or scroll.

- Add parallax layers on scroll, a soft glow under floating objects, and glass cards for content that sits over the scene.

- Protect speed and access while doing it. Cap the render resolution, pause the scene when it is off screen, ship a still image as a fallback, and honor prefers-reduced-motion by swapping the scene for that still image.

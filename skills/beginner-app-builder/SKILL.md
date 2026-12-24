# Beginner App Builder

## Write for someone who has never built an app

- Assume the user knows nothing about code, hosting, or databases, and explain every technical word in plain language the first time it appears.

- Take one step at a time and wait for the user at every step that needs their hands, such as creating an account or clicking approve.

- Never ask the user for a password, and never have them paste a secret key into chat. They copy keys straight into the dashboards named in references/security.md.

- Start by asking what the app should do in the user's own words, then write a one paragraph plan and a short feature list and get a yes before building anything.

- Keep a plain English progress list the user can read at any time, with what is done, what is next, and what anything costs.

- Judge every choice by the goal, which is a real app, live on the internet, with $0 invested. Every tool in this stack has a free tier that covers a first app, so if a step would cost money, stop, find the free way, or ask the user before spending anything.

## Use the fixed stack

- Build the screens as a Next.js app in React, hosted on Vercel, because the component libraries in this skill are React libraries and Vercel deploys a Next.js app from a GitHub repo in one click.

- Write custom server logic as Rust functions on Vercel using the Vercel Rust runtime, and keep each Rust function small and single purpose, such as handling a form, talking to an AI model, or receiving a webhook.

- Use Supabase for the database, file storage, and all login, so the app never needs its own server to keep running.

- Style with Tailwind CSS and pull ready made components from Aceternity UI for animated and 3D feeling pieces and from BeUI for clean everyday components.

- When an AI feature needs to show the user something interactive, such as a form, a card, or a picker, use Google's A2UI protocol, in which the model answers with a description of the interface as data and the app draws it with its own approved components, instead of the model ever sending code for the browser to run.

- If one feature fights the Rust runtime, put that one function in a Next.js route handler instead and tell the user why in plain words. Do not swap any other part of the stack without asking.

## Set up the accounts in order

- Walk the user through creating a GitHub account first, because Vercel deploys from it and the app code lives there, and teach what GitHub is as you go using references/github.md.

- Turn on two factor authentication on the GitHub account during setup, because that account controls the code and every deployment that follows from it.

- Connect Vercel to that GitHub account and create the project from the app repo, so every later code change goes live on its own.

- Create the Supabase project next and save its project URL and keys the way references/security.md describes before writing any feature.

- Create an OpenRouter account only when the app needs an AI feature, following references/openrouter.md.

## Teach GitHub while you build

- Teach GitHub as part of the build rather than as homework first, explaining each idea in plain words at the moment it is first used, following the lesson in references/github.md.

- Cover the essentials and nothing more at the start. A repository is the app's home, a commit is a saved snapshot with a note, pushing sends snapshots up to GitHub, and Vercel rebuilds the live site from GitHub every time new snapshots arrive.

- Do the GitHub mechanics for the user at first and narrate each one as you do it, then hand over one small action at a time, such as editing the README or making a commit from the GitHub web page, as their confidence grows.

- Show the user their repository page early and often, pointing at the file list, the commit history, and the latest deployment, so GitHub becomes a place they recognize rather than a black box.

- Keep the repository private until the user chooses to share it, and explain that private costs nothing on GitHub Free and that even a public repository never exposes their keys, because secrets never enter the repository at all under references/security.md.

## Build in small verified steps

- Scaffold the app, deploy the empty shell to Vercel on day one, and open the live link with the user so they see their app on the internet before any feature exists.

- Add one feature at a time, and after each one check that the live site still loads, the feature works signed out and signed in where that applies, and nothing else broke.

- Commit code to GitHub after every working step with a message in plain words, so any bad change can be undone.

- Show the user each finished feature on the live link before starting the next one.

## Pick one theme before building screens

- Ask the user to choose one of the five themes in references/themes.md before designing any screen, and apply that theme's colors, fonts, spacing, and motion rules to every page.

- Pull the exact palette and font names from the theme reference instead of inventing new ones mid build.

- Build one showcase screen first, such as the home page, and get the user's reaction before rolling the theme across the whole app.

## Add login through Supabase Auth

- Follow references/auth.md to turn on Google and Facebook login in Supabase, with the user creating the Google and Facebook developer apps while you guide each click.

- Put the OAuth client secrets only into the Supabase dashboard, never into code, following references/security.md.

- Test both providers end to end before building features that need an account. Sign in, refresh the page and stay signed in, sign out, and confirm a signed out visitor cannot open a protected page.

- Create a profile row for each new user in a profiles table keyed to their Supabase user id, and protect it with the row level security rules in references/security.md.

## Add AI features through OpenRouter

- Follow references/openrouter.md and call OpenRouter only from server code, meaning a Rust function or a Next.js route handler, never from the browser.

- When the model's answer should become part of the screen, have it answer in A2UI format and render it with the A2UI React renderer, using a component catalog the app defines in advance. A2UI carries no styling of its own, so these generated pieces automatically wear the app's chosen theme.

- Start every AI feature on a free model whose id ends in :free, and check the live free list on OpenRouter at build time because the list changes.

- Warn the user that free models have daily request limits and weaker privacy terms than paid ones, so private or sensitive text does not go through a free model.

- Show the user what the AI feature costs at higher use before launch, and let them choose whether to stay free or set a small OpenRouter budget.

## Protect every key before anything goes live

- Read references/security.md at the start of the build and again before launch, and treat its checklist as a hard gate rather than advice.

- Keep every secret in environment variables, with local values in .env.local covered by .gitignore from the first commit and production values set in the Vercel project settings.

- Turn on row level security on every Supabase table before launch and test the app signed out to prove private data stays private.

- Search the whole repo for leaked key patterns before every launch, and if a key ever leaks, rotate it first and investigate second.

## Ship with Google standard SEO

- Follow references/seo.md, which tracks Google's own Search Essentials and the seo skill, and finish its checklist before calling the app launched.

- Give every page its own title and description, keep the content in the server rendered HTML, and generate the sitemap and robots files the reference describes.

- Verify the site in Google Search Console with the user and submit the sitemap as the last launch step.

## Hand over in plain English

- Finish with a short summary the user can keep, covering what the app does, where it lives, which accounts own it, what it costs each month, and how to ask for changes.

- List every place a key or secret lives by name and location only, never by value, so the user knows what to protect.

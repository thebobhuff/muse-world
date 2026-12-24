# Protecting Keys and Secrets

An exposed key is the most common way a beginner app gets hijacked. A leaked database key lets a stranger read or delete every user's data, and a leaked AI key lets them run up a bill in the owner's name. Treat this file as a hard gate at the start of the build and again before launch.

## Know which keys exist and what each one may touch

- The Supabase project URL is public and safe to show anywhere, because it only says where the project lives.

- The Supabase anon key is designed to appear in browser code, and it is safe only because row level security decides what it may read or write. Without row level security on, this key is an open door, so the two always go together.

- The Supabase service role key bypasses row level security and can read, change, and delete everything in the database. It belongs only in server code such as a Rust function or a Next.js route handler, and it never appears in browser code, in a mobile app, or in Git.

- The OpenRouter API key spends the owner's money or free quota, so it also lives only in server code and is called from there, never from the browser.

- The Google and Facebook OAuth client secrets live only inside the Supabase dashboard under Authentication and Providers. They never go into code at all.

- The Supabase database password belongs in the owner's password manager and nowhere else, including never in a connection string committed to the repo.

## Store every secret the same safe way

- Put local secrets in a file named .env.local in the project root, and add .env.local and every other .env file to .gitignore in the very first commit, before any key exists.

- Set the same variables in the Vercel project under Settings and Environment Variables for production, because Vercel does not read the local file.

- Name variables clearly, such as SUPABASE_SERVICE_ROLE_KEY and OPENROUTER_API_KEY, and mark anything the browser may see with the NEXT_PUBLIC_ prefix only when it is genuinely public, which in this stack means only the Supabase URL and anon key.

- Never paste a key into chat, a code comment, a screenshot, a doc, or a commit message. The user copies keys directly from one dashboard into another.

## Lock the database with row level security

- Turn on row level security for every table in Supabase before the app holds real user data, with no exceptions for small or temporary tables.

- Write policies that scope rows to their owner, so a signed in user can read and change only rows where the row's user id matches their own id from auth.uid().

- Make storage buckets private by default and serve files through signed URLs or policies, rather than public buckets, unless the file is meant to be public like a product photo.

- Test the lock before launch by opening the app signed out and trying to reach a protected page and its data, then signing in as a second test user and confirming the first user's data is invisible.

## Check before every launch

- Search the whole repo and its history for the strings service_role, sk-or-, OPENROUTER, client_secret, and eyJ, and confirm none of them appear outside .env.local.

- Confirm .gitignore covers the env files and that no env file was ever committed. If one was, treat every key in it as leaked.

- Confirm in Vercel that production environment variables are set and that no secret is typed into build settings, redirects, or headers where visitors could see it.

- Confirm row level security shows as enabled on every table in the Supabase dashboard, and that the service role key appears in no file the browser downloads.

## When a key leaks

- Rotate the key first, in the dashboard that issued it, before investigating anything. A rotated key makes the leaked copy useless within minutes.

- Then find where it leaked, remove it, and check the affected service for strange use, such as unknown database rows or unexpected OpenRouter charges.

- Tell the user plainly what leaked, what it could have touched, and what was done, in the same conversation where the leak was found.

# Login With Supabase Auth, Google, and Facebook

Supabase Auth runs the whole login system, so the app never stores passwords itself. Users sign in with Google or Facebook, Supabase confirms who they are with that provider, and the app receives a signed in session. The user creates the two provider apps while Muse guides each click, because those accounts must belong to the user.

## Set the app addresses in Supabase first

- Open the Supabase project, go to Authentication and then URL Configuration, and set the Site URL to the production address of the app, such as the Vercel domain.

- Add every address the app is reached at to the redirect allow list, including http://localhost:3000 for local testing and the production domain, each ending in the path the app uses to finish login, commonly /auth/callback.

- Remember the project's own callback address, which looks like https://your-project-ref.supabase.co/auth/v1/callback. Both Google and Facebook need this exact address, because the providers send users back to Supabase, not to the app.

## Turn on Google login

- In Google Cloud Console, create a project for the app, open the OAuth consent screen, choose External, and fill in the app name and the user's support email.

- Create an OAuth client ID of type Web application, and paste the Supabase callback address from above into its authorized redirect URIs.

- Copy the client ID and client secret from Google into Supabase under Authentication, Providers, Google, and switch the provider on. The secret goes only into that dashboard field, per references/security.md.

- Publish the consent screen out of testing mode when real users need it, because testing mode limits sign in to listed test users.

## Turn on Facebook login

- In Meta for Developers, create an app, add the Facebook Login product, and open its settings.

- Paste the same Supabase callback address into the Valid OAuth Redirect URIs field and save.

- Copy the App ID and App Secret from the Meta app settings into Supabase under Authentication, Providers, Facebook, and switch the provider on.

- Move the Meta app from Development mode to Live mode before launch, because Development mode only lets people with a role on the app sign in.

## Wire the app to Supabase

- Create one Supabase client for browser code using only the project URL and anon key, and keep any service role client in server code only.

- Start login from a button that calls signInWithOAuth with the provider name, either google or facebook, and a redirectTo pointing at the app's callback path.

- Build the callback route so it exchanges the returned code for a session and then sends the user to the page they wanted, and show a plain friendly error if login fails or is cancelled.

- Check the session on the server for any page or Rust function that touches private data, and send signed out visitors to the login page instead of trusting the browser to hide things.

- Add a profiles table keyed to the Supabase user id, create a row for each new user at first sign in, and protect it with the row level security rules in references/security.md.

- Give every signed in page a visible sign out action that calls signOut and returns the user to a public page.

## Test before building on top of it

- Sign in with Google and confirm the user appears under Authentication and Users in Supabase.

- Sign in with Facebook the same way, ideally with a different test account, and confirm both providers land in the same app experience.

- Refresh the page while signed in and confirm the session survives, then sign out and confirm protected pages refuse to open.

- Open the app in a private window, try to reach a protected page and its data directly, and confirm nothing private loads.

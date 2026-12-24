# GitHub, Explained for a First Time App Builder

GitHub is a website that stores an app's code, remembers every version of it, and acts as the app's home base. In this stack it is also the trigger for going live, because Vercel watches the GitHub repository and rebuilds the public site every time new code arrives. GitHub Free covers everything in this file at $0, including private repositories.

## The five words that explain almost everything

- A repository, usually shortened to repo, is the project's folder on GitHub. It holds the code, the images, and the plain English README that says what the app is, all in one place with one web address.

- A commit is a saved snapshot of the whole project at one moment, with a short message saying what changed, such as "add the login page". The list of commits is the app's history, and it is why mistakes are survivable.

- Pushing means sending new commits from a computer up to GitHub, and pulling means bringing commits down. In this stack most work happens where Muse can push directly, so the user's job is understanding the words rather than typing the commands.

- A branch is a side copy of the project where a change can be tried safely. If the try works, it merges back into the main branch, and if it fails, the branch is deleted and the live app never noticed.

- The main branch is the version Vercel treats as real. Whatever lands on main is what the world sees, which is why changes are checked before they merge.

## The loop the app lives by

- Someone improves the code, the change is committed with a message in plain words, and the commit is pushed to GitHub.

- Vercel sees the push, builds the app again, and puts the new version live at the same address, usually within a minute or two.

- The builder opens the live link and checks the change the way a visitor would, and only then moves on to the next feature.

- Teach the user to say the loop out loud in their own words once, because every later problem gets explained with these same words. The code changed, the commit did not push, or the deploy failed are three different problems with three different fixes.

## Reading the repository page

- The file list on the front page is the current state of the project, and clicking a file shows its contents and its own history.

- The commits view, reached from the clock icon or the commit count, shows who changed what and when, newest first.

- The green check or red cross beside a commit shows whether the automatic checks and the Vercel build passed, and clicking through leads to the deployment and its address.

- Issues are the project's to do list and notebook. Teach the user to ask for new ideas and bugs to be written as issues, so nothing about their app lives only in a chat thread.

## Undoing without fear

- Any commit can be reverted, which creates a new commit that cancels the old one, so history stays honest and the app returns to how it was.

- Because every version is kept, the rule is to commit early and often in small steps. A broken app is then minutes from the last good version instead of lost.

## Keeping the account safe

- Turn on two factor authentication in the GitHub settings during setup, because this account controls the code, the deployments, and the connections to Vercel and Supabase.

- Never commit a key, a password, or an env file. The .gitignore rules in references/security.md exist to stop this by default, and a secret that reaches GitHub must be treated as leaked and rotated even if the repository is private.

- Keep the repository private while the app is young. Private is free, and switching to public later, when the user wants to show the code or invite help, is a single setting.

- Write the README in plain words with what the app does, its live address, and how to ask for changes. Future helpers, human or AI, start there.

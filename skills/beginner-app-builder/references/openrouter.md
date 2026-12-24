# AI Features Through OpenRouter

OpenRouter is one doorway to many AI models behind a single API key and a single bill, which makes it the right default for a beginner app. Its free models cost nothing and are strong enough for prototypes and light real use, so every AI feature in this stack starts free and only spends money when the user chooses.

## Set it up

- Guide the user to create an account at openrouter.ai and create an API key under Keys, then store that key as the OPENROUTER_API_KEY environment variable following references/security.md. The key never appears in browser code or in the repo.

- Call the API only from server code, meaning a Rust function on Vercel or a Next.js route handler, at https://openrouter.ai/api/v1/chat/completions. The request format matches the OpenAI chat format, with a model field, a messages list, and the key sent as a bearer token.

- Send the optional HTTP-Referer and X-Title headers naming the app, because OpenRouter uses them to show the app in its activity and rankings pages.

## Choose a free model

- Open the models list at openrouter.ai/models filtered to free pricing at build time, because free models arrive and leave often and any fixed list goes stale.

- Pick a model whose id ends in :free from a known maker such as Meta Llama, DeepSeek, Google Gemma, or Mistral, with a context window large enough for the feature, and write the chosen id into the project notes so the build is reproducible.

- Name a second free model as a fallback and retry on it when the first is busy, because free models rate limit and occasionally refuse requests at peak times.

- Expect free tier limits on requests per minute and per day, and design the feature to fail gracefully with a friendly message rather than an error page when a limit hits.

## Protect the user and the budget

- Treat free models as a public channel. Their providers may keep or train on prompts under their own terms, so never send passwords, private customer data, health details, or anything the user would not post publicly through a free model.

- Validate and cap what the app sends and returns, with a maximum input length and a maximum response length, so one bad request cannot burn the whole day of quota.

- Before launch, show the user the paid price of the same model family and what the feature would cost at ten, a hundred, and a thousand uses a day, and let them pick between staying on free models or setting a small monthly OpenRouter limit.

- When the app graduates to a paid model, set a spending limit on the OpenRouter key itself, so a bug or a busy day cannot produce a surprise bill.

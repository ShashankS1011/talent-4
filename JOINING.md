# How to add yourself

## Who can join

All four are required. An automated check tests them on every pull request, and the maintainer confirms them before merging.

1. **You have shipped work in cryptuon.** At least one of your pull requests has been merged in a public [cryptuon](https://github.com/cryptuon) repository.
2. **Your GitHub profile is complete.** It has a display name and a bio, plus at least one of: location, company, website, or a linked social account. Edit it at [github.com/settings/profile](https://github.com/settings/profile).
3. **You have a proper profile picture.** A photo or image you uploaded yourself, not GitHub's default generated pattern.
4. **Your account is in good standing** on GitHub and in our projects. The check looks your account up in GitHub's public user search; accounts GitHub has flagged or suspended don't appear there and can't be listed.

Not there yet? Pick a [good first issue](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22&type=issues), and come back once your pull request has merged. The more of your work people can read, the stronger your page.

Adding a page doesn't give you access to any repository or make you a member of the cryptuon organisation. Contributors are credited on the contributor wall on the [cryptuon profile](https://github.com/cryptuon) whether or not they have a page here.

## Steps

1. Copy [`TEMPLATE.md`](TEMPLATE.md) to `people/<your-github-username>.md` (lower case, exactly your username).
2. Fill it in for someone deciding whether to hire you: what you can do for them, the evidence, how to reach you.
3. Open a pull request that adds only that one file. The check runs automatically; for a first-time contributor it may wait for the maintainer to start it.
4. The maintainer reviews and merges it, or asks for changes.

Keep your availability current: when you take a job or free up, open a pull request that edits your page. To leave, delete your file in a pull request.

## Pick your tracks

Tracks are the kinds of work people get hired for, and each one has a `track:` label on issues across cryptuon (see [ways to contribute](https://github.com/cryptuon/.github/blob/main/notes/contributing-paths.md)). List one to three in the optional `tracks:` field, comma-separated, and you'll appear under them in the "Browse by track" table in the [README](README.md), which is where employers posting a role for a track will look. Already listed? Open a pull request that adds a `tracks:` line to your page. Pick tracks your merged work shows; leave the field out if none fit.

| `tracks:` value | Track |
|---|---|
| `solana-programs` | Solana program engineer |
| `evm-protocol` | EVM and protocol engineer |
| `compilers` | Compiler and language engineer |
| `ai-agents` | AI agent engineer |
| `trading` | Prediction-market and trading engineer |
| `security` | Validator and security engineer |
| `data-infra` | Data and infrastructure engineer |
| `devrel` | Developer advocate and technical writer |

## Rules for a page

- One page per person, and you may only add or change your own. `github:` must be your username, and the file name must match it.
- Up to 300 words, factual. No superlatives about yourself or others, no claims about clients or employers you can't share publicly, nothing confidential.
- Links: up to three `https://` links (your site, LinkedIn, Google Scholar, a booking page and so on). No email addresses or phone numbers in the page (they attract scrapers; link a contact page instead), and no referral, affiliate, tracking or shortened links.
- You may state rates or say "rates on request".
- `tracks:` is optional: one to three of the values above, each listed once. Any other value fails the check.
- Link at least one of your merged cryptuon pull requests.
- No token, coin or NFT promotion, presales, airdrops, wallet addresses, trading signals or anything that reads as investment advice.

The maintainer may edit for format, decline a page, or remove one that no longer meets these rules (for example if the account is suspended or flagged by GitHub, or the availability is badly out of date).

## Hiring for a track

Employers can [post a role](https://github.com/cryptuon/talent/issues/new?template=role.yml) and choose the track it's for. Find people in that track in the "Browse by track" table in the [README](README.md), and read the merged work linked on their pages.

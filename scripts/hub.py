"""Settings for this hub: the organisation whose merged pull requests qualify, and its maintainers."""

ORG = "cryptuon"
MAINTAINERS = {"dipankar"}

# Extra page rules: (regular expression, message, an example the tests expect it to catch).
EXTRA_RULES: list[tuple[str, str, str]] = [
    (r"\b0x[0-9a-f]{40}\b", "remove wallet addresses", "0x" + "ab" * 20),
    (r"\b(pre-?sales?|airdrops?|token sales?|whitelist spots?|buy (?:my|our|the) tokens?)\b",
     "remove token sale, airdrop or investment promotion", "join the presale"),
]

# Contributor tracks: the kinds of work people get hired for. Each has a `track: <slug>` label on issues
# across the org; see https://github.com/cryptuon/.github/blob/main/notes/contributing-paths.md
# A page may list one to three of these slugs in an optional `tracks:` field.
TRACKS: dict[str, str] = {
    "solana-programs": "Solana program engineer",
    "evm-protocol": "EVM and protocol engineer",
    "compilers": "Compiler and language engineer",
    "ai-agents": "AI agent engineer",
    "trading": "Prediction-market and trading engineer",
    "security": "Validator and security engineer",
    "data-infra": "Data and infrastructure engineer",
    "devrel": "Developer advocate and technical writer",
}
MAX_TRACKS = 3
TRACKS_DOC = "https://github.com/cryptuon/.github/blob/main/notes/contributing-paths.md"

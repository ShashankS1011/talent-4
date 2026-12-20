"""Settings for this hub: the organisation whose merged pull requests qualify, and its maintainers."""

ORG = "cryptuon"
MAINTAINERS = {"dipankar"}

# Extra page rules: (regular expression, message, an example the tests expect it to catch).
EXTRA_RULES: list[tuple[str, str, str]] = [
    (r"\b0x[0-9a-f]{40}\b", "remove wallet addresses", "0x" + "ab" * 20),
    (r"\b(pre-?sales?|airdrops?|token sales?|whitelist spots?|buy (?:my|our|the) tokens?)\b",
     "remove token sale, airdrop or investment promotion", "join the presale"),
]

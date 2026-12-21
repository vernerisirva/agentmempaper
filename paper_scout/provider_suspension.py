"""Providers the owner has suspended for Paper Scout.

On 21 December 2026 the owner suspended every Paper Scout use of the OpenAI API.
Until the owner explicitly authorizes resumption, no Paper Scout code may
reserve, send or poll an OpenAI request, whatever its model, purpose or size. Only a reviewed change that
removes the provider from SUSPENDED ends the suspension.

A suspended provider's effective allowance is zero. Its accounting ceiling in
provider_budget.LIMIT is unchanged, so that an earlier hold can still settle
and a disputed call still counts in full. None of it moves to another provider.
"""
from urllib.parse import urlsplit

SUSPENDED = frozenset({"openai"})
_DOMAINS = {"openai": "openai.com"}


class ProviderSuspended(RuntimeError):
    """Local refusal before a credential is read or a connection is opened."""


def suspended(provider):
    return provider in SUSPENDED


def check(provider):
    if provider in SUSPENDED:
        raise ProviderSuspended(provider + "_suspended")


def provider_of(url):
    host = urlsplit(url).hostname or ""
    try:
        # Resolve full-width letters and other dot forms as DNS would.
        host = host.encode("idna").decode("ascii")
    except UnicodeError:
        pass  # Not resolvable, so no connection can open either.
    host = host.lower().rstrip(".")
    for provider, domain in _DOMAINS.items():
        if host == domain or host.endswith("." + domain):
            return provider
    return None

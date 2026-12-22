class ProviderError(RuntimeError):
    """Base exception for provider failures."""


class ProviderConfigurationError(ProviderError):
    """Raised when a provider or required setting is invalid."""


class ProviderUnavailableError(ProviderError):
    """Raised for provider timeout, outage, quota, or transient failure."""

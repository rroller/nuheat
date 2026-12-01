"""Load NuHeat through Home Assistant's custom integration loader."""

import pytest


@pytest.fixture(autouse=True)
def _enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Enable loading custom integrations for this test suite."""

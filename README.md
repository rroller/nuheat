# NuHeat for Home Assistant

Control North American NuHeat Signature thermostats through the Chemelex NuHeat OpenAPI. The integration discovers thermostats on the linked account and exposes them as Home Assistant climate entities with temperature controls, Heat and Auto modes, Standby, and Run Schedule, Temporary Hold, and Permanent Hold presets.

[![Open in Home Assistant](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=rroller&repository=nuheat&category=integration)

## Install

1. In Marketplace, open **Settings → Marketplace → Add from link** and enter `https://github.com/rroller/nuheat`. In legacy HACS, open **Custom repositories**, enter the same URL, and select **Integration**.
2. Install **NuHeat** and restart Home Assistant. Marketplace asks you to confirm the replacement of the built-in NuHeat integration because this package uses the same domain.

The integration requires Home Assistant 2026.10.0 or later. The built-in Marketplace is available starting with Home Assistant 2026.11.

## Link your account

1. Use the **Request access to the API** link in the [Chemelex NuHeat OpenAPI documentation](https://api.nam.mynuheat.com/) to obtain an OAuth client ID and secret. Ask Chemelex for Authorization Code with PKCE (S256), refresh-token access, and the scopes `openid openapi offline_access`. Register `https://my.home-assistant.io/redirect/oauth` as the redirect URI. If My Home Assistant is disabled, register the exact Home Assistant base URL you use for setup followed by `/auth/external/callback`.
2. In **Settings → Devices & services**, open the three-dot menu and select **Application credentials**. Add credentials for **NuHeat**.
3. For a new setup, select **Add integration → NuHeat** and sign in at NuHeat. For an existing NuHeat setup, create a Home Assistant backup, then use the existing entry’s reauthentication prompt. Leave the existing entry in place. The migration validates that the thermostat belongs to the linked account before updating its config entry and preserving its entity and device identities.

A NuHeat account login and a Chemelex-issued OAuth client are both required. The custom integration uses your local Application Credentials.

## Thermostat controls

- **Auto** and **Run Schedule** return control to the thermostat’s schedule.
- **Temporary Hold** and **Permanent Hold** override the schedule according to the selected preset.
- **Off** puts the thermostat in frost-protected Standby. Turning it on resumes the schedule.

## Development

The test suite uses the official `pytest-homeassistant` harness from the Home Assistant Core 2026.11.3 tag. With Python 3.14.2 or newer and the harness checked out locally, run:

```sh
python -m pip install 'homeassistant==2026.11.3' 'chemelex-nuheat==0.1.4' /path/to/core/packages/pytest-homeassistant
python -c 'import homeassistant; import pytest; raise SystemExit(pytest.main())'
```

## Credits

This project adapts the [Chemelex API v2 work by kilo-WATT and the Home Assistant contributors](https://github.com/home-assistant/core/pull/176586). The upstream license is included in [LICENSE.md](LICENSE.md).

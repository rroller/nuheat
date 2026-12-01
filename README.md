# NuHeat Connect for Home Assistant

Control North American NuHeat Signature thermostats through the Chemelex NuHeat OpenAPI. The integration discovers thermostats on the linked account and exposes them as Home Assistant climate entities with temperature controls, Heat and Auto modes, Standby, and Run Schedule, Temporary Hold, and Permanent Hold presets.

[![Open in Home Assistant](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=rroller&repository=nuheat&category=integration)

## Install

1. In Marketplace, open **Settings → Marketplace → Add from link** and enter `https://github.com/rroller/nuheat`. In legacy HACS, open **Custom repositories**, enter the same URL, and select **Integration**.
2. Install **NuHeat Connect** and restart Home Assistant.

The integration requires Home Assistant 2026.10.0 or later. The built-in Marketplace is available starting with Home Assistant 2026.11.

## Link your account

1. Use the **Request access to the API** link in the [Chemelex NuHeat OpenAPI documentation](https://api.nam.mynuheat.com/) to obtain an OAuth client ID and secret. Ask Chemelex for Authorization Code with PKCE (S256), refresh-token access, and the scopes `openid openapi offline_access`. Register `https://my.home-assistant.io/redirect/oauth` as the redirect URI. If My Home Assistant is disabled, register the exact Home Assistant base URL you use for setup followed by `/auth/external/callback`.
2. In **Settings → Devices & services**, open the three-dot menu and select **Application credentials**. Add credentials for **NuHeat Connect**.
3. Select **Add integration → NuHeat Connect** and sign in at NuHeat.

A NuHeat account login and a Chemelex-issued OAuth client are both required. The custom integration uses your local Application Credentials.

## Move an existing NuHeat setup to NuHeat Connect

Version 2.0 uses the `nuheat_connect` domain. It creates a separate Home Assistant entry from the built-in NuHeat integration and this repository’s 1.x releases.

1. Create a Home Assistant backup and record the entity IDs and areas assigned to your thermostats.
2. If you installed a 1.x release of this repository, remove its old integration entry, uninstall the 1.x package from Marketplace or HACS, and restart Home Assistant. Then install 2.x from the same repository. If you are using only the built-in integration, install NuHeat Connect alongside it and disable the old entry while you verify the new setup.
3. Add Application Credentials for **NuHeat Connect** using the same Chemelex-issued client ID and secret, then link your NuHeat account again.
4. Once the new thermostats appear, restore their areas and update dashboards and automations that reference the old devices. To keep an existing entity ID, free it by renaming or removing the old entity, then assign that ID to the new entity.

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

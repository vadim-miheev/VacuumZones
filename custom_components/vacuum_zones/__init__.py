import homeassistant.helpers.config_validation as cv
import voluptuous as vol
from homeassistant.config_entries import SOURCE_IMPORT, ConfigEntry
from homeassistant.const import CONF_ENTITY_ID
from homeassistant.core import HomeAssistant

DOMAIN = "vacuum_zones"
PLATFORMS = ["vacuum", "binary_sensor"]

CONFIG_SCHEMA = vol.Schema(
    {
        DOMAIN: vol.Schema(
            {
                vol.Required(CONF_ENTITY_ID): cv.entity_id,
                vol.Optional("test_mode", default=False): bool,
                vol.Optional("start_delay", default=10): int,
                vol.Optional("multitask_delay", default=30): int,
                vol.Required("zones"): {
                    cv.string: vol.Schema(
                        {
                            vol.Optional("name"): str,
                            vol.Required("room"): vol.Any(list, int),
                            vol.Optional("cleaning_mode"): str,
                        },
                        extra=vol.ALLOW_EXTRA,
                    )
                },
            }
        )
    },
    extra=vol.ALLOW_EXTRA,
)


async def async_setup(hass: HomeAssistant, config: dict):
    """Set up Vacuum Zones from configuration.yaml.

    The YAML configuration is imported into a config entry. Entities can only
    attach devices when they belong to a config entry, and attaching devices
    without a config entry is deprecated in Home Assistant.
    """
    hass.data.setdefault(DOMAIN, {})

    if DOMAIN not in config:
        return True

    hass.async_create_task(
        hass.config_entries.flow.async_init(
            DOMAIN,
            context={"source": SOURCE_IMPORT},
            data=dict(config[DOMAIN]),
        )
    )

    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Set up Vacuum Zones from a config entry."""
    # Imported here to avoid a circular import: vacuum.py imports DOMAIN
    # from this module.
    from .vacuum import ZoneCoordinator

    config = dict(entry.data)
    coordinator = ZoneCoordinator(
        hass,
        config[CONF_ENTITY_ID],
        test_mode=config.get("test_mode", False),
        start_delay=config.get("start_delay", 10),
        multitask_delay=config.get("multitask_delay", 30),
    )

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {
        "coordinator": coordinator,
        "config": config,
    }

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        entry_data = hass.data.get(DOMAIN, {}).pop(entry.entry_id, None)
        if entry_data:
            entry_data["coordinator"].async_shutdown()
    return unload_ok

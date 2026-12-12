from . import DOMAIN
from .vacuum import ZoneCoordinatorIsPending


async def async_setup_entry(hass, config_entry, async_add_entities):
    """Set up the binary_sensor platform from a config entry."""
    coordinator = hass.data[DOMAIN][config_entry.entry_id]["coordinator"]

    # Create binary sensor for coordinator pending state
    binary_sensor = ZoneCoordinatorIsPending(
        coordinator, coordinator.vacuum_entity_id
    )
    async_add_entities([binary_sensor])

"""Config flow for Vacuum Zones."""

from typing import Any

from homeassistant.config_entries import ConfigFlow
from homeassistant.const import CONF_ENTITY_ID

from . import DOMAIN


class VacuumZonesConfigFlow(ConfigFlow, domain=DOMAIN):
    """Import the YAML configuration into a config entry.

    The integration is still configured via configuration.yaml. YAML support
    is implemented as an import flow, which is the recommended way to keep
    YAML configuration while giving entities a config entry to belong to.
    """

    VERSION = 1

    async def async_step_import(self, import_data: dict[str, Any]):
        """Import configuration.yaml as a config entry."""
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured(updates=import_data)

        return self.async_create_entry(
            title=f"Vacuum Zones ({import_data[CONF_ENTITY_ID]})",
            data=import_data,
        )

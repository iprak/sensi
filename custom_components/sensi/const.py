"""Constants for the Sensi Thermostat component."""

import logging
from typing import Final

CONFIG_REFRESH_TOKEN: Final = "refresh_token"

SENSI_DOMAIN: Final = "sensi"
SENSI_NAME: Final = "Sensi Thermostat"
SENSI_ATTRIBUTION: Final = "Data provided by Sensi"

SENSI_FAN_AUTO: Final = "auto"
SENSI_FAN_ON: Final = "on"
SENSI_FAN_CIRCULATE: Final = "Circulate"

# Absolute limits for circulating fan duty cycle. These are the limits that the Sensi app enforces.
FAN_CIRCULATE_DUTY_CYCLE_MINIMUM: Final = 10
FAN_CIRCULATE_DUTY_CYCLE_MAXIMUM: Final = 100
FAN_CIRCULATE_DUTY_CYCLE_DEFAULT: Final = 10
FAN_CIRCULATE_DUTY_CYCLE_STEP: Final = 5

STORAGE_VERSION: Final = 1
STORAGE_KEY: Final = SENSI_DOMAIN
SENSI_AUTH_RESPONSE: Final = "auth_response"

# Using the same liits as the Sensi app.
TEMPERATURE_UPPER_LIMIT: Final = 99
"""Upper working temperature supported by thermostat."""
TEMPERATURE_LOWER_LIMIT: Final = 45
"""Upper working temperature supported by thermostat."""

# Min and max humidity levels as defined in the mobile app.
DEFAULT_MIN_HUMIDITY: Final = 5
DEFAULT_MAX_HUMIDITY: Final = 50

# Sensi only allows humidity to be changed in steps of 5 or else returns an error.
DEFAULT_HUMIDITY_STEP: Final = 5

LOGGER = logging.getLogger(__package__)

CONFIG_FAN_SUPPORT: Final = "fan_support"
DEFAULT_CONFIG_FAN_SUPPORT: Final = True

CONFIG_AUX_HEATING: Final = "aux_heat"

COORDINATOR_UPDATE_INTERVAL: Final = 30
MAX_CONSECUTIVE_CONNECTION_FAILURES: Final = 1

ATTR_BATTERY_VOLTAGE: Final = "battery_voltage"
ATTR_POWER_STATUS: Final = "power_status"

ATTR_HEAT_STAGE = "hvac_heat_stage"
ATTR_AUX_STAGE = "hvac_aux_stage"
ATTR_COOL_STAGE = "hvac_cool_stage"

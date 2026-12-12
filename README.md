# VacuumZones

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/custom-components/hacs)

[Home Assistant](https://www.home-assistant.io/) custom component that helps control room cleaning for Dreame vacuum cleaners with the help of voice assistants - Apple Siri, Google Assistant, Yandex Alice.

Supported vacuums:

- [Dreame Vacuum](https://github.com/Tasshack/dreame-vacuum)

**Note:** Version 2.0.0+ only supports Dreame vacuums. Support for Xiaomi and Roborock vacuums has been removed.

This component creates a virtual vacuum cleaner for each of your rooms.

By adding these vacuums to your voice assistant, you can give voice commands, like "clean bedroom". If your voice assistant supports multiple device commands - you can say "clean up the hall and under the table".

By default, all cleaning commands are **grouped within 10 seconds** (adjustable). When multiple virtual vacuums are started within this time window, they are grouped and executed together.

**Grouping logic:**
- **Same cleaning mode**: All rooms are cleaned using the specified cleaning mode
- **Different cleaning modes**: Customized cleaning is activated and rooms are cleaned together with different preferences
- **Different cleaning modes and Mop after Vac mode**: Because of Dreame software restrictions it's impossible to use "Mop after Vac" in custom mode. Because of this starting "Mop after Vac" in any room will switch all other selected rooms to this mode  
- **Mop after Vac mode and Deep cleaning**: If your vacuum support this feature, you can activate CleanGenius Deep clean in "Mop after Vac" mode by starting two virtual vacuums in one room. Look "Available cleaning modes" section for details

## Installation

**Method 1.** [HACS](https://hacs.xyz/) custom repo:

> HACS > Integrations > 3 dots (upper top corner) > Custom repositories > URL: `vadim-miheev/VacuumZones`, Category: Integration > Add > wait > VacuumZones > Install

**Method 2.** Manually copy `vacuum_zones` folder from [latest release](https://github.com/AlexxIT/VacuumZones/releases/latest) to `/config/custom_components` folder.

## Configuration

Configure each virtual vacuum with a room number and optional cleaning mode.

**Available cleaning modes (if your vacuum support):**
- `sweeping` (default) - Vac only
- `sweeping_and_mopping` - Vac & Mop
- `mopping_after_sweeping` - Mop after Vac
- `routine_cleaning` - CleanGenius
- `deep_cleaning` - CleanGenius Deep
- `mopping_after_sweeping_genius` - CleanGenius (Mop after Vac)

Note: for using CleanGenius Deep (Mop after Vac) activate `mopping_after_sweeping_genius` and `deep_cleaning` simultaneously

`configuration.yaml` example:

```yaml
vacuum_zones:
  entity_id: vacuum.x40_ultra_complete    # change to your Dreame vacuum entity
  start_delay: 10                         # delay between zone start command and vacuum start. Allow to group a
                                          # few voice commands to single cleaning task. Set to 0 for instant start
  multitask_delay: 30                     # timer extension used after "Vacuum Zones Multitask Setup" is started
  zones:
    Bedroom Dry:                          # virtual vacuum name
      room: 1                             # single room number
      cleaning_mode: sweeping             # default cleaning mode
    Bedroom Combined:                     # virtual vacuum name
      room: 1                             # same room number
      cleaning_mode: sweeping_and_mopping # different mode
    Kitchen Dry:
      room: [2,3]
    Kitchen Combined:
      room: [2,3]
      cleaning_mode: routine_cleaning     # CleanGenius mode
  test_mode: false                        # prevents real vacuum start. Use for testing
```

### Helper virtual vacuums

When `start_delay > 0` the component also creates a **Vacuum Zones Instant Start** virtual vacuum: starting it skips the remaining grouping delay and starts the real vacuum immediately.

The component always creates a **Vacuum Zones Multitask Setup** virtual vacuum: starting it switches the grouping timer to `multitask_delay`, so every virtual vacuum started afterwards extends the timer by `multitask_delay` instead of `start_delay`. This is useful when zones are triggered one by one (e.g. by several voice assistants) and need a longer window. The mode ends when the real vacuum starts (normally, via Instant Start, or after the timer expires); stopping the Multitask Setup vacuum switches back to `start_delay`.

## Useful links

- [Dreame Vacuum Integration](https://github.com/Tasshack/dreame-vacuum) - Home Assistant integration for Dreame vacuums
- [Vacuum Card](https://github.com/denysdovhan/vacuum-card) - universal Lovelace vacuum card

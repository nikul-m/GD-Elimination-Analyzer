# Geode Mod Logger

This is a build-ready Geode mod scaffold.

## Files

- `mod.json` - Geode metadata
- `CMakeLists.txt` - CMake + Geode SDK integration
- `src/main.cpp` - PlayLayer hook that logs elimination events

## Output

The mod writes real-time JSON lines to:

- `<Geode save dir>/gd_elimination_log.jsonl`

Each line includes:

- `level_id`
- `timestamp`
- `x_position`
- `game_mode`
- `attempt`

## Build Notes

1. Install Geode SDK.
2. Set `GEODE_SDK` environment variable to your SDK path.
3. Configure/build this `mod` folder with CMake for your Geode setup.

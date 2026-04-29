import sys
from pathlib import Path


class ConfigError(Exception):
    pass


Config = tuple[
    int,
    int,
    tuple[int, int],
    tuple[int, int],
    str,
    bool,
    int,
]


def parse_number(value: str,
                 key: str) -> int:
    """Parse a string and convert it to integer type."""
    try:
        return int(value)
    except ValueError as e:
        raise ConfigError("Configuration file is not valid. " +
                          f"{key} value must be a number.") from e


def parse_coordinates(value: str,
                      key: str) -> tuple:
    """Parse a string(coordinates) and convert it to tuple type."""
    x_coordinate:   str
    y_coordinate:   str
    coordinates:    tuple

    try:
        x_coordinate, y_coordinate = value.split(",", maxsplit=1)
        coordinates = int(x_coordinate), int(y_coordinate)
        return coordinates
    except ValueError as e:
        raise ConfigError("Configuration file is not valid. " +
                          f"{key} value must be two numbers in format [x,y]."
                          ) from e


def parse_bool(value: str,
               key: str) -> bool:
    """Parse a string and convert it to boolean type."""
    if value.casefold() == "true":
        return True
    if value.casefold() == "false":
        return False
    raise ConfigError("Configuration file is not valid. " +
                      f"{key} must be 'True' or 'False'.")


def validate_config_file(data: dict[str, str]) -> Config:
    """Validate a maze configuration file (config.txt).

    Args:
        data: Dictionary with all the data from the config.txt file.

    Returns:
        A validated Config object of a type tuple.

    Raises:
        ConfigError: If the configuration file is invalid.
    """
    width:          int
    height:         int
    entry:          tuple[int, int]
    exit:           tuple[int, int]
    output_file:    str
    perfect:        bool
    seed:           int

    required_keys: set[str] = {
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
    }
    missing_keys = required_keys - data.keys()
    if missing_keys:
        raise ConfigError("Configuration file is not complete. " +
                          f"Missing keys: {', '.join(missing_keys)}")

    width = parse_number(data["WIDTH"], "WIDTH")
    height = parse_number(data["HEIGHT"], "HEIGHT")
    entry = parse_coordinates(data["ENTRY"], "ENTRY")
    exit = parse_coordinates(data["EXIT"], "EXIT")
    output_file = data["OUTPUT_FILE"].casefold()
    perfect = parse_bool(data["PERFECT"], "PERFECT")
    seed = parse_number(data.get("SEED", "0"), "SEED")

    return (
        width,
        height,
        entry,
        exit,
        output_file,
        perfect,
        seed,
    )


# Parsing - process of analyzing  a sequence of symbols, such as source code
# or text, to extract meaningful information and convert it into a structured
# format that a computer can understand and process.

def parse_config_file(file_path: Path) -> Config:
    """Parse a maze configuration file (config.txt).

    Args:
        file_path: Path to the configuration file.

    Returns:
        A Config object of a type tuple.

    Raises:
        ConfigError: If the configuration file is not found.
    """
    config_data:        Config
    data:               dict[str, str] = {}
    try:
        try:
            with file_path.open("r") as config_file:
                for i, config_line in enumerate(config_file, start=1):
                    line = config_line.strip()

                    if not line or line.startswith("#"):
                        continue
                    if "=" not in line:
                        raise ConfigError("Invalid config.txt file. " +
                                          f"Check the line {i}.")

                    key, value = line.split("=", maxsplit=1)
                    data[key.strip()] = value.strip()
        except FileNotFoundError as e:
            raise ConfigError("Configuration file is not found. " +
                              f"Check the path: [{file_path}]") from e

        config_data = validate_config_file(data)
    except ConfigError as e:
        print(f"ERROR: {e}")
        sys.exit()
    print(config_data)
    return config_data


if __name__ == "__main__":
    parse_config_file(Path("../config.txt"))

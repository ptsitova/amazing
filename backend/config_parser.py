import sys
import random
from pathlib import Path
from typing import NamedTuple, Literal, Any


class ConfigError(Exception):
    pass


class Config(NamedTuple):
    width:          int
    height:         int
    entry:          tuple[int, int]
    exit:           tuple[int, int]
    output_file:    str
    perfect:        bool
    seed:           Any


# Parsing - process of analyzing  a sequence of symbols, such as source code
# or text, to extract meaningful information and convert it into a structured
# format that a computer can understand and process.


def parse_number(value: str,
                 key: str) -> int:
    """Parse a string and convert it to integer type."""
    try:
        number: int = int(value)
    except ValueError as e:
        raise ConfigError(f"{key} value must be a number.") from e
    if number < 0:
        raise ConfigError(f"{key} value must be > 0.")
    return number


def parse_coordinates(value: str,
                      key: str) -> tuple[int, int]:
    """Parse a string(coordinates) and convert it to tuple type."""
    x_coordinate:   str
    y_coordinate:   str

    try:
        x_coordinate, y_coordinate = value.split(",")
        return parse_number(x_coordinate, key), parse_number(y_coordinate, key)
    except ValueError as e:
        raise ConfigError(f"{key} value must be two numbers in format [x,y].") from e


def parse_bool(value: str,
               key: str) -> bool:
    """Parse a string and convert it to boolean type."""
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    raise ConfigError(f"{key} must be 'True' or 'False'.")


def validate_config_file(data: dict[str, str]) -> Config:
    """Validate a maze configuration file (config.txt).

    Args:
        data: Dictionary with all the data from the config.txt file.

    Returns:
        A validated Config object of a type tuple.

    Raises:
        ConfigError: If the configuration file is invalid.
    """
    MIN_SIZE:       Literal[1] = 1
    width:          int
    height:         int
    entry:          tuple[int, int]
    exit:           tuple[int, int]
    output_file:    str
    perfect:        bool
    seed:           int
    required_keys:  set[str] = {
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
    }
    # ---------------------------------------- missing keys
    missing_keys = required_keys - data.keys()
    if missing_keys:
        raise ConfigError(f"Missing keys: {', '.join(missing_keys)}")
    # ---------------------------------------- width & height
    width = parse_number(data["WIDTH"], "WIDTH")
    height = parse_number(data["HEIGHT"], "HEIGHT")

    if width <= MIN_SIZE or height <= MIN_SIZE:
        raise ConfigError("WIDTH or HEIGHT value can not be < 2.")
    # ---------------------------------------- entry & exit
    entry = parse_coordinates(data["ENTRY"], "ENTRY")

    entry_x, entry_y = entry
    if entry_x >= width or entry_y >= height:
        raise ConfigError("ENTRY coordinates are out of the maze grid.")

    exit = parse_coordinates(data["EXIT"], "EXIT")

    exit_x, exit_y = exit
    if exit_x >= width or exit_y >= height:
        raise ConfigError("EXIT coordinates are out of the maze grid.")

    if entry == exit:
        raise ConfigError("ENTRY and EXIT can not share the same coordinates.")

    # add here the if statement that will throw an error if Entry or Exit are inside 42 block
    # ---------------------------------------- correct the output file name
    output_file = data["OUTPUT_FILE"].lower()
    # ---------------------------------------- perfect maze
    perfect = parse_bool(data["PERFECT"], "PERFECT")
    # ---------------------------------------- usage of the same seed
    if "SEED" in data:
        seed = data["SEED"]
    else:
        seed = random.random()

    return Config(width, height, entry, exit, output_file, perfect, seed)


def parse_config_file(file_path: Path,
                      debug: bool = False) -> Config:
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
        with file_path.open("r") as config_file:
            for i, config_line in enumerate(config_file, start=1):
                line = config_line.strip()

                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    raise ConfigError(f"Check the line {i}.")

                key, value = line.split("=", maxsplit=1)
                data[key.strip()] = value.strip()
        config_data = validate_config_file(data)
        # if debug:
        #     print(config_data)
        return config_data

    except FileNotFoundError:
        print("ERROR: Configuration file is not found. " +
              f"Check the path: [{file_path}]")
        sys.exit()

    except ConfigError as e:
        print(f"ERROR: Configuration file is not valid. {e}")
        sys.exit()

    except PermissionError:
        raise ConfigError(f"Permissions to file {file_path} are denied.")


if __name__ == "__main__":
    parse_config_file(Path("../config.txt"), debug=True)

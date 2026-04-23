from pathlib import Path


class ConfigError(Exception):
    pass


Config = tuple(
    int,
    int,
    tuple(int, int),
    tuple(int, int),
    str,
    bool
)


def validate_config_file(data: dict[str, str]) -> None


# Parsing - process of analyzing  a sequence of symbols, such as source code
# or text, to extract meaningful information and convert it into a structured
# format that a computer can understand and process.

def parse_config_file(file_path: Path) -> Config:
    """Parse a maze configuration file (config.txt).

    Args:
        file_path: Path to the configuration file.

    Returns:
        A validated Config object of a type tuple.

    Raises:
        ConfigError: If the configuration file is invalid.
    """
    data: dict[str, str] = {}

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
        raise ConfigError("The file is not found." +
                          f"Check the path: [{file_path}]") from e

    validate_config_file(data.keys())
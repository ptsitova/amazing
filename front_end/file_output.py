from front_end.mock_maze import GRID, ENTRY, EXIT


def save_to_hex(filename):
    with open(filename, 'w') as f:

        # Process maze grid
        for row in GRID:
            line = ""
            for cell in row:
                # Convert to hex and format
                hex_char = hex(cell)[2:].upper()
                line = line + hex_char
            # Write line with newline
            f.write(line + "\n")

        # Required empty line
        f.write("\n")

        # Entry and Exit coordinates
        f.write(f"{ENTRY[0]} {ENTRY[1]}\n")
        f.write(f"{EXIT[0]} {EXIT[1]}\n")

        # Path string from directions
        f.write("SSEEW\n")


if __name__ == "__main__":
    # Test call to create file
    save_to_hex("exported_maze.txt")

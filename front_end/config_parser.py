def read_config(filename):
    """
    Parses dimensions from config file.
    Expected format: width=10
    """
    width = 0
    height = 0

    try:
        with open(filename, 'r') as f:
            for line in f:
                # Cleaning line from spaces
                clean_line = line.strip().replace(" ", "")
                if 'width=' in clean_line:
                    width = int(clean_line.split('=')[1])
                if 'height=' in clean_line:
                    height = int(clean_line.split('=')[1])
    except FileNotFoundError:
        print(f"Error: {filename} not found. Using defaults.")
        
    return width, height

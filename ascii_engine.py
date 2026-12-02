def generate_ascii(text: str, banner: str = "standard") -> str:
    # I separated this logic from main.py so my core ASCII algorithm stays independent
    # of FastAPI. If I ever switch web frameworks, this file won't need to change.

    # I open the requested banner file and normalize Windows line endings (\r\n)
    # to Unix (\n) so the line-index math works identically on any OS.
    with open(f"static/banner/{banner}.txt", "r", encoding="utf-8") as file:
        banner_lines = file.read().replace("\r\n", "\n").split("\n")

    output_lines = []

    # Users might send escaped newlines ("\\n") in JSON strings, so I split on "\\n"
    # to render multi-line ASCII art properly.
    for line in text.split("\\n"):
        if line == "":
            output_lines.append("")
            continue

        # Every character in these banner files is exactly 8 lines tall.
        # I build the output horizontally, one row at a time, across all characters in the line.
        for row in range(8):
            current_row = ""
            for char in line:
                ascii_code = ord(char)
                # I restrict processing to printable ASCII characters (32 to 126)
                # to prevent out-of-bounds index errors on unsupported symbols.
                if 32 <= ascii_code <= 126:
                    # ASCII 32 (space) starts at line 1, and each character block takes
                    # 9 lines (8 lines of art + 1 separator line).
                    start_index = (ascii_code - 32) * 9 + 1
                    current_row += banner_lines[start_index + row]
            output_lines.append(current_row)

    return "\n".join(output_lines)
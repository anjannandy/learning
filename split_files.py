import os
import math

CHUNK_SIZE = 10 * 1024 * 1024  # 10 MB


def split_file(input_file, prefix):
    file_size = os.path.getsize(input_file)
    num_parts = math.ceil(file_size / CHUNK_SIZE)
    print(f"Splitting '{input_file}' ({file_size} bytes) into {num_parts} parts...")

    with open(input_file, 'rb') as f:
        part_num = 1
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            part_filename = f"{prefix}{part_num}"
            with open(part_filename, 'wb') as part_file:
                part_file.write(chunk)
            print(f"  Created: {part_filename} ({len(chunk)} bytes)")
            part_num += 1

    print(f"Done. {part_num - 1} parts created.\n")


if __name__ == "__main__":
    split_file("python1.zip", "part11")
    split_file("python2.zip", "part21")

import os
import glob


def join_files(prefix, output_file):
    # Find all parts matching the prefix pattern, sorted numerically
    parts = sorted(
        glob.glob(f"{prefix}*"),
        key=lambda x: int(x[len(prefix):])
    )

    if not parts:
        print(f"No parts found for prefix '{prefix}'")
        return

    print(f"Joining {len(parts)} parts into '{output_file}'...")

    with open(output_file, 'wb') as out_f:
        for part in parts:
            print(f"  Reading: {part}")
            with open(part, 'rb') as part_f:
                out_f.write(part_f.read())

    print(f"Done. '{output_file}' created ({os.path.getsize(output_file)} bytes).\n")


if __name__ == "__main__":
    join_files("part11", "python1_restored.zip")
    join_files("part21", "python2_restored.zip")

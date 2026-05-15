import pathlib
import re


def to_snake_case(name):
    # MyFile -> My_File
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
    # myFile -> my_File
    s2 = re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1)
    # my-file -> my_file
    s3 = re.sub(r"[-\s.]+", "_", s2)

    # lower case and erasing of all duplicate underscores
    return re.sub(r"_+", "_", s3).lower().strip("_")


def format_directory(target_path):
    directory = pathlib.Path(target_path)

    for file_path in directory.iterdir():
        if file_path.is_file():
            old_name = file_path.stem
            extension = file_path.suffix

            new_name = to_snake_case(old_name)

            if old_name != new_name:
                new_file_path = file_path.with_name(f"{new_name}{extension}")
                print(f"Renaming: {file_path.name} -> {new_file_path.name}")

                try:
                    file_path.rename(new_file_path)
                except Exception as e:
                    print(f"Error renaming {file_path.name}: {e}")

            else:
                print(f"Skipping: {file_path.name} (Already snake_case)")


# Your directory is here:
if __name__ == "__main__":
    format_directory("/home/purebeach/Programming/Projects/filename-formatter/testing/")

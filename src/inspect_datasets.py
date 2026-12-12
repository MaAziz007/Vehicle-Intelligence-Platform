
import zipfile
import os
from collections import Counter

# Location of our downloaded ZIP files
RAW_FOLDER = "datasets/raw"


def inspect_zip(zip_path):

    print("\n" + "=" * 60)
    print("FILE:", os.path.basename(zip_path))
    print("=" * 60)

    try:

        with zipfile.ZipFile(zip_path, "r") as zip_ref:

            # Get all files inside the ZIP
            files = [
                name for name in zip_ref.namelist()
                if not name.endswith("/")
            ]

            print("Total files:", len(files))

            # Count file types
            extensions = Counter()

            for file in files:

                extension = os.path.splitext(file)[1].lower()

                if extension:
                    extensions[extension] += 1

            print("\nFile types:")

            for extension, count in extensions.most_common():

                print(extension, ":", count)

            # Display first 10 filenames
            print("\nSample filenames:")

            for file in files[:10]:

                print(file)

    except zipfile.BadZipFile:

        print("ERROR: This ZIP file is damaged or invalid.")

    except Exception as error:

        print("ERROR:", error)


def main():

    print("VEHICLE INTELLIGENCE PLATFORM")
    print("DATASET INSPECTION STARTED")

    if not os.path.exists(RAW_FOLDER):

        print("Raw dataset folder not found!")
        return

    zip_files = [
        file for file in os.listdir(RAW_FOLDER)
        if file.lower().endswith(".zip")
    ]

    if not zip_files:

        print("No ZIP files found!")
        return

    print("\nZIP FILES FOUND:", len(zip_files))

    for filename in sorted(zip_files):

        zip_path = os.path.join(RAW_FOLDER, filename)

        inspect_zip(zip_path)

    print("\n" + "=" * 60)
    print("DATASET INSPECTION COMPLETED")
    print("=" * 60)


if __name__ == "__main__":

    main()
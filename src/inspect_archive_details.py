
import zipfile
import os
import csv
import json
import io

RAW_FOLDER = "datasets/raw"

ZIP_FILES = [
    "archive (3).zip",
    "archive (4).zip",
    "archive.zip",
    "wwat1xao1na7r2m6uxpw4j.zip"
]


def inspect_archive(filename):

    zip_path = os.path.join(RAW_FOLDER, filename)

    print("\n" + "=" * 65)
    print("INSPECTING:", filename)
    print("=" * 65)

    try:
        with zipfile.ZipFile(zip_path, "r") as archive:

            files = [
                f for f in archive.namelist()
                if not f.endswith("/")
            ]

            # Display non-image filenames
            print("\nFILES AND DOCUMENTS:")

            for file in files:
                if not file.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                ):
                    print(file)

            # Display a few image filenames
            image_files = [
                f for f in files
                if f.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                )
            ]

            print("\nIMAGE COUNT:", len(image_files))
            print("SAMPLE IMAGES:")

            for image in image_files[:5]:
                print(image)

            # Inspect CSV files
            for file in files:

                if file.lower().endswith(".csv"):

                    print("\nCSV FILE:", file)

                    with archive.open(file) as csv_file:

                        text_file = io.TextIOWrapper(
                            csv_file,
                            encoding="utf-8-sig",
                            errors="replace"
                        )

                        reader = csv.reader(text_file)

                        for index, row in enumerate(reader):

                            print(row)

                            if index >= 3:
                                break

            # Inspect JSON files
            for file in files:

                if file.lower().endswith(".json"):

                    print("\nJSON FILE:", file)

                    with archive.open(file) as json_file:

                        data = json.load(
                            io.TextIOWrapper(
                                json_file,
                                encoding="utf-8"
                            )
                        )

                    print("DATA TYPE:", type(data).__name__)

                    if isinstance(data, dict):

                        print("JSON KEYS:", list(data.keys()))

                        print(
                            "SAMPLE DATA:",
                            json.dumps(data, indent=2)[:1500]
                        )

                    elif isinstance(data, list):

                        print("RECORD COUNT:", len(data))

                        if data:
                            print(
                                "FIRST RECORD:",
                                json.dumps(data[0], indent=2)[:1500]
                            )

    except Exception as error:

        print("ERROR:", error)


def main():

    print("DETAILED DATASET INSPECTION")

    for filename in ZIP_FILES:

        inspect_archive(filename)

    print("\nALL INSPECTIONS COMPLETED")


if __name__ == "__main__":
    main()


import zipfile
from pathlib import Path

# Main project dataset directory
RAW_FOLDER = Path("datasets/raw")
DATASET_FOLDER = Path("datasets")

# ZIP file to destination folder mapping
DATASET_MAPPING = {

    "archive (1).zip":
        "damage_detection/xml_stage1",

    "archive (2).zip":
        "damage_detection/xml_stage2",

    "archive.zip":
        "damage_detection/via_json",

    "archive (3).zip":
        "customer_support/twitter",

    "archive (4).zip":
        "vehicle_metadata/cardekho",

    "wwat1xao1na7r2m6uxpw4j.zip":
        "vehicle_classification/images_cv"
}


def extract_dataset(zip_name, destination):

    zip_path = RAW_FOLDER / zip_name
    destination_path = DATASET_FOLDER / destination

    print("\n" + "=" * 60)
    print("DATASET:", zip_name)
    print("DESTINATION:", destination_path)
    print("=" * 60)

    # Check whether ZIP exists
    if not zip_path.exists():

        print("ERROR: ZIP file not found!")
        return

    # Avoid accidentally extracting over existing data
    if destination_path.exists() and any(destination_path.iterdir()):

        print("SKIPPED: Destination already contains files.")
        print("Inspect the folder before running extraction again.")
        return

    destination_path.mkdir(parents=True, exist_ok=True)

    try:

        with zipfile.ZipFile(zip_path, "r") as archive:

            # Validate archive before extracting
            bad_file = archive.testzip()

            if bad_file is not None:

                print("ERROR: Corrupted file:", bad_file)
                return

            # Protect against unsafe ZIP paths
            for member in archive.infolist():

                member_path = Path(member.filename)

                if member_path.is_absolute() or ".." in member_path.parts:

                    raise ValueError(
                        "Unsafe ZIP path detected: " + member.filename
                    )

            archive.extractall(destination_path)

            print("Extraction successful!")

            print("Files extracted:", len([
                member for member in archive.infolist()
                if not member.is_dir()
            ]))

    except Exception as error:

        print("EXTRACTION FAILED:", error)


def main():

    print("\nVEHICLE INTELLIGENCE PLATFORM")
    print("DATASET EXTRACTION STARTED")

    for zip_name, destination in DATASET_MAPPING.items():

        extract_dataset(zip_name, destination)

    print("\n" + "=" * 60)
    print("DATASET EXTRACTION PROCESS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":

    main()

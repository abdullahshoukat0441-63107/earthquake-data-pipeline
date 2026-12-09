
from eda import run_eda
from extract import extract
from load import load
from transform import transform


def main():
    print("Step 1: extract \n ")
    extract()

    print(" Step 2: transform \n ")
    clean_df = transform()

    print("Step 3: load \n")
    load(clean_df)

    print("Step 4: EDA \n")
    run_eda()

    print("\nDone. Open web/index.html through a local server to see the dashboard.")


if __name__ == "__main__":
    main()

"""
utils.py
----------------------------------
Common helper functions
"""

import json
import os

import pandas as pd


# ==========================================================
# FILE HELPERS
# ==========================================================

def create_folder(folder_path):
    """
    Create folder if it doesn't exist.
    """

    os.makedirs(folder_path, exist_ok=True)


def save_json(data, filepath):
    """
    Save dictionary as JSON.
    """

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def save_report(report, filepath):
    """
    Save AI report.
    """

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)


# ==========================================================
# DISPLAY HELPERS
# ==========================================================

def print_heading(title):
    """
    Prints formatted section heading.
    """

    print("\n" + "=" * 60)
    print(title.upper())
    print("=" * 60)


# ==========================================================
# DATASET INFORMATION
# ==========================================================

def display_dataset_info(df, dataset_name="Dataset"):
    """
    Display basic dataset information.
    """

    print_heading("Dataset Information")

    rows, cols = df.shape

    print(f"Dataset : {dataset_name}")
    print(f"Rows    : {rows}")
    print(f"Columns : {cols}")


# ==========================================================
# MAIN MENU
# ==========================================================

def display_menu():
    """
    Display the main application menu.
    """

    print("\n")

    print("=" * 60)
    print("        AI POWERED EDA REPORT GENERATOR")
    print("=" * 60)

    print("\nDATASET")

    print("1. Dataset Overview")

    print("\nDATA CLEANING")

    print("2. Missing Values")
    print("3. Duplicate Rows")

    print("\nEDA")

    print("4. Summary Statistics")
    print("5. Outlier Detection")
    print("6. Correlation Analysis")
    print("7. GroupBy Analysis")

    print("\nOUTPUT")

    print("8. Generate Visualizations")
    print("9. Generate JSON Summary")
    print("10. Generate AI Report")

    print("\nAUTOMATION")

    print("11. Run Complete EDA")

    print("\n0. Exit")

    choice = input("\nEnter your choice : ")

    return choice

# ==========================================================
# COLUMN SELECTION
# ==========================================================

def select_columns(df, column_type, title):
    """
    Display available columns and allow the user to
    select one or more columns.

    Parameters
    ----------
    df : pandas.DataFrame

    column_type : "numeric" or "categorical"

    title : Heading displayed to the user

    Returns
    -------
    list
        List of selected column names.
    """

    if column_type == "numeric":

        columns = df.select_dtypes(include="number").columns.tolist()

    elif column_type == "categorical":

        columns = df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

    else:

        print("Invalid column type.")
        return []

    print_heading(title)

    for index, column in enumerate(columns, start=1):

        print(f"{index}. {column}")

    while True:

        choice = input(
            "\nEnter column numbers (comma separated): "
        ).strip()

        try:

            selected = []

            numbers = choice.split(",")

            for num in numbers:

                num = int(num.strip())

                if num < 1 or num > len(columns):
                    raise ValueError

                selected.append(columns[num - 1])

            return selected

        except ValueError:

            print("\nInvalid selection. Please try again.")


# ==========================================================
# DATASET SELECTION
# ==========================================================

def choose_dataset(default_dataset):
    """
    Allow the user to choose a dataset.
    """

    print_heading("Dataset Selection")

    print("1. Use Default Dataset")
    print("2. Load CSV File")
    print("3. Load Excel File")
    print("0. Exit")

    while True:

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            return default_dataset

        elif choice == "2":

            path = input("\nEnter CSV file path: ").strip()

            if os.path.exists(path):

                return path

            print("File not found.")

        elif choice == "3":

            path = input("\nEnter Excel file path: ").strip()

            if os.path.exists(path):

                return path

            print("File not found.")

        elif choice == "0":

            return None

        else:

            print("Invalid choice. Please try again.")
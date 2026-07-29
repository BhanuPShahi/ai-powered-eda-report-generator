"""
=========================================================
AI Powered EDA Report Generator
---------------------------------------------------------
Main Application - TO USE VIA Terminal / Command Line Interface
=========================================================
"""

import os

from config import (
    DEFAULT_DATASET,
    OUTPUT_FOLDER,
    PLOTS_FOLDER,
    SUMMARY_JSON,
    REPORT_FILE
)

from utils import (
    choose_dataset,
    display_menu,
    print_heading,
    save_json,
    save_report,
    select_columns
)

from eda import (
    load_dataset,
    dataset_overview,
    missing_values,
    duplicate_rows,
    summary_statistics,
    detect_outliers,
    correlation_matrix,
    groupby_analysis,
    generate_visualizations,
    generate_json_summary
)

from ai_report import generate_ai_report


# =====================================================
# APPLICATION STATE
# =====================================================

df = None

metadata = None

summary = None

selected_target_columns = []

selected_group_columns = []

json_generated = False

report_generated = False

dataset_loaded = False


# =====================================================
# LOAD DATASET
# =====================================================

filepath = choose_dataset(DEFAULT_DATASET)

if filepath is None:

    print("\nApplication Closed.")

    exit()

df, metadata = load_dataset(filepath)

if df is None:

    print("\nUnable to load dataset.")

    exit()

dataset_loaded = True


# =====================================================
# DASHBOARD
# =====================================================

def show_dashboard():

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 65)
    print("           AI POWERED EDA REPORT GENERATOR")
    print("=" * 65)

    print()

    print(f"Dataset : {metadata['dataset_name']}")

    print(f"File Type : {metadata['file_type']}")

    print(f"Rows : {metadata['rows']}")

    print(f"Columns : {metadata['columns']}")

    print()

    print("-" * 65)

    print("Selected Target Columns")

    if selected_target_columns:

        for column in selected_target_columns:

            print(f"✔ {column}")

    else:

        print("None")

    print()

    print("-" * 65)

    print("Selected Group Columns")

    if selected_group_columns:

        for column in selected_group_columns:

            print(f"✔ {column}")

    else:

        print("None")

    print()

    print("-" * 65)

    print("JSON Summary : ", end="")

    print("Generated" if json_generated else "Not Generated")

    print("AI Report    : ", end="")

    print("Generated" if report_generated else "Not Generated")

    print("=" * 65)


# =====================================================
# DISPLAY RESULT
# =====================================================

def show_result(result):

    print_heading(result["title"])

    print(result["display"])

    input("\nPress Enter to continue...")


# =====================================================
# MENU HANDLER
# =====================================================

def handle_menu(choice):

    global selected_target_columns
    global selected_group_columns
    global summary
    global json_generated
    global report_generated

    # ============================================
    # 1. DATASET OVERVIEW
    # ============================================

    if choice == "1":

        result = dataset_overview(df, metadata)

        show_result(result)

    # ============================================
    # 2. MISSING VALUES
    # ============================================

    elif choice == "2":

        result = missing_values(df)

        show_result(result)

    # ============================================
    # 3. DUPLICATE ROWS
    # ============================================

    elif choice == "3":

        result = duplicate_rows(df)

        show_result(result)

    # ============================================
    # 4. SUMMARY STATISTICS
    # ============================================

    elif choice == "4":

        result = summary_statistics(df)

        show_result(result)

    # ============================================
    # 5. OUTLIER DETECTION
    # ============================================

    elif choice == "5":

        result = detect_outliers(df)

        show_result(result)

    # ============================================
    # 6. CORRELATION MATRIX
    # ============================================

    elif choice == "6":

        result = correlation_matrix(df)

        show_result(result)

    # ============================================
    # 7. SELECT TARGET COLUMNS
    # ============================================

    elif choice == "7":

        selected_target_columns = select_columns(
            df,
            "numeric",
            "Select Target Columns"
        )

        print("\nSelected Target Columns")

        for column in selected_target_columns:

            print(f"✔ {column}")

        input("\nPress Enter to continue...")

    # ============================================
    # 8. SELECT GROUP COLUMNS
    # ============================================

    elif choice == "8":

        selected_group_columns = select_columns(
            df,
            "categorical",
            "Select Group Columns"
        )

        print("\nSelected Group Columns")

        for column in selected_group_columns:

            print(f"✔ {column}")

        input("\nPress Enter to continue...")

    # ============================================
    # 9. GROUPBY ANALYSIS
    # ============================================

    elif choice == "9":

        if len(selected_target_columns) == 0:

            print("\nNo target columns selected.")

            input("\nPress Enter to continue...")

            return

        if len(selected_group_columns) == 0:

            print("\nNo grouping columns selected.")

            input("\nPress Enter to continue...")

            return

        result = groupby_analysis(

            df,

            selected_target_columns,

            selected_group_columns

        )

        print_heading(result["title"])

        for target_column in result["display"]:

            print(f"\nTarget Column : {target_column}")

            print("-" * 50)

            for group_column in result["display"][target_column]:

                print(f"\nGrouped By : {group_column}")

                print(result["display"][target_column][group_column])

        input("\nPress Enter to continue...")

    # ============================================
    # INVALID OPTION
    # ============================================

    else:

        print("\nInvalid Choice.")

        input("\nPress Enter to continue...")



# =====================================================
# COMPLETE PIPELINE
# =====================================================

def run_complete_pipeline():

    global summary
    global json_generated
    global report_generated


    print_heading("Running Complete EDA Pipeline")


    # -----------------------------------------
    # 1. Dataset Overview
    # -----------------------------------------

    print("\nGenerating Dataset Overview...")

    overview = dataset_overview(
        df,
        metadata
    )


    # -----------------------------------------
    # 2. Missing Values
    # -----------------------------------------

    print("Analyzing Missing Values...")

    missing = missing_values(df)


    # -----------------------------------------
    # 3. Duplicate Rows
    # -----------------------------------------

    print("Checking Duplicate Rows...")

    duplicates = duplicate_rows(df)


    # -----------------------------------------
    # 4. Summary Statistics
    # -----------------------------------------

    print("Generating Summary Statistics...")

    stats = summary_statistics(df)


    # -----------------------------------------
    # 5. Outliers
    # -----------------------------------------

    print("Detecting Outliers...")

    outliers = detect_outliers(df)


    # -----------------------------------------
    # 6. Correlation
    # -----------------------------------------

    print("Generating Correlation Analysis...")

    correlation = correlation_matrix(df)


    # -----------------------------------------
    # 7. GroupBy Analysis
    # -----------------------------------------

    if (
        selected_target_columns
        and selected_group_columns
    ):

        print("Performing GroupBy Analysis...")

        groupby = groupby_analysis(

            df,

            selected_target_columns,

            selected_group_columns

        )

    else:

        groupby = {

            "title": "GroupBy Analysis",

            "display": {},

            "json": {}

        }


    # -----------------------------------------
    # 8. Generate Visualizations
    # -----------------------------------------

    print("Generating Visualizations...")

    generate_visualizations(

        df,

        PLOTS_FOLDER

    )


    # -----------------------------------------
    # 9. Create JSON Summary
    # -----------------------------------------

    print("Creating JSON Summary...")

    summary = generate_json_summary(

        overview,

        missing,

        duplicates,

        stats,

        outliers,

        correlation,

        groupby

    )


    save_json(

        summary,

        SUMMARY_JSON

    )


    json_generated = True


    print("\nComplete EDA Pipeline Completed Successfully!")

    input("\nPress Enter to continue...")


# =====================================================
# GENERATE VISUALIZATIONS
# =====================================================

def generate_plots():

    result = generate_visualizations(

        df,

        PLOTS_FOLDER

    )

    show_result(result)



# =====================================================
# GENERATE JSON SUMMARY
# =====================================================

def create_json_summary():

    global summary

    global json_generated


    print_heading(
        "Generating JSON Summary"
    )


    if summary is None:

        print(
            """
No EDA summary available.

Please run Complete Pipeline first.
            """
        )

    else:

        save_json(

            summary,

            SUMMARY_JSON

        )

        json_generated = True


        print(
            "\nJSON summary saved successfully."
        )


    input("\nPress Enter to continue...")



# =====================================================
# GENERATE AI REPORT
# =====================================================

def create_ai_report():

    global report_generated


    if summary is None:

        print(
            """
No JSON summary available.

Please generate JSON summary first.
            """
        )

        input("\nPress Enter to continue...")

        return


    print_heading(
        "Generating AI Report"
    )


    report = generate_ai_report(summary)


    save_report(

        report,

        REPORT_FILE

    )


    report_generated = True


    print(
        """
AI Report generated successfully.

Saved at:

output/eda_report.txt
        """
    )


    input("\nPress Enter to continue...")


# =====================================================
# FINAL APPLICATION LOOP
# =====================================================

while True:

    show_dashboard()

    choice = display_menu()


    if choice == "8":

        generate_plots()


    elif choice == "9":

        create_json_summary()


    elif choice == "10":

        create_ai_report()


    elif choice == "11":

        run_complete_pipeline()


    elif choice == "0":

        print(
            "\nThank you for using AI Powered EDA Report Generator."
        )

        break


    else:

        handle_menu(choice)
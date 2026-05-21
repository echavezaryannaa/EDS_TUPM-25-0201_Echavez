# ==================================================
# ENV-01: THERMAL INVERSION & CO TRAPPING
# ENGINEERING DATA SYSTEMS PIPELINE
# COMPLETE UPDATED VERSION
# ==================================================

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import skew

import imageio.v2 as imageio

import os


# ==================================================
# FUNCTION 1
# CREATE OUTPUT FOLDER
# ==================================================

def create_output_folder():

    if not os.path.exists("outputs"):

        os.makedirs("outputs")

        print("\nOUTPUT FOLDER CREATED!")


# ==================================================
# FUNCTION 2
# LOAD DATA
# ==================================================

def load_data():

    df = pd.read_csv(
        "data/dataset_original.csv"
    )

    print("\nDATASET LOADED SUCCESSFULLY!")

    return df


# ==================================================
# FUNCTION 3
# CLEAN DATA
# ==================================================

def clean_data(df):

    print("\nCLEANING DATA...")

    required_columns = [

        "Country",
        "City",
        "AQI Value",
        "AQI Category",
        "CO AQI Value",
        "NO2 AQI Value"

    ]

    missing_columns = [

        col for col in required_columns
        if col not in df.columns

    ]

    if len(missing_columns) > 0:

        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # REMOVE DUPLICATES
    df = df.drop_duplicates()

    # NUMERIC CONVERSION
    numeric_cols = [

        "AQI Value",
        "CO AQI Value",
        "NO2 AQI Value",
        "Ozone AQI Value",
        "PM2.5 AQI Value"

    ]

    for col in numeric_cols:

        if col in df.columns:

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

            df[col] = df[col].fillna(
                df[col].median()
            )

    # REMOVE NULLS
    df = df.dropna(
        subset=[
            "AQI Value",
            "CO AQI Value",
            "NO2 AQI Value"
        ]
    )

    # SAVE CLEANED DATASET
    df.to_csv(
        "data/dataset_cleaned.csv",
        index=False
    )

    print("\nDATA CLEANING COMPLETE!")

    return df


# ==================================================
# FUNCTION 4
# FILTER ASIAN COUNTRIES
# ==================================================

def filter_asian_data(df):

    asian_countries = [

        "Afghanistan",
        "Armenia",
        "Azerbaijan",
        "Bahrain",
        "Bangladesh",
        "Bhutan",
        "Cambodia",
        "China",
        "Cyprus",
        "Georgia",
        "India",
        "Indonesia",
        "Iran (Islamic Republic of)",
        "Iraq",
        "Israel",
        "Japan",
        "Jordan",
        "Kazakhstan",
        "Kuwait",
        "Kyrgyzstan",
        "Lao People's Democratic Republic",
        "Lebanon",
        "Malaysia",
        "Maldives",
        "Mongolia",
        "Myanmar",
        "Nepal",
        "Oman",
        "Pakistan",
        "Philippines",
        "Qatar",
        "Republic of Korea",
        "Singapore",
        "Saudi Arabia",
        "Sri Lanka",
        "State of Palestine",
        "Syrian Arab Republic",
        "Tajikistan",
        "Thailand",
        "Turkey",
        "Turkmenistan",
        "United Arab Emirates",
        "Uzbekistan",
        "Viet Nam",
        "Yemen"

    ]

    asia_df = df[
        df["Country"].isin(
            asian_countries
        )
    ]

    print("\nASIAN DATA FILTERED!")

    return asia_df


# ==================================================
# FUNCTION 5
# CLIMATE GROUPING
# ==================================================

def climate_grouping(asia_df):

    tropical_countries = [

        "Philippines",
        "Thailand",
        "Indonesia",
        "Malaysia",
        "Singapore",
        "Viet Nam",
        "Cambodia",
        "Lao People's Democratic Republic",
        "Myanmar",
        "Sri Lanka",
        "Maldives",
        "Bangladesh",
        "India"

    ]

    temperate_countries = [

        "Afghanistan",
        "Armenia",
        "Azerbaijan",
        "Bahrain",
        "Bhutan",
        "China",
        "Cyprus",
        "Georgia",
        "Iran (Islamic Republic of)",
        "Iraq",
        "Israel",
        "Japan",
        "Jordan",
        "Kazakhstan",
        "Kuwait",
        "Kyrgyzstan",
        "Lebanon",
        "Mongolia",
        "Nepal",
        "Oman",
        "Pakistan",
        "Qatar",
        "Republic of Korea",
        "Saudi Arabia",
        "State of Palestine",
        "Syrian Arab Republic",
        "Tajikistan",
        "Turkey",
        "Turkmenistan",
        "United Arab Emirates",
        "Uzbekistan",
        "Yemen"

    ]

    asia_df["Climate_Group"] = np.where(

        asia_df["Country"].isin(
            tropical_countries
        ),

        "Tropical",

        np.where(

            asia_df["Country"].isin(
                temperate_countries
            ),

            "Temperate",

            "Unknown"

        )

    )

    print("\nCLIMATE GROUPING COMPLETE!")

    return asia_df


# ==================================================
# FUNCTION 6
# CREATE TRAPPING INDEX
# ==================================================

def create_trapping_index(asia_df):

    asia_df["Trapping_Index"] = np.where(

        asia_df["NO2 AQI Value"] == 0,

        np.nan,

        asia_df["CO AQI Value"]
        /
        asia_df["NO2 AQI Value"]

    )

    asia_df["Trapping_Index"] = asia_df[
        "Trapping_Index"
    ].replace(
        [np.inf, -np.inf],
        np.nan
    )

    asia_df["Trapping_Index"] = asia_df[
        "Trapping_Index"
    ].fillna(0)

    print("\nTRAPPING INDEX CREATED!")

    return asia_df


# ==================================================
# FUNCTION 7
# SEVERITY FLAGGING
# ==================================================

def severity_flagging(asia_df):

    asia_df["Severity"] = np.where(

        asia_df["AQI Category"].isin(
            [
                "Hazardous",
                "Very Unhealthy",
                "Unhealthy"
            ]
        ),

        "Positive Trapping Occurrence",

        "Baseline"

    )

    print("\nSEVERITY FLAGGING COMPLETE!")

    return asia_df


# ==================================================
# FUNCTION 8
# FULL STATISTICAL ANALYSIS
# ==================================================

def statistical_analysis(asia_df):

    print("\nSTATISTICAL ANALYSIS")
    print("====================")

    variables = [

        "AQI Value",
        "CO AQI Value",
        "NO2 AQI Value",
        "Trapping_Index"

    ]

    results = []

    for col in variables:

        stats = {

            "Variable": col,

            "Mean": asia_df[col].mean(),

            "Median": asia_df[col].median(),

            "Standard Deviation": asia_df[col].std(),

            "Variance": asia_df[col].var(),

            "Skewness": skew(
                asia_df[col]
            )

        }

        results.append(stats)

        print(f"\n{col}")
        print(stats)

    stats_df = pd.DataFrame(results)

    stats_df.to_csv(

        "outputs/statistics.csv",

        index=False

    )

    print("\nSTATISTICS CSV SAVED!")

    return stats_df


# ==================================================
# FUNCTION 9
# CORRELATION ANALYSIS
# ==================================================

def correlation_analysis(asia_df):

    corr = asia_df[
        [
            "AQI Value",
            "CO AQI Value",
            "NO2 AQI Value",
            "Trapping_Index"
        ]
    ].corr()

    print("\nCORRELATION MATRIX:")
    print(corr)

    return corr


# ==================================================
# FUNCTION 10
# VISUALIZATIONS + GIFS
# ==================================================

def create_visualizations(asia_df, corr):

    print("\nCREATING VISUALIZATIONS...")

    # ==================================================
    # HISTOGRAM
    # ==================================================

    plt.figure(figsize=(8, 6))

    plt.hist(
        asia_df["Trapping_Index"],
        bins=30,
        edgecolor="black"
    )

    plt.title(
        "Distribution of Trapping Index"
    )

    plt.xlabel("Trapping Index")
    plt.ylabel("Frequency")

    plt.minorticks_off()

    plt.savefig(
        "outputs/histogram_trapping_index.png"
    )

    plt.close()


    # ==================================================
    # BOXPLOT
    # ==================================================

    plt.figure(figsize=(8, 6))

    sns.boxplot(

        x="Climate_Group",
        y="Trapping_Index",
        data=asia_df

    )

    plt.title(
        "Climate Group Comparison"
    )

    plt.minorticks_off()

    plt.savefig(
        "outputs/boxplot_climate_group.png"
    )

    plt.close()


    # ==================================================
    # SCATTER PLOT
    # ==================================================

    plt.figure(figsize=(8, 6))

    sns.scatterplot(

        x="CO AQI Value",
        y="AQI Value",
        hue="Climate_Group",
        data=asia_df

    )

    plt.title("CO vs AQI")

    plt.minorticks_off()

    plt.savefig(
        "outputs/scatter_co_vs_aqi.png"
    )

    plt.close()


    # ==================================================
    # HEATMAP
    # ==================================================

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm"
    )

    plt.title(
        "Correlation Heatmap"
    )

    plt.savefig(
        "outputs/heatmap_correlation.png"
    )

    plt.close()

    print("\nSTATIC VISUALIZATIONS SAVED!")


    # ==================================================
    # SORT DATA FOR SMOOTH GIF
    # ==================================================

    asia_df = asia_df.sort_values(
        by="AQI Value"
    ).reset_index(drop=True)


    # ==================================================
    # GIF 1
    # ==================================================

    total_frames = 30

    gif1_frames = []

    xmax1 = asia_df["CO AQI Value"].max()
    ymax1 = asia_df["AQI Value"].max()

    for i in range(1, total_frames + 1):

        end_index = int(
            len(asia_df) * i / total_frames
        )

        temp_df = asia_df.iloc[:end_index]

        fig, ax = plt.subplots(
            figsize=(9, 6)
        )

        sns.scatterplot(

            x="CO AQI Value",
            y="AQI Value",

            hue="Climate_Group",

            size="Trapping_Index",

            sizes=(20, 200),

            alpha=0.7,

            data=temp_df,

            ax=ax

        )

        ax.set_title(
            f"CO vs AQI Progression ({i}/{total_frames})"
        )

        ax.set_xlabel("CO AQI Value")
        ax.set_ylabel("AQI Value")

        ax.set_xlim(0, xmax1 + 10)
        ax.set_ylim(0, ymax1 + 10)

        ax.minorticks_off()

        ax.grid(alpha=0.3)

        filename = f"outputs/frame_co_{i}.png"

        plt.savefig(
            filename,
            dpi=120
        )

        plt.close()

        gif1_frames.append(
            imageio.imread(filename)
        )

    imageio.mimsave(

        "outputs/animated_co_vs_aqi.gif",

        gif1_frames,

        fps=5,

        loop=0

    )

    print("\nGIF 1 SAVED!")


    # ==================================================
    # GIF 2
    # ==================================================

    gif2_frames = []

    xmax2 = asia_df["NO2 AQI Value"].max()
    ymax2 = asia_df["Trapping_Index"].max()

    for i in range(1, total_frames + 1):

        end_index = int(
            len(asia_df) * i / total_frames
        )

        temp_df = asia_df.iloc[:end_index]

        fig, ax = plt.subplots(
            figsize=(9, 6)
        )

        sns.scatterplot(

            x="NO2 AQI Value",
            y="Trapping_Index",

            hue="Severity",

            size="AQI Value",

            sizes=(20, 200),

            alpha=0.7,

            data=temp_df,

            ax=ax

        )

        ax.set_title(
            f"NO2 vs Trapping Index ({i}/{total_frames})"
        )

        ax.set_xlabel("NO2 AQI Value")
        ax.set_ylabel("Trapping Index")

        ax.set_xlim(0, xmax2 + 10)
        ax.set_ylim(0, ymax2 + 1)

        ax.minorticks_off()

        ax.grid(alpha=0.3)

        filename = f"outputs/frame_no2_{i}.png"

        plt.savefig(
            filename,
            dpi=120
        )

        plt.close()

        gif2_frames.append(
            imageio.imread(filename)
        )

    imageio.mimsave(

        "outputs/animated_no2_vs_trapping.gif",

        gif2_frames,

        fps=5,

        loop=0

    )

    print("\nGIF 2 SAVED!")


# ==================================================
# FUNCTION 11
# COMPARATIVE ANALYSIS
# ==================================================

def comparative_analysis(asia_df):

    comparison = asia_df.groupby(
        "Climate_Group"
    )[

        [
            "AQI Value",
            "CO AQI Value",
            "NO2 AQI Value",
            "Trapping_Index"
        ]

    ].mean()

    print("\nCOMPARATIVE ANALYSIS")
    print("====================")

    print(comparison)

    comparison.to_csv(
        "outputs/comparative_analysis.csv"
    )

    print("\nCOMPARATIVE ANALYSIS CSV SAVED!")

    return comparison


# ==================================================
# FUNCTION 12
# OUTLIER DETECTION
# ==================================================

def outlier_detection(asia_df):

    Q1 = asia_df[
        "Trapping_Index"
    ].quantile(0.25)

    Q3 = asia_df[
        "Trapping_Index"
    ].quantile(0.75)

    IQR = Q3 - Q1

    outliers = asia_df[

        (
            asia_df["Trapping_Index"]
            < (Q1 - 1.5 * IQR)
        )

        |

        (
            asia_df["Trapping_Index"]
            > (Q3 + 1.5 * IQR)
        )

    ]

    print("\nOUTLIERS DETECTED:")
    print(outliers)

    outliers.to_csv(

        "outputs/outliers_detected.csv",

        index=False

    )


# ==================================================
# FUNCTION 13
# SAVE FINAL DATASET
# ==================================================

def save_final_dataset(asia_df):

    asia_df.to_csv(

        "outputs/final_filtered_dataset.csv",

        index=False

    )

    print("\nFINAL DATASET SAVED!")


# ==================================================
# MAIN PROGRAM
# ==================================================

def main():

    create_output_folder()

    df = load_data()

    df = clean_data(df)

    asia_df = filter_asian_data(df)

    asia_df = climate_grouping(asia_df)

    asia_df = create_trapping_index(asia_df)

    asia_df = severity_flagging(asia_df)

    statistical_analysis(asia_df)

    corr = correlation_analysis(asia_df)

    create_visualizations(
        asia_df,
        corr
    )

    comparative_analysis(asia_df)

    outlier_detection(asia_df)

    save_final_dataset(asia_df)

    print("\nPIPELINE EXECUTED SUCCESSFULLY!")


# ==================================================
# RUN PROGRAM
# ==================================================

if __name__ == "__main__":

    main()
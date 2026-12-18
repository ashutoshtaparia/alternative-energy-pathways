"""Create figures for the Alternative Energy Pathways model."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = BASE_DIR / "figures"

SHORT_LABELS = {
    "Petrol E10": "Petrol E10",
    "E85 ethanol flexifuel": "E85",
    "Biodiesel B100 (FAME)": "Biodiesel B100",
    "HVO100 renewable diesel": "HVO100",
    "Fossil diesel reference": "Fossil diesel",
    "CNG (methane proxy) 200 bar 15C": "CNG, 200 bar",
    "F1 Advanced Sustainable petrol": "F1 sustainable petrol",
    "Hydrogen combustion 700 bar": "Hydrogen combustion",
    "Hydrogen fuel cell 700 bar": "Hydrogen fuel cell",
    "Battery electric": "Battery electric",
}


def load_results():
    central = pd.read_csv(RESULTS_DIR / "central-case-v1.csv")
    sensitivity = pd.read_csv(RESULTS_DIR / "sensitivity-v1.csv")

    ranges = (
        sensitivity.groupby("pathway")
        .agg(
            mass_min=("carrier_or_pack_mass_kg", "min"),
            mass_max=("carrier_or_pack_mass_kg", "max"),
            volume_min=("storage_volume_l", "min"),
            volume_max=("storage_volume_l", "max"),
        )
        .reset_index()
    )

    data = central.merge(ranges, on="pathway", how="left")
    data["label"] = data["pathway"].map(SHORT_LABELS)
    return data


def save_figure(fig, filename):
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURES_DIR / filename
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path}")


def storage_volume_figure(data):
    plot_data = data.sort_values("storage_volume_l", ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    y = range(len(plot_data))
    xerr = [
        plot_data["storage_volume_l"] - plot_data["volume_min"],
        plot_data["volume_max"] - plot_data["storage_volume_l"],
    ]

    ax.barh(y, plot_data["storage_volume_l"], color="#3B82F6", alpha=0.85)
    ax.errorbar(
        plot_data["storage_volume_l"],
        y,
        xerr=xerr,
        fmt="none",
        ecolor="black",
        capsize=3,
        linewidth=1,
    )

    for index, row in enumerate(plot_data.itertuples()):
        ax.text(
            row.volume_max + 8,
            index,
            f"{row.storage_volume_l:.1f} L",
            va="center",
            fontsize=9,
        )

    ax.set_yticks(list(y), plot_data["label"])
    ax.set_xlabel("Storage volume for 100 kWh useful energy (L)")
    ax.set_title("Storage volume by pathway")
    ax.set_xlim(0, plot_data["volume_max"].max() * 1.25)
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)

    fig.text(
        0.01,
        -0.02,
        "Central case with sensitivity range. Fuel tank structure excluded; "
        "battery pack volume provisional.",
        fontsize=8,
    )
    save_figure(fig, "figure-1-storage-volume.png")


def mass_figure(data):
    fuel_data = data[data["pathway"] != "Battery electric"].sort_values(
        "carrier_or_pack_mass_kg", ascending=True
    )
    bev = data[data["pathway"] == "Battery electric"].iloc[0]

    fig, (ax_fuel, ax_bev) = plt.subplots(
        1,
        2,
        figsize=(10, 6),
        gridspec_kw={"width_ratios": [3, 1]},
        sharey=False,
    )

    y = range(len(fuel_data))
    xerr = [
        fuel_data["carrier_or_pack_mass_kg"] - fuel_data["mass_min"],
        fuel_data["mass_max"] - fuel_data["carrier_or_pack_mass_kg"],
    ]
    ax_fuel.barh(
        y,
        fuel_data["carrier_or_pack_mass_kg"],
        color="#10B981",
        alpha=0.85,
    )
    ax_fuel.errorbar(
        fuel_data["carrier_or_pack_mass_kg"],
        y,
        xerr=xerr,
        fmt="none",
        ecolor="black",
        capsize=3,
        linewidth=1,
    )
    for index, row in enumerate(fuel_data.itertuples()):
        ax_fuel.text(
            row.mass_max + 1,
            index,
            f"{row.carrier_or_pack_mass_kg:.1f} kg",
            va="center",
            fontsize=9,
        )

    ax_fuel.set_yticks(list(y), fuel_data["label"])
    ax_fuel.set_xlabel("Fuel carrier mass (kg)")
    ax_fuel.set_title("Fuel pathways")
    ax_fuel.set_xlim(0, fuel_data["mass_max"].max() * 1.30)
    ax_fuel.grid(axis="x", alpha=0.25)
    ax_fuel.set_axisbelow(True)

    bev_error = [
        [bev["carrier_or_pack_mass_kg"] - bev["mass_min"]],
        [bev["mass_max"] - bev["carrier_or_pack_mass_kg"]],
    ]
    ax_bev.barh(
        [0],
        [bev["carrier_or_pack_mass_kg"]],
        height=0.35,
        color="#F59E0B",
        alpha=0.9,
    )
    ax_bev.set_ylim(-0.6, 0.6)
    ax_bev.errorbar(
        [bev["carrier_or_pack_mass_kg"]],
        [0],
        xerr=bev_error,
        fmt="none",
        ecolor="black",
        capsize=3,
        linewidth=1,
    )
    ax_bev.text(
        bev["mass_max"] + 15,
        0,
        f"{bev['carrier_or_pack_mass_kg']:.1f} kg",
        va="center",
        fontsize=9,
    )
    ax_bev.set_yticks([0], ["Battery electric"])
    ax_bev.set_xlabel("Battery pack mass (kg)")
    ax_bev.set_title("Battery electric")
    ax_bev.set_xlim(0, bev["mass_max"] * 1.30)
    ax_bev.grid(axis="x", alpha=0.25)
    ax_bev.set_axisbelow(True)

    fig.suptitle("Carrier or pack mass for 100 kWh useful energy")
    fig.text(
        0.01,
        -0.02,
        "Central case with sensitivity range. Fuel tank structure excluded; "
        "battery value is complete pack mass.",
        fontsize=8,
    )
    save_figure(fig, "figure-2-carrier-mass.png")


def co2_figure(data):
    plot_data = data.sort_values(
        ["fossil_accounted_tailpipe_co2_kg", "physical_tailpipe_co2_kg"],
        ascending=True,
    )

    fig, ax = plt.subplots(figsize=(10, 6.5))
    y = list(range(len(plot_data)))
    height = 0.36

    ax.barh(
        [value + height / 2 for value in y],
        plot_data["physical_tailpipe_co2_kg"],
        height=height,
        label="Physical tailpipe CO$_2$",
        color="#6B7280",
        alpha=0.9,
    )
    ax.barh(
        [value - height / 2 for value in y],
        plot_data["fossil_accounted_tailpipe_co2_kg"],
        height=height,
        label="Fossil-accounted tailpipe CO$_2$",
        color="#DC2626",
        alpha=0.9,
    )

    for index, row in enumerate(plot_data.itertuples()):
        ax.text(
            row.physical_tailpipe_co2_kg + 2,
            index + height / 2,
            f"{row.physical_tailpipe_co2_kg:.1f}",
            va="center",
            fontsize=8,
        )
        ax.text(
            row.fossil_accounted_tailpipe_co2_kg + 2,
            index - height / 2,
            f"{row.fossil_accounted_tailpipe_co2_kg:.1f}",
            va="center",
            fontsize=8,
        )

    ax.set_yticks(y, plot_data["label"])
    ax.set_xlabel("Tailpipe CO$_2$ for 100 kWh useful energy (kg)")
    ax.set_title("Physical and fossil-accounted tailpipe CO$_2$")
    ax.set_xlim(0, plot_data["physical_tailpipe_co2_kg"].max() * 1.18)
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower right")

    fig.text(
        0.01,
        -0.02,
        "Tailpipe boundary only. Zero fossil-accounted CO$_2$ does not mean "
        "zero lifecycle emissions.",
        fontsize=8,
    )
    save_figure(fig, "figure-3-tailpipe-co2.png")


def main():
    data = load_results()
    storage_volume_figure(data)
    mass_figure(data)
    co2_figure(data)


if __name__ == "__main__":
    main()

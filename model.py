import csv
from pathlib import Path



"""Alternative energy pathways model.

Step 1 validates the energy arithmetic against Project 5 before
any new pathway calculations are added.
"""

KW_TO_HP = 1.341022


def validate_project_5():
    fuel_flow_kg_per_h = 100.0
    lhv_mj_per_kg = 43.5

    fuel_flow_kg_per_s = fuel_flow_kg_per_h / 3600
    fuel_flow_g_per_s = fuel_flow_kg_per_s * 1000

    # kg/s x MJ/kg = MJ/s = MW, so multiply by 1000 for kW.
    thermal_power_kw = fuel_flow_kg_per_s * lhv_mj_per_kg * 1000

    useful_45_kw = thermal_power_kw * 0.45
    useful_50_kw = thermal_power_kw * 0.50

    print("Project 5 validation")
    print(f"Fuel flow: {fuel_flow_g_per_s:.2f} g/s")
    print(f"Theoretical thermal power: {thermal_power_kw:.1f} kW")
    print(
        f"Useful power at 45%: {useful_45_kw:.1f} kW "
        f"({useful_45_kw * KW_TO_HP:.1f} hp)"
    )
    print(
        f"Useful power at 50%: {useful_50_kw:.1f} kW "
        f"({useful_50_kw * KW_TO_HP:.1f} hp)"
    )

    expected = {
        "fuel_flow_g_per_s": (fuel_flow_g_per_s, 27.78),
        "thermal_power_kw": (thermal_power_kw, 1208.3),
        "useful_45_kw": (useful_45_kw, 543.8),
        "useful_50_kw": (useful_50_kw, 604.2),
    }

    for name, (actual, target) in expected.items():
        if abs(actual - target) > 0.1:
            raise AssertionError(
                f"Validation failed for {name}: got {actual:.3f}, expected {target:.1f}"
            )

    print("Validation passed.")




def petrol_hand_check():
    useful_energy_kwh = 100.0
    useful_energy_mj = useful_energy_kwh * 3.6
    efficiency = 0.25
    lhv_mj_per_kg = 43.4
    density_kg_per_l = 0.745
    physical_co2_g_per_mj = 69.3
    fossil_co2_g_per_mj = 69.3

    fuel_energy_mj = useful_energy_mj / efficiency
    fuel_mass_kg = fuel_energy_mj / lhv_mj_per_kg
    fuel_volume_l = fuel_mass_kg / density_kg_per_l
    physical_co2_kg = fuel_energy_mj * physical_co2_g_per_mj / 1000
    fossil_co2_kg = fuel_energy_mj * fossil_co2_g_per_mj / 1000

    print()
    print("Petrol E10 hand check")
    print(f"Useful energy: {useful_energy_kwh:.1f} kWh ({useful_energy_mj:.1f} MJ)")
    print(f"Fuel energy required: {fuel_energy_mj:.1f} MJ")
    print(f"Fuel mass: {fuel_mass_kg:.1f} kg")
    print(f"Fuel volume: {fuel_volume_l:.1f} L")
    print(f"Physical tailpipe CO2: {physical_co2_kg:.1f} kg")
    print(f"Fossil-accounted tailpipe CO2: {fossil_co2_kg:.1f} kg")

    expected = {
        "fuel_energy_mj": (fuel_energy_mj, 1440.0),
        "fuel_mass_kg": (fuel_mass_kg, 33.2),
        "fuel_volume_l": (fuel_volume_l, 44.5),
        "physical_co2_kg": (physical_co2_kg, 99.8),
        "fossil_co2_kg": (fossil_co2_kg, 99.8),
    }

    for name, (actual, target) in expected.items():
        if abs(actual - target) > 0.1:
            raise AssertionError(
                f"Hand check failed for {name}: got {actual:.3f}, expected {target:.1f}"
            )

    print("Petrol hand check passed.")


def central_case():
    base_dir = Path(__file__).resolve().parent
    properties_path = base_dir / "data" / "properties-v1.0.csv"
    results_path = base_dir / "results" / "central-case-v1.csv"

    useful_energy_mj = 100.0 * 3.6
    results = []

    with properties_path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        pathway = row["pathway"]

        if row["lhv_mj_per_kg"]:
            efficiency = float(row["efficiency_central"])
            lhv = float(row["lhv_mj_per_kg"])
            density = float(row["stored_density_kg_per_l"])
            physical_factor = float(row["physical_tailpipe_co2_g_per_mj"])
            fossil_factor = float(row["fossil_accounted_tailpipe_co2_g_per_mj"])
            fossil_high_factor = row["fossil_accounted_tailpipe_co2_high_g_per_mj"]

            input_energy_mj = useful_energy_mj / efficiency
            carrier_mass_kg = input_energy_mj / lhv
            storage_volume_l = carrier_mass_kg / density
            physical_co2_kg = input_energy_mj * physical_factor / 1000
            fossil_co2_kg = input_energy_mj * fossil_factor / 1000
            fossil_co2_high_kg = (
                input_energy_mj * float(fossil_high_factor) / 1000
                if fossil_high_factor
                else fossil_co2_kg
            )

            results.append(
                {
                    "pathway": pathway,
                    "efficiency_central": efficiency,
                    "input_energy_mj": input_energy_mj,
                    "input_electricity_kwh": "",
                    "stored_energy_kwh": "",
                    "carrier_or_pack_mass_kg": carrier_mass_kg,
                    "storage_volume_l": storage_volume_l,
                    "physical_tailpipe_co2_kg": physical_co2_kg,
                    "fossil_accounted_tailpipe_co2_kg": fossil_co2_kg,
                    "fossil_accounted_tailpipe_co2_high_kg": fossil_co2_high_kg,
                }
            )

        elif pathway == "Battery electric grid view":
            grid_efficiency = float(row["efficiency_central"])
            grid_electricity_kwh = 100.0 / grid_efficiency

            results.append(
                {
                    "pathway": "Battery electric",
                    "efficiency_central": grid_efficiency,
                    "input_energy_mj": grid_electricity_kwh * 3.6,
                    "input_electricity_kwh": grid_electricity_kwh,
                    "stored_energy_kwh": "",
                    "carrier_or_pack_mass_kg": "",
                    "storage_volume_l": "",
                    "physical_tailpipe_co2_kg": 0.0,
                    "fossil_accounted_tailpipe_co2_kg": 0.0,
                    "fossil_accounted_tailpipe_co2_high_kg": 0.0,
                }
            )

        elif pathway == "Battery electric storage view":
            battery_efficiency = float(row["efficiency_central"])
            stored_energy_kwh = 100.0 / battery_efficiency
            pack_specific_energy = float(row["pack_specific_energy_wh_per_kg"])
            pack_volumetric_density = float(
                row["pack_volumetric_density_wh_per_l"]
            )
            pack_mass_kg = stored_energy_kwh * 1000 / pack_specific_energy
            pack_volume_l = stored_energy_kwh * 1000 / pack_volumetric_density

            # Add storage values to the Battery electric row created above.
            results[-1]["stored_energy_kwh"] = stored_energy_kwh
            results[-1]["carrier_or_pack_mass_kg"] = pack_mass_kg
            results[-1]["storage_volume_l"] = pack_volume_l

    print()
    print("Central case: 100 kWh useful energy at the wheels")
    print(
        f"{'Pathway':42} {'Input MJ':>9} {'Mass kg':>9} "
        f"{'Volume L':>9} {'Physical CO2':>13} {'Fossil CO2':>11}"
    )

    for result in results:
        print(
            f"{result['pathway']:42} "
            f"{result['input_energy_mj']:9.1f} "
            f"{result['carrier_or_pack_mass_kg']:9.1f} "
            f"{result['storage_volume_l']:9.1f} "
            f"{result['physical_tailpipe_co2_kg']:13.1f} "
            f"{result['fossil_accounted_tailpipe_co2_kg']:11.1f}"
        )

    bev = results[-1]
    print()
    print(
        "Battery electric detail: "
        f"{bev['input_electricity_kwh']:.1f} kWh from grid, "
        f"{bev['stored_energy_kwh']:.1f} kWh stored, "
        f"{bev['carrier_or_pack_mass_kg']:.1f} kg pack, "
        f"{bev['storage_volume_l']:.1f} L pack volume (provisional)."
    )

    results_path.parent.mkdir(parents=True, exist_ok=True)
    with results_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Saved: {results_path}")


def sensitivity_case():
    base_dir = Path(__file__).resolve().parent
    properties_path = base_dir / "data" / "properties-v1.0.csv"
    results_path = base_dir / "results" / "sensitivity-v1.csv"
    useful_energy_mj = 100.0 * 3.6
    results = []

    with properties_path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        if not row["lhv_mj_per_kg"]:
            continue

        for scenario, efficiency_key in [
            ("low_efficiency", "efficiency_low"),
            ("central_efficiency", "efficiency_central"),
            ("high_efficiency", "efficiency_high"),
        ]:
            efficiency = float(row[efficiency_key])
            input_energy_mj = useful_energy_mj / efficiency
            carrier_mass_kg = input_energy_mj / float(row["lhv_mj_per_kg"])
            storage_volume_l = carrier_mass_kg / float(
                row["stored_density_kg_per_l"]
            )
            physical_co2_kg = (
                input_energy_mj
                * float(row["physical_tailpipe_co2_g_per_mj"])
                / 1000
            )
            fossil_co2_kg = (
                input_energy_mj
                * float(row["fossil_accounted_tailpipe_co2_g_per_mj"])
                / 1000
            )
            fossil_high_factor = row[
                "fossil_accounted_tailpipe_co2_high_g_per_mj"
            ]
            fossil_co2_high_kg = (
                input_energy_mj * float(fossil_high_factor) / 1000
                if fossil_high_factor
                else fossil_co2_kg
            )

            results.append(
                {
                    "pathway": row["pathway"],
                    "scenario": scenario,
                    "efficiency": efficiency,
                    "input_energy_mj": input_energy_mj,
                    "carrier_or_pack_mass_kg": carrier_mass_kg,
                    "storage_volume_l": storage_volume_l,
                    "physical_tailpipe_co2_kg": physical_co2_kg,
                    "fossil_accounted_tailpipe_co2_kg": fossil_co2_kg,
                    "fossil_accounted_tailpipe_co2_high_kg": fossil_co2_high_kg,
                    "pack_specific_energy_wh_per_kg": "",
                    "pack_volumetric_density_wh_per_l": "",
                }
            )

    bev_row = next(
        row for row in rows if row["pathway"] == "Battery electric storage view"
    )
    stored_energy_kwh = 100.0 / float(bev_row["efficiency_central"])

    for scenario, specific_key, volumetric_key in [
        (
            "low_pack_density",
            "pack_specific_energy_low_wh_per_kg",
            "pack_volumetric_density_low_wh_per_l",
        ),
        (
            "central_pack_density",
            "pack_specific_energy_wh_per_kg",
            "pack_volumetric_density_wh_per_l",
        ),
        (
            "high_pack_density",
            "pack_specific_energy_high_wh_per_kg",
            "pack_volumetric_density_high_wh_per_l",
        ),
    ]:
        specific_energy = float(bev_row[specific_key])
        volumetric_density = float(bev_row[volumetric_key])

        results.append(
            {
                "pathway": "Battery electric",
                "scenario": scenario,
                "efficiency": float(bev_row["efficiency_central"]),
                "input_energy_mj": stored_energy_kwh * 3.6,
                "carrier_or_pack_mass_kg": stored_energy_kwh
                * 1000
                / specific_energy,
                "storage_volume_l": stored_energy_kwh
                * 1000
                / volumetric_density,
                "physical_tailpipe_co2_kg": 0.0,
                "fossil_accounted_tailpipe_co2_kg": 0.0,
                "fossil_accounted_tailpipe_co2_high_kg": 0.0,
                "pack_specific_energy_wh_per_kg": specific_energy,
                "pack_volumetric_density_wh_per_l": volumetric_density,
            }
        )

    print()
    print("Sensitivity ranges: best case to worst case")
    print(
        f"{'Pathway':42} {'Mass kg':>17} {'Volume L':>17} "
        f"{'Fossil CO2 kg':>17}"
    )

    pathways = []
    for result in results:
        if result["pathway"] not in pathways:
            pathways.append(result["pathway"])

    for pathway in pathways:
        pathway_results = [
            result for result in results if result["pathway"] == pathway
        ]
        mass_values = [
            result["carrier_or_pack_mass_kg"] for result in pathway_results
        ]
        volume_values = [
            result["storage_volume_l"] for result in pathway_results
        ]
        fossil_values = [
            result["fossil_accounted_tailpipe_co2_kg"]
            for result in pathway_results
        ]

        print(
            f"{pathway:42} "
            f"{min(mass_values):7.1f}-{max(mass_values):7.1f} "
            f"{min(volume_values):7.1f}-{max(volume_values):7.1f} "
            f"{min(fossil_values):7.1f}-{max(fossil_values):7.1f}"
        )

    results_path.parent.mkdir(parents=True, exist_ok=True)
    with results_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Saved: {results_path}")


def property_sensitivity_case():
    base_dir = Path(__file__).resolve().parent
    properties_path = base_dir / "data" / "properties-v1.0.csv"
    results_path = base_dir / "results" / "property-sensitivity-v1.csv"
    useful_energy_mj = 100.0 * 3.6
    results = []

    with properties_path.open(newline="", encoding="utf-8") as file:
        rows = {row["pathway"]: row for row in csv.DictReader(file)}

    f1 = rows["F1 Advanced Sustainable petrol"]
    f1_input_mj = useful_energy_mj / float(f1["efficiency_central"])

    for lhv_label, lhv_key in [
        ("low", "lhv_low_mj_per_kg"),
        ("central", "lhv_mj_per_kg"),
        ("high", "lhv_high_mj_per_kg"),
    ]:
        lhv = float(f1[lhv_key])
        mass_kg = f1_input_mj / lhv

        for density_label, density_key in [
            ("low", "stored_density_low_kg_per_l"),
            ("central", "stored_density_kg_per_l"),
            ("high", "stored_density_high_kg_per_l"),
        ]:
            density = float(f1[density_key])
            results.append(
                {
                    "pathway": "F1 Advanced Sustainable petrol",
                    "scenario": f"lhv_{lhv_label}_density_{density_label}",
                    "input_energy_mj": f1_input_mj,
                    "lhv_mj_per_kg": lhv,
                    "stored_density_kg_per_l": density,
                    "carrier_mass_kg": mass_kg,
                    "storage_volume_l": mass_kg / density,
                    "physical_tailpipe_co2_kg": f1_input_mj
                    * float(f1["physical_tailpipe_co2_g_per_mj"])
                    / 1000,
                    "fossil_accounted_tailpipe_co2_kg": 0.0,
                    "fossil_accounted_tailpipe_co2_high_kg": f1_input_mj
                    * float(f1["fossil_accounted_tailpipe_co2_high_g_per_mj"])
                    / 1000,
                }
            )

    hvo = rows["HVO100 renewable diesel"]
    hvo_input_mj = useful_energy_mj / float(hvo["efficiency_central"])
    hvo_density = float(hvo["stored_density_kg_per_l"])

    for lhv_label, lhv_key in [
        ("low", "lhv_low_mj_per_kg"),
        ("central", "lhv_mj_per_kg"),
        ("high", "lhv_high_mj_per_kg"),
    ]:
        lhv = float(hvo[lhv_key])
        mass_kg = hvo_input_mj / lhv
        results.append(
            {
                "pathway": "HVO100 renewable diesel",
                "scenario": f"lhv_{lhv_label}",
                "input_energy_mj": hvo_input_mj,
                "lhv_mj_per_kg": lhv,
                "stored_density_kg_per_l": hvo_density,
                "carrier_mass_kg": mass_kg,
                "storage_volume_l": mass_kg / hvo_density,
                "physical_tailpipe_co2_kg": hvo_input_mj
                * float(hvo["physical_tailpipe_co2_g_per_mj"])
                / 1000,
                "fossil_accounted_tailpipe_co2_kg": 0.0,
                "fossil_accounted_tailpipe_co2_high_kg": 0.0,
            }
        )

    cng = rows["CNG (methane proxy) 200 bar 15C"]
    cng_input_mj = useful_energy_mj / float(cng["efficiency_central"])
    cng_mass_kg = cng_input_mj / float(cng["lhv_mj_per_kg"])
    cng_volume_l = cng_mass_kg / float(cng["stored_density_kg_per_l"])

    for scenario, co2_factor in [
        ("methane_stoichiometric_factor", 54.9),
        ("ipcc_natural_gas_factor", 56.1),
    ]:
        co2_kg = cng_input_mj * co2_factor / 1000
        results.append(
            {
                "pathway": "CNG (methane proxy) 200 bar 15C",
                "scenario": scenario,
                "input_energy_mj": cng_input_mj,
                "lhv_mj_per_kg": float(cng["lhv_mj_per_kg"]),
                "stored_density_kg_per_l": float(
                    cng["stored_density_kg_per_l"]
                ),
                "carrier_mass_kg": cng_mass_kg,
                "storage_volume_l": cng_volume_l,
                "physical_tailpipe_co2_kg": co2_kg,
                "fossil_accounted_tailpipe_co2_kg": co2_kg,
                "fossil_accounted_tailpipe_co2_high_kg": co2_kg,
            }
        )

    print()
    print("Property sensitivity at central efficiency")

    f1_results = [
        result
        for result in results
        if result["pathway"] == "F1 Advanced Sustainable petrol"
    ]
    print(
        "F1 Advanced Sustainable petrol: "
        f"mass {min(r['carrier_mass_kg'] for r in f1_results):.1f}-"
        f"{max(r['carrier_mass_kg'] for r in f1_results):.1f} kg, "
        f"volume {min(r['storage_volume_l'] for r in f1_results):.1f}-"
        f"{max(r['storage_volume_l'] for r in f1_results):.1f} L, "
        f"fossil-accounted CO2 upper bound "
        f"{f1_results[0]['fossil_accounted_tailpipe_co2_high_kg']:.1f} kg."
    )

    hvo_results = [
        result
        for result in results
        if result["pathway"] == "HVO100 renewable diesel"
    ]
    print(
        "HVO100 renewable diesel: "
        f"mass {min(r['carrier_mass_kg'] for r in hvo_results):.2f}-"
        f"{max(r['carrier_mass_kg'] for r in hvo_results):.2f} kg, "
        f"volume {min(r['storage_volume_l'] for r in hvo_results):.2f}-"
        f"{max(r['storage_volume_l'] for r in hvo_results):.2f} L."
    )

    cng_results = [
        result
        for result in results
        if result["pathway"] == "CNG (methane proxy) 200 bar 15C"
    ]
    print(
        "CNG tailpipe CO2: "
        f"{cng_results[0]['fossil_accounted_tailpipe_co2_kg']:.1f} kg "
        "with methane factor, "
        f"{cng_results[1]['fossil_accounted_tailpipe_co2_kg']:.1f} kg "
        "with IPCC natural-gas factor."
    )

    results_path.parent.mkdir(parents=True, exist_ok=True)
    with results_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Saved: {results_path}")


if __name__ == "__main__":
    validate_project_5()
    petrol_hand_check()
    central_case()
    sensitivity_case()
    property_sensitivity_case()

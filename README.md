# Alternative Energy Pathways

A reproducible quantitative comparison of nine energy carriers across ten passenger-car powertrain pathways, normalised to **100 kWh of useful energy at the wheels**.

This project is based on the research Ashutosh Taparia carried out for his Cardiff University MSc thesis, *Alternative Sources of Energy for Fossil Fuel Vehicles*, and extends that research with a later quantitative modelling study. The public report contains the new modelling study. The complete original thesis is withheld from the public package because it contains third-party figures whose redistribution permissions have not been confirmed. The modelling results were not part of the original MSc submission.

## Pathways

Petrol E10, E85 ethanol flexifuel, biodiesel B100 (FAME), HVO100 renewable diesel, fossil diesel, CNG represented as a methane proxy, Formula 1 Advanced Sustainable petrol, hydrogen combustion, hydrogen fuel cell and battery electric.

## Key findings

- No pathway wins on every measure.
- Diesel-family liquids are the most storage-compact in the central case.
- HVO100 is the strongest drop-in liquid pathway within the stated boundary.
- Formula 1 Advanced Sustainable petrol retains near-petrol storage with a modest penalty.
- Hydrogen has low carrier mass but high storage volume.
- Hydrogen fuel cell clearly outperforms hydrogen combustion.
- Battery electric is the most efficient pathway but has by far the heaviest storage system.
- CNG offers little tailpipe CO2 advantage over diesel once pathway efficiency is included.

## Run the model

```bash
python model.py
python figures.py
```

On Windows, the Python launcher can also be used: `py model.py` and `py figures.py`.

The model first reproduces the validation case from [Project 5: Fuel Mass Flow and Powertrain Thermodynamics](https://github.com/ashutoshtaparia/f1-projects/tree/main/05-fuel-mass-flow), then runs the petrol hand check, central case, efficiency sensitivity and property sensitivity.

## Repository structure

```text
model.py                 Main calculations and validation checks
figures.py               Figure generation
data/                    Locked model inputs
results/                 Generated CSV results
figures/                 Generated PNG figures
notes/                   Project notes and AI-use log
report/                  Public modelling report PDF
CITATION.cff             Citation metadata
.zenodo.json             Zenodo release metadata
```

## Boundaries and limitations

- Efficiency means tank or battery to wheel for a typical passenger car in mixed driving.
- Physical and fossil-accounted tailpipe CO2 are reported separately.
- Fuel tank structural mass and volume are excluded; battery pack values include pack overheads.
- Battery pack volumetric density is provisional.
- The Formula 1 sustainable petrol physical CO2 factor is provisional.
- Lifecycle emissions, electricity generation mix, methane leakage, NOx, particulates, cost and infrastructure are excluded.
- Zero fossil-accounted tailpipe CO2 does not mean zero lifecycle emissions.

## AI-use disclosure

AI assistance was used for literature searching, structure, language, code checking and document preparation. The author owns the question, data choices, analysis and claims. The detailed log is in `notes/ai-use-log.md`.

## Citation

Please cite the Zenodo release DOI once published. Until then, cite this repository and the report title, author and version.

## Citation

Version 1.0.0 is archived on Zenodo with DOI [10.5281/zenodo.25396999](https://doi.org/10.5281/zenodo.25396999). The all-versions DOI is [10.5281/zenodo.25396998](https://doi.org/10.5281/zenodo.25396998).

## Licences

Code is licensed under the MIT licence in `LICENSE`. Report text by the author, data, generated results and original figures are licensed under CC BY 4.0 as described in `LICENSE-CONTENT.md`. The original thesis appendix is withheld from the public package pending third-party figure permissions; see `NOTICE.md`.

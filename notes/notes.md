# Alternative Energy Pathways: project notes

## Purpose

Quantitative follow-on to the Cardiff MSc thesis *Alternative Sources of Energy for Fossil Fuel Vehicles*. The model compares nine energy carriers across ten powertrain pathways for 100 kWh of useful energy at the wheels.

## Pathways

- Petrol E10
- E85 ethanol flexifuel
- Biodiesel B100, FAME
- HVO100 renewable diesel
- Fossil diesel reference
- CNG, represented as a methane proxy
- Formula 1 Advanced Sustainable petrol
- Hydrogen combustion
- Hydrogen fuel cell
- Battery electric

## Main decisions

- Normalise to useful energy at the wheels, not fuel volume or vehicle range.
- Report physical tailpipe CO2 and fossil-accounted tailpipe CO2 side by side.
- Model CNG consistently as pure methane.
- Report battery electric on grid-to-wheel and battery-to-wheel boundaries.
- Use hydrogen-combustion efficiency of 23-29%, central 26%.
- Keep lifecycle emissions separate from tailpipe accounting.

## Validation

Project 5 validation reproduced exactly:

- Fuel flow: 27.78 g/s
- Theoretical thermal power: 1208.3 kW
- Useful power at 45%: 543.8 kW, 729.2 hp
- Useful power at 50%: 604.2 kW, 810.2 hp

Project 5 GitHub link:
https://github.com/ashutoshtaparia/f1-projects/tree/main/05-fuel-mass-flow

Petrol E10 hand check:

- Fuel energy required: 1440 MJ
- Fuel mass: 33.2 kg
- Fuel volume: 44.5 L
- Physical tailpipe CO2: 99.8 kg
- Fossil-accounted tailpipe CO2: 99.8 kg

## Files produced

- `data/properties-v1.0.csv`: locked model inputs
- `results/central-case-v1.csv`: central-case results
- `results/sensitivity-v1.csv`: efficiency and battery-pack sensitivity
- `results/property-sensitivity-v1.csv`: selected property sensitivity
- `figures/figure-1-storage-volume.png`
- `figures/figure-2-carrier-mass.png`
- `figures/figure-3-tailpipe-co2.png`
- `report/alternative-energy-pathways-report.pdf`: public modelling report based on the MSc thesis research

## Interpretation

- No pathway wins on every measure.
- Diesel-family liquids are most storage-compact in the central case.
- HVO100 is the strongest drop-in liquid pathway in this boundary.
- Formula 1 Advanced Sustainable petrol keeps near-petrol storage with a modest penalty.
- Hydrogen is light in carrier mass but bulky in storage volume.
- Hydrogen fuel cell clearly outperforms hydrogen combustion.
- Battery electric is most efficient but has by far the heaviest storage system.
- CNG offers little tailpipe CO2 advantage over diesel once pathway efficiency is included.
- Biodiesel should be split into FAME and HVO because they perform differently.

## Limitations to remember

- Fuel tank structural mass and volume are excluded.
- Battery pack mass includes complete pack overheads, so storage comparison is asymmetric.
- Battery pack volumetric density remains provisional.
- Formula 1 sustainable petrol physical CO2 factor remains provisional.
- Lifecycle emissions, electricity generation mix, methane leakage, NOx, particulates, cost and infrastructure are excluded.
- Zero fossil-accounted tailpipe CO2 does not mean zero lifecycle emissions.

## Future work

- Add well-to-wheel greenhouse-gas accounting as a separate boundary.
- Add pressure-vessel mass and installed volume.
- Add vehicle-level packaging and range cases.
- Add cost per useful kWh.
- Test electricity carbon-intensity sensitivity.
- Replace provisional battery-volume and F1 physical-CO2 inputs with stronger primary sources.

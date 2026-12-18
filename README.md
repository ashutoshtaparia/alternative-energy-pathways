# Alternative Energy Pathways

I built this project to put numbers on a question from my Cardiff University MSc thesis, *Alternative Sources of Energy for Fossil Fuel Vehicles*. The thesis compared the options in words. This work goes back to that research and asks what each pathway needs to deliver **100 kWh of useful energy at the wheels**.

The public report covers the modelling study. I have kept the complete original thesis out of this repository because some figures in it came from other sources and I have not confirmed permission to redistribute them. The modelling was done after the MSc, so it was not part of the original submission.

## What I compared

There are nine energy carriers and ten pathways: petrol E10, E85, biodiesel B100 (FAME), HVO100, fossil diesel, CNG using methane as the proxy, Formula 1 Advanced Sustainable petrol, hydrogen combustion, hydrogen fuel cell and battery electric.

## What came out

- Nothing wins across the board.
- In the central case, the diesel-family liquids need the least storage volume.
- HVO100 came out as the strongest drop-in liquid option within the limits of this model.
- The Formula 1 sustainable petrol stays close to ordinary petrol on storage, with a small penalty.
- Hydrogen is light to carry but takes a lot of room.
- A fuel cell uses hydrogen much better than burning it in an engine.
- Battery electric uses the least input energy, but the pack is far heavier than any fuel load here.
- Once efficiency is included, CNG has very little tailpipe CO2 advantage over diesel in this comparison.

## Running it

```bash
python model.py
python figures.py
```

On Windows, `py model.py` and `py figures.py` work as well.

`model.py` starts by reproducing my [Project 5 fuel mass flow case](https://github.com/ashutoshtaparia/f1-projects/tree/main/05-fuel-mass-flow). It then checks the petrol calculation by hand before running the central case and the sensitivity studies.

## Files

```text
model.py                 Calculations and checks
figures.py               Plots
data/                    Input values used by the model
results/                 CSV outputs
figures/                 Plot images
notes/                   Working notes and AI-use log
report/                  Modelling report PDF
CITATION.cff             Citation details
.zenodo.json             Zenodo release details
```

## Limits of the comparison

Efficiency here means tank or battery to wheel for a typical passenger car in mixed driving. It is not peak engine efficiency.

I report physical tailpipe CO2 and fossil-accounted tailpipe CO2 separately. That matters for fuels such as E85, HVO100 and the Formula 1 sustainable petrol.

Fuel tank walls are not included in the mass or volume figures. Battery values are for a complete pack, so that part of the comparison is not perfectly even. The battery pack volume and the physical CO2 factor for the Formula 1 fuel still need stronger primary sources, and both are marked as provisional in the report.

This is not a lifecycle study. Fuel production, electricity generation, methane leakage, NOx, particulates, cost and infrastructure sit outside the boundary. A zero in the fossil-accounted tailpipe column does not mean zero emissions over the full life of the fuel.

## AI use

I used AI help for literature searching, organising the work, language, checking code and preparing documents. The question, data choices, analysis and claims are mine to stand behind. The full log is in `notes/ai-use-log.md`.

## Citation

Version 1.0.0 is archived on Zenodo: [10.5281/zenodo.25396999](https://doi.org/10.5281/zenodo.25396999).

The DOI for all versions is [10.5281/zenodo.25396998](https://doi.org/10.5281/zenodo.25396998).

## Licences

The code is under the MIT licence in `LICENSE`. My report text, data, results and original figures are under CC BY 4.0, as set out in `LICENSE-CONTENT.md`. Third-party material is not covered by either licence. See `NOTICE.md`.

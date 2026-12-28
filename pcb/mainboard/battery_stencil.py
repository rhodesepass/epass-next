"""Export both paste layers for one battery assembly using KiCad 10."""

import argparse
from pathlib import Path

import pcbnew


PARTS = {
    "J2": ("Battery_505004-0812_4P4S_P0.40mm_Option", 12, pcbnew.F_Cu, pcbnew.F_Paste),
    "J3": ("Battery_PanelMate_1x03-1MP_P1.25mm_Option", 5, pcbnew.F_Cu, pcbnew.F_Paste),
    "R92": ("R_0402_1005Metric_Compact_Option", 2, pcbnew.B_Cu, pcbnew.B_Paste),
}
OPTIONS = {
    "Default": {"J2"},
    "Flip3": {"J2", "R92"},
    "PanelMate": {"J3"},
}


def export(variant, output_dir):
    board = pcbnew.LoadBoard(str(Path(__file__).resolve().with_name("pcb.kicad_pcb")))
    board_variant = "" if variant == "Default" else variant
    if board_variant and not board.HasVariant(board_variant):
        raise ValueError(f"Missing PCB variant {variant}")

    # Variant DNP flags control placement, but do not remove unused paste apertures.
    for ref, (name, count, copper, paste) in PARTS.items():
        fp = board.FindFootprintByReference(ref)
        if not fp or fp.GetFPIDAsString() != f"epass:{name}" or fp.GetPadCount() != count:
            raise ValueError(f"Unexpected footprint at {ref}")
        fitted = ref in OPTIONS[variant]
        if fp.GetDNPForVariant(board_variant) == fitted:
            raise ValueError(f"Check the DNP setting for {ref} in {variant}")

        for pad in fp.Pads():
            layers = pad.GetLayerSet()
            if not layers.Contains(copper) or layers.Contains(paste):
                raise ValueError(f"Check copper and paste layers for {ref}")
            if fitted:
                layers.AddLayer(paste)
                pad.SetLayerSet(layers)

    output_dir.mkdir(parents=True, exist_ok=True)
    plot = pcbnew.PLOT_CONTROLLER(board)
    settings = plot.GetPlotOptions()
    settings.SetOutputDirectory(str(output_dir.resolve()))
    settings.SetUseGerberProtelExtensions(False)
    settings.SetCreateGerberJobFile(False)
    outputs = []
    for side, layer in (("F", pcbnew.F_Paste), ("B", pcbnew.B_Paste)):
        plot.SetLayer(layer)
        if not plot.OpenPlotfile(f"{variant}-{side}_Paste", pcbnew.PLOT_FORMAT_GERBER, f"{side}.Paste"):
            raise OSError(f"Cannot open {side}.Paste Gerber")
        try:
            if not plot.PlotLayer():
                raise OSError(f"Cannot plot {side}.Paste Gerber")
            outputs.append(Path(plot.GetPlotFileName()))
        finally:
            plot.ClosePlot()
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=OPTIONS)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    for path in export(args.variant, args.output_dir):
        print(path)

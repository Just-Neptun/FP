import ROOT
import numpy as np

ROOT.gStyle.SetOptStat(0)

save_path = "./F97 Pixel Detectors/Tasks/02_RawData/Histograms/"

root_file = ROOT.TFile.Open("./F97 Pixel Detectors/Tasks/fp_pixel_sensor_characterisation/output/02_read_data.root")

timepix3_hs = [root_file.Get(f"/EventLoaderTimepix3/Timepix3_{i}/hitMap") for i in range(0, 7)]
atlas_h = root_file.Get("/EventLoaderATLASpix/ATLASpix_Simple/hitMap")

histograms = timepix3_hs + [atlas_h]
names = [f"Timepix3_{i}" for i in range(0, 7)] + ["ATLASpix_Simple"]
frame_widths = ([14080] * 7) + [3250]    # um
frame_heights = ([14080] * 7) + [16000]  # um

zmin = np.max(np.array([hist.GetMinimum() for hist in histograms]))
zmax = np.min(np.array([hist.GetMaximum() for hist in histograms]))

maxwidth = max(frame_widths)    # width of Timepix3 (um)
maxheight = max(frame_heights)    # height of ATLASpix (um)

maxlen = max(maxwidth, maxheight)

COLUMNS = 2
ROWS = 4
CANVAS_SCALE = 0.05

X_PADDING = 0.12
Y_PADDING = 0.12

CANVAS_UNITS_PER_MICRO_METER_X = (1 - 2 * X_PADDING) / maxwidth
CANVAS_UNITS_PER_MICRO_METER_Y = (1 - 2 * Y_PADDING) / maxheight


total_canvas_width = int(maxwidth * COLUMNS * CANVAS_SCALE)
total_canvas_height = int(maxheight * ROWS * CANVAS_SCALE)

c = ROOT.TCanvas(
    "c",
    "Divided Canvas of Histograms",
    total_canvas_width,
    total_canvas_height,
)
c.SetCanvasSize(total_canvas_width, total_canvas_height)
c.Divide(COLUMNS, ROWS, 0, 0)

for i, (hist, name, frame_height, frame_width) in enumerate(zip(
    histograms,
    names,
    frame_heights,
    frame_widths
), start=1):

    subcanvas = c.cd(i)

    padding_width = 1 - CANVAS_UNITS_PER_MICRO_METER_X * frame_width
    padding_height = 1 - CANVAS_UNITS_PER_MICRO_METER_Y * frame_height

    subcanvas.SetMargin(padding_width/2, padding_width/2, padding_height/2, padding_height/2)

    hist.SetMinimum(zmin)
    hist.SetMaximum(zmax)
    hist.SetTitle(f"{name} hitMap")
    hist.Draw("COLZ")

c.Modified()
c.Update()

c.SaveAs(save_path + f"divided_canvas.pdf")

root_file.Close()

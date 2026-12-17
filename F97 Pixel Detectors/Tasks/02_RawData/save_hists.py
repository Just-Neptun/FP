import ROOT

ROOT.gStyle.SetOptStat(0)

save_path = "./F97 Pixel Detectors/Tasks/02_RawData/Histograms/"

root_file = ROOT.TFile.Open("./F97 Pixel Detectors/Tasks/fp_pixel_sensor_characterisation/output/02_read_data.root")

timepix3_hs = [root_file.Get(f"/EventLoaderTimepix3/Timepix3_{i}/hitMap") for i in range(0, 7)]
atlas_h = root_file.Get("/EventLoaderATLASpix/ATLASpix_Simple/hitMap")

scale = 0.05

for i, h in enumerate(timepix3_hs):
    if not h:
        print(f"Missing: EventLoaderTimepix3/Timepix3_{i}/hitMap")
        continue
    c = ROOT.TCanvas(f"c_{i}", "Histogram", int(14080 * scale), int(14080 * scale))
    c.SetCanvasSize(int(14080 * scale), int(14080 * scale))
    h.Draw("COLZ")
    c.SetRealAspectRatio(1)
    c.SaveAs(save_path + f"timepix3_{i}_hitMap.pdf")

ncols = 25
nrows = 400
xpitch = 130
ypitch = 40

xsize = ncols * xpitch * scale
ysize = nrows * ypitch * scale

print(f"Making {xsize} by {ysize} ATLASpix_Simple_hitMap")

c = ROOT.TCanvas("c_ATLAS", "Histogram", int(xsize), int(ysize))
c.SetCanvasSize(int(xsize), int(ysize))
atlas_h.Draw("COLZ")
c.SaveAs(save_path + "ATLASpix_Simple_hitMap.pdf")

root_file.Close()

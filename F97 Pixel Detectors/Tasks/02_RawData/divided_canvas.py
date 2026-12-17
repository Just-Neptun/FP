import ROOT

ROOT.gStyle.SetOptStat(0)

save_path = "./F97 Pixel Detectors/Tasks/02_RawData/Histograms/"

root_file = ROOT.TFile.Open("./F97 Pixel Detectors/Tasks/fp_pixel_sensor_characterisation/output/02_read_data.root")

timepix3_hs = [root_file.Get(f"/EventLoaderTimepix3/Timepix3_{i}/hitMap") for i in range(0, 7)]
atlas_h = root_file.Get("/EventLoaderATLASpix/ATLASpix_Simple/hitMap")

histograms = timepix3_hs + [atlas_h]
names = [f"Timepix3_{i}" for i in range(0, 7)] + ["ATLASpix_Simple"]

COLUMNS = 2
ROWS = 4
RESOLUTION = 4

c = ROOT.TCanvas("c", "Divided Canvas of Histograms", 800 * COLUMNS * RESOLUTION, 600 * ROWS * RESOLUTION)
c.Divide(2, 4, 0, 0)

for i, (hist, name) in enumerate(zip(histograms, names), start=1):
    pad = c.cd(i)
    pad.SetLeftMargin(0.12)
    pad.SetRightMargin(0.03)
    pad.SetBottomMargin(0.12)
    hist.SetTitle(f"{name} hitMap")
    hist.Draw()

c.Update()
c.SaveAs(save_path + f"divided_canvas.pdf")

root_file.Close()

import ROOT

ROOT.gStyle.SetOptStat(0)

save_path = "./F97 Pixel Detectors/Tasks/02_RawData/Histograms/"

root_file = ROOT.TFile.Open("./F97 Pixel Detectors/Tasks/fp_pixel_sensor_characterisation/output/02_read_data.root")

timepix3_hs = [root_file.Get(f"/EventLoaderTimepix3/Timepix3_{i}/hitMap") for i in range(0, 7)]
atlas_h = root_file.Get("/EventLoaderATLASpix/ATLASpix_Simple/hitMap")

for i, h in enumerate(timepix3_hs):
    if not h:
        print(f"Missing: EventLoaderTimepix3/Timepix3_{i}/hitMap")
        continue
    c = ROOT.TCanvas("c", "Histogram", 800, 600)
    h.Draw()
    c.SaveAs(save_path + f"timepix3_{i}_hitMap.png")

c = ROOT.TCanvas("c", "Histogram", 800, 600)
atlas_h.Draw()
c.SaveAs(save_path + "ATLASpix_Simple_hitMap.png")

root_file.Close()

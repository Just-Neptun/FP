4.1 Unix

-   Check in which directory you currently are.
-   Navigate into your Documents/ folder
-   Create a few new directories
-   Delete the new directories.

-   Clone git repo
-   Download data
-   Install ROOT
-   Install Corryvreckan

4.2 Reading in Raw Data

-   Read in data
-   Complete the detector geometry file
    -   3 sig fig resolution from pixel_pitch/sqrt(12)
-   Update the path to the detectors geometry file and choose a reasonable name for the output ROOT file.
-   Add a new dedicated event loader for this detector type: ATLASpix_Simple

Histograms:
-   hitMap for all sensors

-   Divided canvas with the hitMap of all Timepix3 planes and the ATLASpix_Simple

Questions:

-   Do you see any pattern? Can you explain it?

As expected from a beam, most hits are near the center of the detectors.
The actual center of the distribution seems slightly offset, as we expect if the detectors are slightly offset or angled relative to each other.
The distribution seems ellipsoidal/wider in the x direction than the y direction, but this might be because of the scaling of the histograms/pixel aspect ratios.

-   Does any of the telescope planes look significantly different from the others?

As will be explained below, prior to correcting the z-ranges Timepix3_4 looked very different, but when viewing all Timepix3 histograms with the corrected/matched z-range, they match up very well.

Obviously the ATLASpix_Simple looks different to the other hitMaps, as it is a different detector with different pixel dimensions.
It has non-square pixels and is a significantly different aspect ratio to the square Timepix3 detectors.
We see a peak of events towards the center of the detector, but this is more difficult to see than in the other histograms.

-   What might cause it? Tip: Compare the z-ranges of the different hitmaps and use the zoom on the z-axis.

Before matching z-ranges (colors) across all histograms, Timepix3_4 was completely blue and looked very uniform in the distribution of hits.
This is probably because of an outlier on one pixel, which raised the maximum value and skewed the color scale.
We used a z-range with minimum value as the largest minimum entry in a hitMap.
The z-range maximum value is the smallest maximum entry in a hitMap.
This produces the nicest plots (after comparing max/min, mean, median).


4.3 Clustering

-   Add Clustering4D to `03_clustering.conf`, use `time_cut_abs = 200ns`

Histograms:
-   clusterSize
-   clusterTot
-   clusterSeedTot
-   clusterWidthRow and clusterWidthColumn

-   Write macros to draw the following plots:    <----
    -   Overlay the clusterSize distribution for the ATLASpix_Simple and the Timepix3 (a plane of your choice). Tip: Use the draw option "same" to draw them on top of each other for a better
comparison.
    -   Overlay the clusterWidthColumn and clusterWidthRow distributions for the ATLASpix_Simple.
    -   Overlay the clusterSeedTot and clusterTot for both the ATLASpix_Simple and the Timepix3.
    -   Don’t forget to label the axes properly and add a legend

Questions:
-   Compare the cluster sizes for the Timepix3 and the ATLASpix_Simple. How do they differ? Why?
-   Compare the cluster width in column and row for the ATLASpix_Simple. How do they differ? Why?
-   Compare the seed pixel ToT and the cluster ToT for the ATLASpix_Simple (for the Timepix3). Which difference can you observe for the ATLASpix_Simple and the Timepix3? Why?

4.4 Correlations

-   Add Correlations to `04_correlations.conf`, use `time_cut_abs = 200ns`

Histograms:
-   correlationsX and correlationY

Questions:
-   How can translational misalignments be observed in the correlations? How large are they approximately in your case? How many pixel pitches do they correspond to?
-   How can a bad rotational alignment be observed in the correlations?

-   Test answers by modifying the position and rotation in the detector geometry file by hand and checking the result. Make sure to rename the output file to avoid overwriting the one from the previous analysis.

4.5 Alignment and Tracking

...

# License and Terms of Use

## 1. Copyright in the Original Images

The glyph images included in this dataset originate from HCSU. Copyright in the original material remains with its respective rights holders. HCSU distributes the source data under the Creative Commons Attribution–NonCommercial 4.0 International License (CC BY-NC 4.0).

The derived glyph crops in `DATA/corpus/` are redistributed under the applicable upstream licence terms, including attribution and non-commercial use requirements.

The complete repository release includes the corpus. Incremental update packages may omit unchanged image files when distributing only modifications relative to a previous release.

## 2. Licence for Project-Created Materials

Project-created materials are released under **CC BY-NC 4.0**, subject to any applicable third-party rights.

These materials include:

- **Human annotations:** 4,761 judgements across eight evaluated attributes, covering 1,312 characters.
- **Additional annotations:** Stroke-level annotations covering 220 characters.
- **Library-wide data:** Attribute hierarchies and associated values for 6,818 characters.
- **Derived scores and features:** Released model predictions, geometric descriptors, HOG features, and ResNet18 representations.
- **Documentation:** Annotation guidelines, codebooks, datasheets, and validation materials.

The licence permits sharing and adaptation for non-commercial purposes, subject to its attribution and other applicable conditions. Users must not impose additional restrictions that prevent others from exercising the rights granted by the licence.

Third-party materials remain subject to their respective licence terms.

## 3. Source Code Licence

The project's source code is released under the **MIT License**.

The MIT License applies separately to the project's software and does not change the licensing conditions of the dataset, original images, or other materials released under CC BY-NC 4.0.

## 4. Attribution Requirements

When reusing the dataset, users should acknowledge both:

1. The original HCSU dataset, including its associated publication and release page.
2. CalligraphyBench, using the associated research paper and the version-specific Zenodo DOI where available.

Attribution should identify the original source, include the applicable licence information, and indicate modifications where required by the licence.

Citing CalligraphyBench does not replace acknowledgement of the original HCSU data source.

## 5. Disclaimer and Limitations

The annotations represent human judgements rather than universally established ground truth. Reported reliability applies only to the attributes and samples covered by the corresponding evaluation.

Users should not assume that attributes without reported reliability estimates are reliable. The released model predictions and derived measurements should also be interpreted in light of the limitations described in the accompanying datasheet.

This project provides the dataset and associated resources without guaranteeing the performance or suitability of models trained or evaluated using them.

The resource is not intended for attributing historical works to individual calligraphers or generating forgeries.

## 6. Contact

For questions about the dataset, annotation disputes, corrections, or requests to add new attributes, please open an issue in the project repository.

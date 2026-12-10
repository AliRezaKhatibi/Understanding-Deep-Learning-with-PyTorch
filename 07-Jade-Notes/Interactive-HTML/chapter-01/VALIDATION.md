# Chapter 01 validation

The standalone Chapter 01 HTML contains the original lessons and 23 labs, plus 23 editable MathML studios, two trained digit networks, local image processing, native mask and channel exports, and an embedded standard-library Python runtime. It retains the XVARNA and academy branding. Students can open the HTML directly in Chromium with the network disabled.

## Input and model checks

| Uploaded ZIP | Bytes | SHA-256 |
| --- | ---: | --- |
| `Chapter01_Professional_Studio_Development.zip` | 575,520 | `ba60cc6e9e34357298e2eab7f7222044e52999a8a0a4087f2c03d670446a507d` |
| `mnist-master.zip` | 11,597,430 | `6d2d83c962c8198baee0d2abb35cce1c35088c9ae4540e65fe5b682f69bfc129` |
| `optical+recognition+of+handwritten+digits.zip` | 591,292 | `0d7b054fea010270e9b3f06411c654c5e59547732ad626381980baffe0a23fb0` |

All three ZIPs passed checksum, CRC and member-path checks. The two dataset archives supplied six native data inputs. The development ZIP served as the source handoff. The repository retains both updated source and the original handoff.

| CPU PyTorch model | Input | Train | Validation | Independent test | Correct | Accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Optdigits MLP | 32×32 | 1,741 | 193 | 1,797 | 1,657 | 92.21% |
| MNIST MLP | 28×28 | 54,000 | 6,000 | 10,000 | 9,714 | 97.14% |

Each model trained for 15 epochs with seed 42. Checkpoint selection used only the validation partition. Optdigits testing used the original writer-independent split. MNIST testing used the official IDX test split. The independently evaluated serialized weights reproduced the class decisions and PyTorch logits of all 400 exported examples within an absolute logit tolerance of 0.0001.

## Browser, runtime and reproducibility

- 382 studio checks covered editable MathML, sensitivity charts, known numerical examples, browser/PyTorch prediction parity, editing native digits, PNG dimensions, pixel-level mask editing, thresholding, undo, local upload, channel matrices and full CSV export.
- 132 regression checks covered the earlier labs, original held-out model evaluation, quiz markup, themes and mobile layout. The builder also proved that removing the additive blocks restores the exact former HTML bytes.
- The standalone HTML loaded and executed the editable standard-library Python exercise with zero observed HTTP requests. Chromium was checked at 390, 768 and 1,440 CSS pixels. Diagnostic screenshots are attached to the GitHub Actions run. Physical printing and full equation coverage against the reference book were outside the validation.
- On the independent Chromium run, studio readiness took approximately 1.0 seconds. Median inference plus interface update was 2.2 ms for Optdigits and 2.0 ms for MNIST. Initial Python startup plus a standard-library exercise took 2.4 seconds. These timings describe one environment.
- The two original Chapter 01 notebooks passed execution in an embedded IPython shell locally. All 28 repository pytest checks passed. GitHub Actions executes the notebook tracks through Jupyter.

The [machine-readable report](professional-studio/intake-report.json) records the generated HTML SHA-256, data sources, full confusion matrices, validation histories, archive contents, checks and runner timings. See [training and dataset documentation](professional-studio/README.md) for reproduction and attribution.

## CI failure and repair

The first Course CI run rejected Persian selector literals in the repository-level intake script. The localized browser checks now reside with the interactive chapter, and the course language rule remains in force. The initial integrated browser check also exposed MathML parameter attributes colliding with the earlier lab event handlers. The new studios use their own attributes and regression coverage checks the original least-squares behavior. A subsequent run caught a Playwright MathML text accessor error, corrected using DOM text content.

[Initial Course CI](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/actions/runs/48530150164) · [Initial intake](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/actions/runs/48530150186) · [Verified training and packaging](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/actions/runs/48535551584)

## Published HTML

The GitHub runner produced a 13590234-byte, single-file HTML build with SHA-256 `e30c6f9b2e50a3f8208f68607c18357f229e26ca9d7dca7d36d9f91a3da869c6`. The two builds within that runner were byte-for-byte identical. The independent Python 3.12 and GitHub Python 3.11 builds both passed acceptance and matched the reported test counts and accuracies. File checksums apply to the build identified here.

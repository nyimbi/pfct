# calibration

- locator-scope: archived extract for src-dr-calibration-full
- url: https://arxiv.org/html/1706.04599
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 5f918a061202af214ce56221367f05f834a910a76d6f8379f21b1634d7bc6481
- raw: docs/research/sources/raw/src-dr-calibration-full.html | markdown: docs/research/sources/md/src-dr-calibration-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Confidence calibration – the problem of predicting probability estimates representative of the true correctness likelihood – is important for classification models in many applications. We discover that modern neural networks, unlike those from a decade ago, are poorly calibrated. Through extensive experiments, we observe that depth, width, weight decay, and Batch Normalization are important factors influencing calibration. We evaluate the performance of various post-processing calibration methods on state-of-the-art architectures with image and document classification datasets. Our analysis and experiments not only offer insights into neural network learning, but also provide a simple and straightforward recipe for practical settings: on most datasets, temperature scaling – a single-parameter variant of Platt Scaling – is surprisingly effective at calibrating predictions.

## Passage 2
- locator: "opening prose, paragraph 2"

> Recent advances in deep learning have dramatically improved neural network accuracy (Simonyan & Zisserman, 2015; Srivastava et al., 2015; He et al., 2016; Huang et al., 2016; Huang et al., 2017). As a result, neural networks are now entrusted with making complex decisions in applications, such as object detection (Girshick, 2015), speech recognition (Hannun et al., 2014), and medical diagnosis (Caruana et al., 2015). In these settings, neural networks are an essential component of larger decision making pipelines.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.

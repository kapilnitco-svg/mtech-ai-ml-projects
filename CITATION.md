# Dataset and Model References

Please cite the original dataset and model sources in academic reports and derivative work. Review each source's current licence and terms before reuse. This file records provenance; it does not grant additional rights.

## Project 1 — Government Complaint Classification

- NYC Open Data, **311 Service Requests from 2020 to Present**, dataset ID `erm2-nwe9`: https://data.cityofnewyork.us/resource/erm2-nwe9.csv
- The repository currently uses complaint type and descriptor fields with responding agency labels. It is a US benchmark and should not be represented as Indian government data.

## Project 2 — PhysioVision AI

- Jánošová et al., **REHAB26-ViewAngles**, Zenodo record: https://zenodo.org/records/23018128
- Paper: *Impact of Patient Orientation in Single- and Multi-View Camera Environments for AI-based Rehabilitation Monitoring*: https://doi.org/10.48550/arXiv.2609.35726
- Dataset terms identified by the project: CC BY-NC 4.0 / non-commercial academic research. Verify the record's current licence before reuse. The repository's automated inspection downloads metadata only.

## Project 3 — Evidence-Grounded Summarization

- CNN/DailyMail 3.0.0 dataset card: https://huggingface.co/datasets/abisee/cnn_dailymail
- Sentence Transformers, `all-MiniLM-L6-v2`: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- BART, `facebook/bart-large-cnn`: https://huggingface.co/facebook/bart-large-cnn
- FAISS: https://github.com/facebookresearch/faiss
- ROUGE package: https://pypi.org/project/rouge-score/

The research paper supplied for this project is the design reference for the FACS implementation. Cite the paper's full bibliographic details as printed in the source paper; do not invent missing authors, venue, or DOI information.

## Project 4 — SMS Spam Detection

- UCI Machine Learning Repository, **SMS Spam Collection**: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## General guidance

- Keep raw datasets out of Git unless redistribution is clearly permitted.
- Record the exact dataset version, retrieval date, preprocessing, and split seed in experiment reports.
- Cite pretrained model cards and check their model-specific terms.
- Never publish private, identifying, or confidential records.

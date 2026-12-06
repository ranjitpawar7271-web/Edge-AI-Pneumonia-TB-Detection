# Edge AI-Based Pneumonia and Tuberculosis Detection System

An Edge AI-based medical imaging project focused on detecting **Normal, Pneumonia, and Tuberculosis** from chest X-ray images using deep learning.

## Project Overview

Pneumonia and Tuberculosis (TB) are respiratory diseases that require timely identification and medical evaluation. This project aims to develop an AI-assisted screening system that analyses chest X-ray images and predicts the possible presence of these conditions.

The proposed system uses a Convolutional Neural Network (CNN) with MobileNetV2 transfer learning. It also aims to provide visual explanations using Grad-CAM and support local inference through TensorFlow Lite on a Raspberry Pi.

**Important:** This system is intended as a research and preliminary screening prototype. It is not a replacement for professional medical diagnosis.

## Objectives

- Develop a deep learning model to classify chest X-ray images into three categories:
  - Normal
  - Pneumonia
  - Tuberculosis
- Apply image preprocessing techniques to prepare X-ray images.
- Explore MobileNetV2 transfer learning for image classification.
- Implement Grad-CAM for visual explanation of model predictions.
- Explore TensorFlow Lite conversion for edge deployment.
- Target Raspberry Pi 3B+ for local inference.

## Proposed System Architecture

1. **Input:** Chest X-ray image.
2. **Preprocessing:** Image loading, resizing and normalization.
3. **Classification:** CNN-based model using MobileNetV2.
4. **Prediction:** Normal, Pneumonia or Tuberculosis.
5. **Explainability:** Grad-CAM visualization.
6. **Edge Deployment:** TensorFlow Lite inference on Raspberry Pi 3B+.

## Technologies

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow / Keras |
| Pretrained Model | MobileNetV2 |
| Image Processing | OpenCV |
| Numerical Processing | NumPy |
| Visualization | Matplotlib |
| Explainable AI | Grad-CAM |
| Edge Deployment | TensorFlow Lite |
| Target Hardware | Raspberry Pi 3B+ |
| Development Environment | VS Code, Jupyter Notebook, Anaconda |

## Repository Structure

```text
Edge-AI-Pneumonia-TB-Detection/
│
├── initial_dataset_exploration.ipynb
├── audit_montgomery_references.py
├── check_duplicate_images.py
├── check_image_quality.py
├── download_shenzhen.py
├── download_shenzhen_clinical.py
├── export_all_clinical_reports.py
├── export_duplicate_report.py
├── inspect_flagged_reports.py
├── inspect_linked_patients.py
├── montgomery_index.html
├── verify_project_data.py
├── verify_tb_labels.py
├── .gitignore
└── README.md
```

## Development Environment

The project environment currently uses:

- Python 3.11.17
- TensorFlow 2.15.0
- OpenCV 4.10.0
- NumPy 1.26.4

Activate the Conda environment:

```bash
conda activate pneumonia_tb_env
```

## Dataset Information

The project uses chest X-ray datasets from the following sources:

- **Pneumonia:** Chest X-Ray Images (Pneumonia) dataset.
- **Tuberculosis:** Shenzhen Hospital Chest X-ray Dataset.
- **Tuberculosis:** Montgomery County Chest X-ray Dataset.

The original datasets, clinical reports and patient-related information are intentionally excluded from this GitHub repository.

Users must obtain the datasets from their respective official sources and follow the applicable dataset terms and usage restrictions.

## Current Project Status

- [x] Initial dataset exploration
- [x] Image readability checks
- [x] Duplicate image investigation
- [x] Initial clinical label auditing
- [ ] Final dataset label verification
- [ ] Patient-independent dataset splitting
- [ ] Image preprocessing pipeline
- [ ] MobileNetV2 model development
- [ ] Model training and evaluation
- [ ] Grad-CAM implementation
- [ ] TensorFlow Lite conversion
- [ ] Raspberry Pi 3B+ deployment
- [ ] System testing

## Expected Outcome

The expected outcome is an edge-based AI prototype capable of analysing chest X-ray images, generating a three-class prediction and providing a Grad-CAM visualization to help users understand which image regions influenced the prediction.

Actual performance will be reported only after model training and evaluation.

## Disclaimer

This project is developed for academic and research purposes. Its predictions should not be used as a standalone medical diagnosis. All suspected conditions require evaluation by qualified healthcare professionals.

## Project Details

**Department:** Electronics and Telecommunication Engineering
**College:** D. Y. Patil College of Engineering, Akurdi, Pune
**Academic Year:** 2026–2027

**Project Guide:** Mrs. Trupti Wagh

**Project Team:**
- Ranjit Pawar
- Yashwardhan Patil

---

*Final Year Engineering Project*

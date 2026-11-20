# Image Compression with the SVD

MATH 344L — Milestones 1–3. The notebooks contain executed outputs, figures, exercise solutions, and written explanations and exercise answers.

## Notebooks

1. [Images as Matrices](notebooks/01_image_as_matrix.ipynb): grayscale and RGB arrays, overflow, tiny-image ranks, personal photograph, six exercises.
2. [SVD Approximation](notebooks/02_svd_approximation.ipynb): reconstruction, singular values, rank comparisons, three exercises.
3. [Compression and Quality](notebooks/03_measuring_compression.ipynb): storage, errors, target ranks, camera/text/photo comparisons, clipping, six exercises.

## Running

Open a notebook in Jupyter from this project, or open its GitHub link in Google Colab. In Colab, the setup cell clones this repository if no local copy exists. Use Runtime > Restart and run all. To save Colab changes to GitHub, use File > Save a copy in GitHub and retain the notebook path.

For local execution, install requirements.txt. Each notebook loads its own inputs. src/compress.py provides the five reusable functions. images/dog_living_room.png is the user's supplied photograph, resized to 800 × 360; notebooks convert it to grayscale. figures/ contains generated comparisons and plots.

## Results and interpretation

The dog photograph at rank 20 has relative Frobenius error 0.125255, value-count ratio 12.4031, and byte-count ratio 1.5504 when comparing uint8 pixels with float64 factors. The smallest rank reaching 10% error is 33. At that target, camera achieves the largest value-count ratio (12.1786), then text (8.2722), then the photograph (7.5170).

These are theoretical factor-storage comparisons, not PNG/JPEG file-size measurements. Saved PNGs visualize reconstructions; they do not store compressed SVD factors. Rank 20 is a proposed compromise for the photo, not a universal visual-quality threshold. Rank 50 preserves the face better but costs more bytes than the original uint8 matrix.

## Verification and review

All 39 code cells were executed in order, separately for each notebook, with no errors. Checks include full reconstruction, rank 10, the small-matrix singular values, Eckart–Young error equality, norm equality, and clipping not increasing error. Figures were inspected. Each notebook can load its inputs from this repository in Colab.

Review the explanations and subjective visual judgments before submission. The photo owner confirmed that the supplied image is their own photograph of their dog.

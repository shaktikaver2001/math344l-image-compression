# Image Compression with the SVD

MATH 344L — Milestones 1–3.

## Notebooks

1. [Images as Matrices](notebooks/01_image_as_matrix.ipynb)
2. [SVD Approximation](notebooks/02_svd_approximation.ipynb)
3. [Compression and Quality](notebooks/03_measuring_compression.ipynb)

## Running the notebooks

Run a notebook within this project in Jupyter, or open its GitHub link in Google Colab. If the repository is not already in the notebook's working environment, the setup cell will download it for you. After that, click **Runtime > Restart and run all** in Colab. To save changes made in Colab to GitHub, click **File > Save a copy in GitHub**. Be sure to keep the same notebook path.

For local use, install the packages listed in `requirements.txt` with:

```bash
pip install -r requirements.txt
```

Each notebook loads its own input data. The 5 reusable functions are provided in `src/compress.py`. The photo, `images/dog_living_room.png`, has been scaled to 800 × 360. Grayscale versions of this image are used in the notebooks. Created plots and comparisons can be found in `figures/`.

## Results

The dog image at rank 20 has a relative Frobenius error of 0.125255, a value-count ratio of 12.4031 and a byte-count ratio of 1.5504. The byte comparison uses uint8 pixels and float64 factors. The lowest rank for the dog image to reach an error of 10% or less is 33.

At the same 10% error target, the highest value-count ratio is achieved by camera (12.1786 at rank 21), followed by text (8.2722 at rank 15) and the dog image (7.5170 at rank 33).

These ratios compare the storage needed for the SVD factors with the original image array. They are not file sizes of saved PNG or JPEG images. The saved PNGs show the reconstructed images rather than storing the SVD factors. Rank 20 is suggested as a compromise for the dog image. At rank 50, more detail is retained in the face, but the float64 factors use more bytes than the original uint8 data.

## Checks

All 39 code cells ran without issues across the three notebooks. Reconstruction was correct. The rank-10 approximation, SVD on a small matrix, Eckart–Young error formula, norm equality and the fact that clipping does not increase error were checked. Plots were also checked. The inputs for each notebook can be accessed from this repository in Colab.

The photo was provided by its owner and is a picture of their dog.

# How Much of a Photo Can You Throw Away?

![Original dog photo and three SVD approximations](figures/hero.png)

**At rank 20, my dog image can be represented with around 12.4 times fewer stored values, with an associated error of around 12.5%. As discussed earlier, tilting horizontal stripes by 5 degrees means they need 69 times as many stored values to stay within 5% error.**

## The question

How much of a picture can be removed before it stops looking good? This project compares my dog photo, other test images, and simple patterns to see which ones compress well.

## The idea

An image can be represented by a matrix of pixel intensities. SVD decomposes this into a series of basic rank 1 components. These are ordered according to significance.

Retaining the initial k components provides an approximate image. Further increasing k adds further levels of detail but also raises storage requirements. For an image comprising m rows and n columns, the factors hold k(m+n+1) values compared to the mn pixels of the original.

According to the Eckart–Young theorem, this provides the lowest Frobenius error approximation for a matrix of rank k or below.

## Results

### Results for my dog image

With a rank of 5, my dog image can be represented with around 49.6 times fewer stored values. Unfortunately, much information is lost in doing so, with an error of around 22.7%.

With a rank of 20, my dog image can be represented with around 12.4 times fewer stored values. The error is now around 12.5%. My dog and the room can both still be recognised. Nonetheless, some fine details and texture are still missing.

Further increasing the rank to 50 cuts the error down to around 8.0%. More information is recovered. Nevertheless, only around 5 times fewer values are now being stored.

Errors were determined after adjusting (clipping) the recreated image to ensure that pixels fell within the appropriate intensity range of 0 to 255.

I found that my dog image needs a rank of 33 to attain an error of 10% or less before clipping. This corresponds to around 7.52 times fewer stored values.

However, each stored value in the SVD factors uses 8 bytes of memory in the float64 representation. In contrast, each original grayscale pixel only uses 1 byte. Consequently, at a rank of 33, the factors actually use slightly more memory than the original pixels. Hence, fewer stored values do not always result in decreased memory usage.

![Error versus compression](figures/error_vs_ratio.png)

### Which images compress well?

Although still appearing to comprise basic stripes, a mere 5 degree angle caused the rank needed for 5% error to increase to 69. This meant that 69 times more values had to be retained.

![Stripe angle versus required rank](figures/angles.png)

## Limitations

Whilst compression ratios are calculated using the number of stored values, these ratios are not directly comparable to the file sizes of compressed PNG or JPEG images. Although this project demonstrates visually how low-rank approximations work, it does not produce a complete compressed image file.

Moreover, the error does not always closely match our visual interpretation. For example, text can have a comparatively low error but still be unreadable.

Furthermore, the same rank will not compress all images equally well. Photos, ordered images and random noise all differ in their level of structure.

## How to run it

Open a notebook, click **Open in Colab**, and choose **Runtime → Run all**. Setup finds the local project or clones this repository and loads the saved photo. The six shared functions are in `src/compress.py`.

| Notebook | What it shows |
| --- | --- |
| [01 — Images as matrices](notebooks/01_image_as_matrix.ipynb) | Pixel arrays, data types, and rank |
| [02 — SVD approximation](notebooks/02_svd_approximation.ipynb) | Reconstruction and low-rank images |
| [03 — Measuring compression](notebooks/03_measuring_compression.ipynb) | Storage ratios and error |
| [04 — Which images?](notebooks/04_which_images.ipynb) | Patterns, rotation, and color |
| [05 — Hero figure](notebooks/05_hero_figure.ipynb) | The dog photo at three ranks |

For a downloaded copy, install `requirements.txt`, install Jupyter if needed, and open the notebooks from the extracted project. Scientific packages are pinned to versions used for local verification.

All five notebooks were checked in fresh local kernels: 49 code cells completed without errors. Notebook 04 includes a hindsight discussion rather than a prediction recorded before the experiment. The independent notebook-run portion of the stranger test has not yet been confirmed.

## Feedback on the README

The following reader feedback was reported:

> After reading the README, I learnt that an image can use fewer stored values while remaining recognisable. At rank 20, the dog image uses around 12.4 times fewer values with around 12.5% error. I struggled to understand why storing fewer values could still increase memory usage, since the SVD values require more bytes than the original pixels.

## Data and references

- `data/my_photo.png`: Shakti Kaver's dog photo, provided as his own photograph on November 19, 2026; taken around 2025 (approximate; exact date unknown). Grayscale PNG, 800 × 360. The supplied RGB source remains in `images/dog_living_room.png`.
- Camera and text: [scikit-image sample datasets](https://scikit-image.org/docs/stable/api/skimage.data.html). See the dataset documentation for provenance; the software license is distinct from image rights.
- Astronaut: NASA photograph of Eileen Collins, provided by [skimage.data.astronaut](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.astronaut), documented as public domain.
- Synthetic patterns are generated in notebook 04 using course formulas and a fixed random seed.
- C. Eckart and G. Young (1936), *The approximation of one matrix by another of lower rank*, Psychometrika 1, 211–218.
- Course instructions: [Milestone 4](https://drive.google.com/file/d/1UaxsbDHZ-_jp0wyu8QxWKCojAS9lOZdL/view) and [Milestone 5](https://drive.google.com/file/d/1evV5EWWIhhsZQNlmbYXWvYumnORLfA_I/view).

## Use of AI tools

I used OpenAI Codex to help me understand the questions, revise the code and explanations, and double-check the calculations and notebook results.

## About

Shakti Kaver — MATH 344L, University of South Carolina, Fall 2026.

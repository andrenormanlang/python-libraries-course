# Python Libraries Course

Coursework for **D0040E Programming in Python: Standard and External Library Packages** at Luleå University of Technology (LTU).

**Student:** André Norman Lang

## Assignments

| Assignment | Notebook | Data | Main libraries |
|---|---|---|---|
| 1. Exploring the housing dataset | [Assignment 1 - Housing.ipynb](<Assignment 1 - Housing.ipynb>) | `housing.csv` (20,640 rows) | pandas, NumPy, matplotlib |
| 2. Sentiment analysis of Spotify app reviews | [Assignment 2 - Spotify NLP.ipynb](<Assignment 2 - Spotify NLP.ipynb>) | `spotify.csv` (61,594 rows) | pandas, matplotlib, NLTK (VADER), scikit-learn |

- **Assignment 1** answers ten questions about house values, house size and age, and demographics by distance to the ocean.
- **Assignment 2** covers data quality, ratings, sentiment classification, changes over time, common phrases and topic modelling.

An early script version of Assignment 1 is in [`Assignment1/`](Assignment1/).

## Weekly exercises

| Folder | Topics |
|---|---|
| [`Week-1-matplotlib/`](Week-1-matplotlib/) | Modules, the `math` library, line and scatter plots |
| [`Week-2-pandas/`](Week-2-pandas/) | Series, DataFrames, reading CSV and JSON files, weekly temperature statistics for Swedish municipalities |
| [`Week-3-numpy-matrices/`](Week-3-numpy-matrices/) | NumPy arrays and matrix operations |
| [`week-4-exceptions/`](week-4-exceptions/) | Exception handling and common errors |
| [`Week-5-clustering-scikit/`](Week-5-clustering-scikit/) | Clustering with scikit-learn: K-means, silhouette scores, DBSCAN, image color segmentation |
| [`Week-6-image-processing/`](Week-6-image-processing/) | Image processing with OpenCV: color channels, thresholding, histograms, smoothing, edge detection, sharpening, morphology, connected components |
| [`Week-7-nlp/`](Week-7-nlp/) | Course demo notebook. Natural language processing: text preprocessing, text representation (including BERT), sentiment classification with an SVM and a neural network |

## Other files

- [`plotdbscan.py`](plotdbscan.py): a helper function for plotting DBSCAN clustering results.

## Running the code

The notebooks were last run with Python 3.13. On Windows (PowerShell):

```powershell
git clone https://github.com/andrenormanlang/python-libraries-course.git
cd python-libraries-course
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install ipykernel numpy pandas matplotlib scikit-learn nltk
```

Then open a notebook in an editor with Jupyter support, such as VS Code or PyCharm, and select the `.venv` interpreter.

The week 6 notebook was written for Google Colab and loads its images from Google Drive. The images are not in this repo, so change `path_SOURCE` and use your own images to run it. Outside Colab, it also needs `opencv-python`, and the `google.colab` lines must be removed.

The week 7 notebook needs a few more packages:

```powershell
pip install datasets spacy gensim tensorflow transformers sentence-transformers
python -m spacy download en_core_web_sm
```

Run the weekly scripts from their own folder, because they load data files by relative path:

```powershell
cd Week-2-pandas/Statistics
python parta.py
```

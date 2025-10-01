# Visualization of missing data (DA-2-24 assignment).

A Python utility for analyzing and visualizing missing data patterns in datasets. Provides a CLI tool for generating missing data matrix plots using the missingno library, with support for both interactive display and file export. Designed as a solution for the NSUTasks-DA-2-24 assignment.
---

## Project Structure

```
NSUTasks-DA-2-24/
├─ datamiss/
│  ├─ core.py
│  └─ cli.py
├─ output/
|  ├─ test.png
|  └─ test2.png
├─ README.md
└─ requirements.txt
```

---
## Modules

### `core.py`
* `load_csv(path)` – load CSV file into pandas DataFrame with existence validation.

* `create_plot(df, title)` – create missing data matrix visualization with input validation.

* `save_plot(out_path)` – save current matplotlib plot to file with directory creation.
* `show_plot()` -  Display the current matplotlib figure.

### `cli.py`

* CLI for running the package.
* Argument:

| Argument       | Type    | Required | Description                                        |
|----------------|---------|----------|----------------------------------------------------|
| `-i`/`--input` | str     | Yes      | Path to the input CSV data file.                   |
| `-s`/`--show`  | flag    | No       | Display the interactive plot window.               |
| `-o`/`--output`| str     | No       | Save plot to specified file path.                  |
| `-h`/`--help`  | -       | No       | Show command line help message.                    |
---

## Installation

```bash
git clone <repo_url>
cd NSUTasks-DA-2-24
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requiremnts.txt
```

---
## Usage

### CLI

CSV input:

```bash
python -m datamiss.cli -i .\datasets\my_data.csv -o .\output\out.png -s
```
Help:
```bash
python -m datamiss.cli --help
```

## Python

```python
from datamiss.core import load_csv, create_plot, save_plot

df = load_csv(".\datasets\my_data.csv")
create_plot(df)
save_plot(".\output\out.png")
show_plot(df)
```

## Example of result
### The example dataset is taken from [obulygin/xeek_train_subset](https://github.com/obulygin/content/blob/main/xeek_data/xeek_train_subset.csv?ysclid=mg83dbh1h923407147)
![matrix_plot](output/test2.png)
### The example dataset is taken from [MWiechmann/enron_spam_data](https://github.com/MWiechmann/enron_spam_data?ysclid=mg7lxs268r690980269)
![matrix_plot](output/test.png)

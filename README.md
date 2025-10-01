
# Remove string of text and scrub metadata from PDFs

Python script to read and scrub pages of PDFs for metadata and watermarks/identifying information. As a nice bonus, can save you a few megs of disk (on large files) thanks to PyMuPDF's aggressive cleaning/compression/garbage collection.

Thrown together in a few minutes to clean up some files that could not be modified via stream edit (I think that would be faster).

## Usage

Clone the repository, initialize a virtual environment and install the PyMuPDF Python module:

```sh
git clone https://github.com/hpst3r/remove-text-from-pdf
cd remove-text-from-pdf
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Then, just call the script.

Specify the `-f/--file` and `-s/--string` arguments for the file you would like to modify and the string you want to redact in said file.

Optionally, specify the `-o/--output` path (if unset, `output.pdf` in pwd is used) or set the `-m`/`--preserve-metadata` flag to prevent the script from wiping PDF metadata.

For example:

```txt
(venv) wporter@wm3a pdf-remove-text % ./remove-text-from-pdf.py --file input.pdf --string foobar --output output.pdf
Redacting string 'foobar'.
Searching for & redacting string on 780 pages.
OK. Took 1.5578041076660156 s.
Wiping PDF metadata.
Cleaning, garbage-collecting, compressing, and exporting PDF to file.pdf.
Exported modified doc in 3.039003849029541 s.
```

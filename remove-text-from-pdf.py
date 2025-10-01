#!/usr/bin/env python3

import argparse, os, fitz, time

def redact_text(doc: fitz.Document, string: str) -> fitz.Document:
    
    print(f"Searching for & redacting string on {len(doc)} pages.")

    start = time.time()

    for page in doc:

        contents = page.search_for(string, quads = True)

        page.add_redact_annot(contents[0])

        page.apply_redactions()
    
    end = time.time()

    print(f"OK. Took {end-start} s.")
    
    return doc

def wipe_metadata(doc: fitz.Document) -> fitz.Document:

    print("Wiping PDF metadata.")

    doc.set_metadata({})
    doc.del_xml_metadata()

    return doc

def main():

    parser = argparse.ArgumentParser(
        prog='remove-text-from-pdf',
        description='Remove text and metadata from PDFs'
    )

    parser.add_argument(
        '-f', '--file',
        required=True
        )

    parser.add_argument(
        '-s', '--string',
        required=True
        )

    parser.add_argument(
        '-o', '--output',
        default='output.pdf'
        )
    
    parser.add_argument(
        '-m', '--preserve-metadata',
        action='store_true'
    )

    args = parser.parse_args()

    path = str(args.file)

    if not os.path.isfile(path):
        raise ValueError("Path must exist.")

    string = str(args.string)

    if not string:
        raise ValueError("Input string must not be empty.")
    
    output = str(args.output)
    
    preserve_metadata = bool(args.preserve_metadata)

    with fitz.open(path) as doc:

        print(f"Redacting string '{string}'.")

        redact_text(doc, string)

        if not preserve_metadata:
            wipe_metadata(doc)

        print(f"Cleaning, garbage-collecting, compressing, and exporting PDF to {output}.")

        start = time.time()
        doc.save(
            output,
            clean=True,
            garbage=4, # run GC on pdf
            deflate=True, # compress uncompressed streams
            # pretty=True # increases file size
            )
        end = time.time()

        print(f"Exported modified doc in {end-start} s.")

if __name__ == "__main__":
    main()

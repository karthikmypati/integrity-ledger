# Integrity Ledger

Compare two offline file checksum manifests. Separate changes from additions and deletions, and identify unambiguous moves by matching a single old path with a single new path. Sample checksums are abbreviated.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "old": {
    "a": "01",
    "b": "02",
    "z": "10"
  },
  "new": {
    "c": "01",
    "b": "03",
    "d": "05"
  }
}
~~~

## Expected output

~~~json
{
  "moved": [
    [
      "a",
      "c"
    ]
  ],
  "added": [
    "d"
  ],
  "deleted": [
    "z"
  ],
  "changed": [
    "b"
  ]
}
~~~

## Second case

For this input

~~~json
{
  "old": {
    "a": "x",
    "b": "x"
  },
  "new": {
    "c": "x"
  }
}
~~~

the result is

~~~json
{
  "moved": [],
  "added": [
    "c"
  ],
  "deleted": [
    "a",
    "b"
  ],
  "changed": []
}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.

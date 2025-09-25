# Top Observer

## Overview

**Top Observer** is a Python script that uses the iNaturalist API to determine which taxa (species, genera, etc.) a given user is the top observer for. It checks all taxa observed by the user and compares their observation counts to other users to find where they rank #1.

## Features

- Fetches all taxa observed by a specified iNaturalist user.
- Checks each taxon to see if the user is the top observer.
- Prints a summary of taxa for which the user is the top observer.

## Requirements

- Python 3.7+
- `requests` library

Install dependencies:
```bash
pip install requests
```

## Usage

Run the script and enter an iNaturalist username when prompted:

```bash
python top_oberserver.py
```

Example output:
```
Enter iNaturalist username: johndoe
Checking 42 taxa for user 'johndoe'...
User 'johndoe' is top observer for: Panthera leo
User 'johndoe' is top observer for: Passer domesticus

Summary:
User 'johndoe' is top observer for 2 taxa:
 - Panthera leo
 - Passer domesticus
```

## How It Works

1. The script fetches all taxa observed by the user using the iNaturalist `/observations/species_counts` endpoint.
2. For each taxon, it queries the `/observations/observers` endpoint to get the top observer.
3. If the user is the top observer for a taxon, it is added to the summary.

## Notes

- The script may take several minutes for users with many observations.
- API rate limits may apply.
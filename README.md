# Engagement Rate Calculator — Social Media Engagement Rate by Followers and Reach

A free, dependency-free Python command-line tool that works as a social media
engagement rate calculator for social media managers, freelancers and small
businesses. Enter the likes, comments, shares and saves on a post, and it
calculates total engagements, Instagram engagement rate by followers, and
engagement rate by reach when reach is known. It is a quick small business
marketing check for Instagram, TikTok, Facebook and other social platforms,
without a spreadsheet or an online calculator.

## What it does

- Adds likes, comments, shares and saves into total engagements.
- Calculates engagement rate by followers: total engagements divided by
  followers, shown as a percentage.
- Calculates engagement rate by reach when you provide `--reach`.
- Gives a plain rating band based on the rate by followers: low under 1%,
  average from 1% to under 3%, good from 3% to 6%, and excellent over 6%.
  Benchmarks vary by platform, niche and account size, so treat the rating
  as a rough guide, not a promise of results.
- Validates input: followers and reach must be positive, and engagement
  counts cannot be negative.
- Can also be imported in your own Python code through the
  `total_engagements`, `engagement_rate` and `rating_for_rate` functions.

## Install

No dependencies. You only need Python 3.

Clone or download this repository, then run the script from its folder:

```bash
python3 engagement_rate_calculator.py --help
```

## Usage

### Engagement rate by followers and by reach

```bash
python3 engagement_rate_calculator.py --followers 10000 --likes 350 --comments 42 --shares 18 --saves 65 --reach 8200 --platform Instagram
```

Real output:

```text
Platform: Instagram
Followers: 10000
Total engagements: 475
Engagement rate by followers: 4.75%
Reach: 8200
Engagement rate by reach: 5.79%
Rating (by followers): good
Note: benchmarks vary by platform, niche and account size.
```

### Engagement rate by followers only

```bash
python3 engagement_rate_calculator.py --followers 2500 --likes 40 --comments 5 --shares 2 --saves 3
```

Real output:

```text
Followers: 2500
Total engagements: 50
Engagement rate by followers: 2.00%
Rating (by followers): average
Note: benchmarks vary by platform, niche and account size.
```

### Options

- `--followers` (required): follower count, must be positive.
- `--likes`, `--comments`, `--shares`, `--saves`: engagement counts,
  each defaults to 0 and must be non-negative.
- `--reach` (optional): reach count, used for engagement rate by reach.
- `--platform` (optional): platform name shown in the output, for example
  Instagram, TikTok or Facebook.
- `--help`: show all options.

## Features

- Standard library only, no packages to install.
- Clear command-line errors for invalid numbers.
- Importable functions for reuse in reports and scripts.
- Unit tests included, runnable with `python3 -m unittest`.

## Tests

```bash
python3 -m unittest
```

## License

MIT License. Copyright (c) 2026 SMM Ahsan. See the `LICENSE` file.

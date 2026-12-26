#!/usr/bin/env python3
"""Engagement Rate Calculator for social media managers and small businesses.

Calculate a social media engagement rate by followers and, when reach is
known, by reach. Total engagements are the sum of likes, comments, shares
and saves on a post.

Examples:
    python3 engagement_rate_calculator.py --followers 10000 --likes 350 \
        --comments 42 --shares 18 --saves 65 --reach 8200 --platform Instagram
"""

import argparse
import sys


def total_engagements(likes=0, comments=0, shares=0, saves=0):
    """Return the total number of engagements.

    Args:
        likes: Number of likes (non-negative).
        comments: Number of comments (non-negative).
        shares: Number of shares (non-negative).
        saves: Number of saves (non-negative).

    Raises:
        ValueError: If any count is negative.
    """
    counts = {
        "likes": likes,
        "comments": comments,
        "shares": shares,
        "saves": saves,
    }
    for name, value in counts.items():
        if value < 0:
            raise ValueError(f"{name} must be non-negative")
    return likes + comments + shares + saves


def engagement_rate(engagements, base):
    """Return engagement rate as a percentage.

    Args:
        engagements: Total engagements (non-negative).
        base: Followers or reach to divide by (must be positive).

    Returns:
        Engagement rate in percent, for example 4.75 for 4.75%.

    Raises:
        ValueError: If engagements is negative or base is not positive.
    """
    if engagements < 0:
        raise ValueError("engagements must be non-negative")
    if base <= 0:
        raise ValueError("followers/reach base must be positive")
    return engagements / base * 100


def rating_for_rate(rate_percent):
    """Return a plain rating band for an engagement rate by followers.

    Bands:
        low: under 1%
        average: 1% up to but not including 3%
        good: 3% up to and including 6%
        excellent: over 6%

    Benchmarks vary by platform, niche and account size, so treat this
    as a rough guide only.

    Raises:
        ValueError: If rate_percent is negative.
    """
    if rate_percent < 0:
        raise ValueError("rate_percent must be non-negative")
    if rate_percent < 1:
        return "low"
    if rate_percent < 3:
        return "average"
    if rate_percent <= 6:
        return "good"
    return "excellent"


def build_parser():
    parser = argparse.ArgumentParser(
        description=(
            "Calculate social media engagement rate by followers and by "
            "reach from likes, comments, shares and saves."
        )
    )
    parser.add_argument(
        "--followers",
        type=int,
        required=True,
        help="follower count of the account (must be positive)",
    )
    parser.add_argument("--likes", type=int, default=0, help="likes (default: 0)")
    parser.add_argument(
        "--comments", type=int, default=0, help="comments (default: 0)"
    )
    parser.add_argument("--shares", type=int, default=0, help="shares (default: 0)")
    parser.add_argument("--saves", type=int, default=0, help="saves (default: 0)")
    parser.add_argument(
        "--reach",
        type=int,
        default=None,
        help="optional reach count, used for engagement rate by reach",
    )
    parser.add_argument(
        "--platform",
        type=str,
        default=None,
        help="optional platform name, for example Instagram, TikTok or Facebook",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.followers <= 0:
        parser.error("--followers must be a positive integer")
    for name in ("likes", "comments", "shares", "saves"):
        if getattr(args, name) < 0:
            parser.error(f"--{name} must be non-negative")
    if args.reach is not None and args.reach <= 0:
        parser.error("--reach must be a positive integer")

    engagements = total_engagements(
        likes=args.likes,
        comments=args.comments,
        shares=args.shares,
        saves=args.saves,
    )
    rate_by_followers = engagement_rate(engagements, args.followers)
    rating = rating_for_rate(rate_by_followers)

    if args.platform:
        print(f"Platform: {args.platform}")
    print(f"Followers: {args.followers}")
    print(f"Total engagements: {engagements}")
    print(f"Engagement rate by followers: {rate_by_followers:.2f}%")
    if args.reach is not None:
        rate_by_reach = engagement_rate(engagements, args.reach)
        print(f"Reach: {args.reach}")
        print(f"Engagement rate by reach: {rate_by_reach:.2f}%")
    print(f"Rating (by followers): {rating}")
    print("Note: benchmarks vary by platform, niche and account size.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

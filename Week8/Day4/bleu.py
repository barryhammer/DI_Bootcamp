# re extracts words from the text.
import re

# Counter counts how often each word sequence appears.
from collections import Counter

# exp and log are used to calculate the brevity penalty and geometric mean.
from math import exp, log


def tokenize(text):
    """Turn a sentence into a list of lowercase words."""
    # "Hope, ye" becomes ["hope", "ye"]. Punctuation is ignored.
    return re.findall(r"\b\w+\b", text.lower())


def get_ngrams(tokens, order):
    """Build all sequences of `order` consecutive tokens."""
    # With order=2, ["abandon", "all", "hope"] gives
    # [("abandon", "all"), ("all", "hope")].
    # Counter can use these tuples as keys.
    return [
        tuple(tokens[start:start + order])
        for start in range(len(tokens) - order + 1)
    ]


def calculate_bleu(hypothesis, references, max_order=4):
    """Return the BLEU score, individual precisions, and brevity penalty."""
    # BLEU needs at least one reference and one n-gram length to compare.
    if not references:
        raise ValueError("Provide at least one reference sentence.")
    if max_order < 1:
        raise ValueError("max_order must be at least 1.")

    # Use the same tokenization rules for the hypothesis and every reference.
    hypothesis_tokens = tokenize(hypothesis)
    reference_tokens = [tokenize(reference) for reference in references]
    precisions = []

    # 1. Calculate clipped precision for each n-gram length.
    for order in range(1, max_order + 1):
        hypothesis_ngrams = get_ngrams(hypothesis_tokens, order)
        hypothesis_counts = Counter(hypothesis_ngrams)

        # For each n-gram, keep its highest count in any single reference.
        # The | operator combines Counters by taking the maximum count
        # for each key. For example, counts of 1 and 2 combine to give 2.
        max_reference_counts = Counter()
        for tokens in reference_tokens:
            reference_counts = Counter(get_ngrams(tokens, order))
            max_reference_counts |= reference_counts

        # The & operator keeps shared n-grams with the smaller count.
        # If the hypothesis uses a phrase three times and the highest
        # reference count is two, the phrase contributes two matches.
        matching_counts = hypothesis_counts & max_reference_counts
        matches = sum(matching_counts.values())

        # Divide by the total number of hypothesis n-grams of this length.
        # Using a minimum denominator of 1 avoids dividing by zero.
        precision = matches / max(len(hypothesis_ngrams), 1)
        precisions.append(precision)

    # 2. Find the closest reference length for the brevity penalty.
    hypothesis_length = len(hypothesis_tokens)

    # Compare by absolute length difference first. If two lengths are
    # equally close, min() uses the second value to pick the shorter one.
    reference_length = min(
        (len(tokens) for tokens in reference_tokens),
        key=lambda length: (abs(length - hypothesis_length), length),
    )

    if hypothesis_length == 0:
        # An empty hypothesis gets a penalty factor of zero.
        brevity_penalty = 0.0
    elif hypothesis_length >= reference_length:
        # A factor of 1 leaves the score as it is.
        brevity_penalty = 1.0
    else:
        # A shorter hypothesis gets a factor below 1.
        brevity_penalty = exp(1 - reference_length / hypothesis_length)

    # 3. Combine the precision values. This version uses no smoothing,
    # so a zero precision makes the final score zero. Returning here
    # also prevents a call to log(0).
    if any(precision == 0 for precision in precisions):
        return 0.0, precisions, brevity_penalty

    # Averaging the logs and applying exp gives the geometric mean.
    # Each n-gram length gets equal weight.
    geometric_mean = exp(sum(log(p) for p in precisions) / max_order)
    bleu_score = brevity_penalty * geometric_mean

    return bleu_score, precisions, brevity_penalty


# Run this example when the script is executed directly.
if __name__ == "__main__":
    # The hypothesis is the sentence we want to score.
    hypothesis = "Abandon all hope , ye who enter here"

    # Each reference is another version of the sentence.
    references = [
        "All hope abandon , ye who enter here",
        "All hope abandon , ye who enter in !",
        "Leave every hope, ye that enter",
        "Leave all hope , ye that enter",
    ]

    # Unpack the final score and the values used to calculate it.
    score, precisions, penalty = calculate_bleu(hypothesis, references)

    print(f"Hypothesis: {hypothesis}")
    print(f"References: {len(references)}")

    # Start at 1 because the first precision measures single words.
    for order, precision in enumerate(precisions, start=1):
        print(f"{order}-gram precision: {precision:.4f}")

    print(f"Brevity penalty: {penalty:.4f}")
    print(f"BLEU-4 score: {score:.4f} (out of 1)")
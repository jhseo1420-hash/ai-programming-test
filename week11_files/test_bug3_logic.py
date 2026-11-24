import pytest

from bug3_logic import count_pass, find_max


@pytest.mark.parametrize(
	("scores", "expected"),
	[
		([70, 85, 60, 95], 95),  # Maximum is the last score.
		([100, 85, 60, 95], 100),  # Maximum is the first score.
		([70, 95, 60, 85], 95),  # Maximum is in the middle.
		([-5], -5),  # Single-item boundary case.
	],
)
def test_find_max(scores, expected):
	assert find_max(scores) == expected


def test_find_max_empty_list_raises_index_error():
	with pytest.raises(IndexError):
		find_max([])


def test_find_max_incomparable_values_raise_type_error():
	with pytest.raises(TypeError):
		find_max([1, "not a score", 2])


@pytest.mark.parametrize(
	("scores", "cutoff", "expected"),
	[
		([70, 85, 60, 95], 60, 3),  # Scores equal to cutoff do not pass.
		([60, 59, 0], 60, 0),  # No scores are above cutoff.
		([61, 100], 60, 2),  # Scores above cutoff pass.
		([], 60, 0),  # Empty-list boundary case.
		([60, 61], 61, 0),  # Custom cutoff boundary.
	],
)
def test_count_pass(scores, cutoff, expected):
	assert count_pass(scores, cutoff) == expected


def test_count_pass_incomparable_value_raises_type_error():
	with pytest.raises(TypeError):
		count_pass([70, "not a score"], 60)

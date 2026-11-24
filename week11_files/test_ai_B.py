import pytest

from ai_B import load_scores


def test_load_scores_keeps_valid_rows_and_duplicate_names(tmp_path):
	path = tmp_path / "scores.csv"
	path.write_text(
		"name,score\n"
		"Alice,0\n"
		"Bob,100\n"
		"Alice,75\n",
		encoding="utf-8",
	)

	kept, skipped = load_scores(path)

	assert kept == [("Alice", 0), ("Bob", 100), ("Alice", 75)]
	assert skipped == []


def test_load_scores_with_header_only_returns_empty_lists(tmp_path):
	path = tmp_path / "scores.csv"
	path.write_text("name,score\n", encoding="utf-8")

	assert load_scores(path) == ([], [])


@pytest.mark.parametrize(
	"row",
	[
		"Alice",          # 열 개수가 2가 아님
		"Alice,",          # 점수가 비어 있음
		"Alice,abc",       # 정수가 아님
		"Alice,-1",        # 최솟값 미만
		"Alice,101",       # 최댓값 초과
		",80",             # 이름이 비어 있음
	],
)
def test_load_scores_records_invalid_rows(tmp_path, row):
	path = tmp_path / "scores.csv"
	path.write_text(f"name,score\n{row}\n", encoding="utf-8")

	kept, skipped = load_scores(path)

	assert kept == []
	assert len(skipped) == 1
	line_number, original_line, reason = skipped[0]
	assert line_number == 2
	assert original_line.strip() == row
	assert reason


def test_load_scores_ignores_blank_lines_without_recording_them(tmp_path):
	path = tmp_path / "scores.csv"
	path.write_text("name,score\n\nAlice,90\n\n", encoding="utf-8")

	kept, skipped = load_scores(path)

	assert kept == [("Alice", 90)]
	assert skipped == []


def test_load_scores_raises_file_not_found_error(tmp_path):
	path = tmp_path / "missing.csv"

	with pytest.raises(FileNotFoundError):
		load_scores(path)

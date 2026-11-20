import pytest

from ai_A import load_scores


def test_load_scores_keeps_valid_rows_and_ignores_header_and_blank_lines(tmp_path):
	path = tmp_path / "scores.csv"
	path.write_text("이름,점수\n\n  민지  , 85 \n준호,0\n", encoding="utf-8-sig")

	kept, skipped = load_scores(path)

	assert kept == [("민지", 85), ("준호", 0)]
	assert skipped == []


def test_load_scores_accepts_maximum_score_boundary(tmp_path):
	path = tmp_path / "scores.csv"
	path.write_text("이름,점수\n수아,100\n", encoding="utf-8")

	assert load_scores(path) == ([("수아", 100)], [])


@pytest.mark.parametrize(
	("row", "reason"),
	[
		(",10", "이름이 비어 있음"),
		("민지,", "점수가 비어 있음"),
		("민지,abc", "점수가 정수가 아님"),
		("민지,-1", "점수가 0~100 밖"),
		("민지,101", "점수가 0~100 밖"),
		("민지,10,추가", "열 개수가 2가 아님"),
		("한 열만", "열 개수가 2가 아님"),
	],
)
def test_load_scores_records_invalid_rows(tmp_path, row, reason):
	path = tmp_path / "scores.csv"
	path.write_text(f"이름,점수\n{row}\n", encoding="utf-8")

	kept, skipped = load_scores(path)

	assert kept == []
	assert skipped == [(2, row, reason)]


def test_load_scores_raises_for_missing_file(tmp_path):
	path = tmp_path / "missing.csv"

	with pytest.raises(FileNotFoundError):
		load_scores(path)

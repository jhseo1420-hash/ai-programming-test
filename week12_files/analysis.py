import pandas as pd


def 정제(df):
	result = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	result = result.dropna(subset=["점수"])
	print(len(result))

	# 모든 열이 같은 중복 행을 삭제한다.
	result = result.drop_duplicates()
	print(len(result))

	# 반과 과목의 앞뒤 공백을 제거한다.
	result["반"] = result["반"].str.strip()
	result["과목"] = result["과목"].str.strip()
	print(len(result))

	# 점수가 0 이상 100 이하가 아닌 행을 삭제한다.
	result = result[result["점수"].between(0, 100)]
	print(len(result))

	print(result)
	return result

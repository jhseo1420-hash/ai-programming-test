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

	return result


def 반별평균(df):
	표 = df.groupby("반")["점수"].agg(
		개수="count",
		평균="mean",
		중앙값="median",
		최댓값="max",
	).round(2)
	print(표)
	return 표["평균"]

df = 정제(pd.read_csv("scores_2026.csv"))
print(반별평균(df))
df = 정제(pd.read_csv("scores_2026.csv"))
df = df[df["과목"] == "수학"]
print(len(df))
df = df[(df["반"] == "1반") & (df["점수"] >= 90)]
print(len(df))	

if __name__ == "__main__":
	df = 정제(pd.read_csv("scores_2026.csv"))
	반별_평균 = df.groupby("반")["점수"].mean()
	print(반별_평균)

	과목_반별_평균 = df.groupby(["과목", "반"])["점수"].mean()
	print(과목_반별_평균)

df.groupby("반")["점수"].sum().sum() # 7484.0
df["점수"].sum() # 7484.0 ← 같아야 합니다
print(df.groupby("반")["점수"].sum().sum() == df["점수"].sum()) # True

df.groupby("반")["점수"].count().sum() # 100
len(df) # 100 
print(df.groupby("반")["점수"].count().sum() == len(df)) # True

df[(df["반"]=="1반") & (df["과목"]=="수학")]["점수"]
print(df[(df["반"]=="1반") & (df["과목"]=="수학")]["점수"].mean()) # 90.0



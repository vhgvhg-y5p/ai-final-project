import pytest
import config
from main import 읽기, 정제

설정 = config.DOMAINS["공부시간"]


def test_정상_행은_남는다():
    행들 = [{"날짜": "2026-03-02", "과목": "수학", "시간": "60"}]
    남김, 버림 = 정제(행들, 설정)

    assert 남김 == [("2026-03-02", "수학", 60)]
    assert sum(버림.values()) == 0


@pytest.mark.parametrize("값, 사유", [
    ("", "수치가 비어 있음"),
    ("abc", "숫자가 아님"),
    ("-1", "범위 밖"),
    ("601", "범위 밖"),
])
def test_잘못된_수치는_버린다(값, 사유):
    행들 = [{"날짜": "2026-03-02", "과목": "수학", "시간": 값}]
    남김, 버림 = 정제(행들, 설정)

    assert 남김 == []
    assert 버림[사유] == 1


@pytest.mark.parametrize("값", [0, 600])
def test_경계값은_유효하다(값):
    행들 = [{"날짜": "2026-03-02", "과목": "수학", "시간": str(값)}]
    남김, 버림 = 정제(행들, 설정)

    assert len(남김) == 1
    assert 남김[0][2] == 값
    assert sum(버림.values()) == 0


def test_없는_파일은_오류를_발생시킨다(tmp_path):
    with pytest.raises(FileNotFoundError):
        읽기(tmp_path / "없는파일.csv")


@pytest.mark.parametrize("원래과목, 정규과목", [
    ("수학 ", "수학"),
    ("수 학", "수학"),
    ("Math", "수학"),
    ("영 어", "영어"),
    ("English", "영어"),
    ("물 리", "물리"),
    ("프로그래밍 ", "프로그래밍"),
    ("Programming", "프로그래밍"),
])
def test_같은_과목은_동일하게_처리된다(원래과목, 정규과목):
    행들 = [{"날짜": "2026-03-02", "과목": 원래과목, "시간": "60"}]
    남김, 버림 = 정제(행들, 설정)

    assert 남김 == [("2026-03-02", 정규과목, 60)]
    assert sum(버림.values()) == 0

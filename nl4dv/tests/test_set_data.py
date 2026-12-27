import pandas as pd
import pytest

from nl4dv import NL4DV


@pytest.fixture
def csv_path(tmp_path):
    path = tmp_path / "distance.csv"
    path.write_text("distance\n1\n2\n")
    return str(path)


@pytest.mark.parametrize(
    "data_value",
    [
        [{"speed": 10}, {"speed": 20}],
        {"speed": [10, 20]},
        pd.DataFrame({"speed": [10, 20]}),
    ],
)
def test_switch_file_to_memory(csv_path, data_value):
    nl4dv = NL4DV(data_url=csv_path)
    assert set(nl4dv.get_metadata()) == {"distance"}
    nl4dv.set_data(data_value=data_value)
    assert nl4dv.data_url is None
    assert set(nl4dv.get_metadata()) == {"speed"}


def test_switch_memory_to_file(csv_path):
    nl4dv = NL4DV(data_value=[{"speed": 10}])
    nl4dv.set_data(data_url=csv_path)
    assert nl4dv.data_value is None
    assert set(nl4dv.get_metadata()) == {"distance"}


def test_replace_file(csv_path, tmp_path):
    nl4dv = NL4DV(data_url=csv_path)
    path = tmp_path / "speed.csv"
    path.write_text("speed\n10\n20\n")
    nl4dv.set_data(data_url=str(path))
    assert set(nl4dv.get_metadata()) == {"speed"}


def test_replace_and_reload_memory():
    nl4dv = NL4DV(data_value=[{"distance": 1}])
    nl4dv.set_data(data_value=[{"speed": 10}])
    assert set(nl4dv.get_metadata()) == {"speed"}
    nl4dv.set_data()
    assert set(nl4dv.get_metadata()) == {"speed"}

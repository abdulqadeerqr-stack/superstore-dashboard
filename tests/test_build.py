import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from build import build, load, pack


@pytest.fixture(scope="module")
def orders():
    return load()


def test_packed_data_matches_the_source(orders):
    packed = pack(orders)
    columns, regions = packed["columns"], packed["names"]["Region"]
    assert len({len(values) for values in columns.values()}) == 1
    assert sum(columns["Sales"]) == pytest.approx(orders["Sales"].sum(), abs=1)
    assert sum(columns["Profit"]) == pytest.approx(orders["Profit"].sum(), abs=1)
    assert [regions[code] for code in columns["Region"]] == orders["Region"].tolist()
    assert max(columns["Order"]) + 1 == orders["Order ID"].nunique()


def test_page_contains_valid_data_and_is_up_to_date(orders):
    page = build(orders)
    data = page.split('type="application/json">')[1].split("</script>")[0]
    assert json.loads(data) == pack(orders)
    assert (ROOT / "docs" / "index.html").read_text(encoding="utf-8") == page, "Run python build.py"

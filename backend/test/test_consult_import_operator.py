from types import SimpleNamespace
import os
import sys

import pytest
from fastapi import HTTPException

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.api.v1.endpoints.consult.consultation_record import _validate_import_operator
from app.schemas.consult.consultation_record import 咨询量批量导入请求, 咨询量导入行


def _make_request():
    return 咨询量批量导入请求(
        量来源="任意",
        数据列表=[咨询量导入行(电话="13800000000")],
        导入人ID=1,
        导入人姓名="赵红娟",
    )


def test_validate_import_operator_match():
    request = _make_request()
    user = SimpleNamespace(user_id=1, real_name="赵红娟")
    _validate_import_operator(request, user)


def test_validate_import_operator_mismatch_id():
    request = _make_request()
    user = SimpleNamespace(user_id=2, real_name="赵红娟")
    with pytest.raises(HTTPException):
        _validate_import_operator(request, user)


def test_validate_import_operator_mismatch_name():
    request = _make_request()
    user = SimpleNamespace(user_id=1, real_name="陆杨丽")
    with pytest.raises(HTTPException):
        _validate_import_operator(request, user)

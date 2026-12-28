import unittest,json
from unittest.mock import Mock, MagicMock
import translate as t
class TestTranslate(unittest.TestCase):
    def test_offline(self):
        opener=Mock()
        self.assertEqual(t.review(t.translate(opener=opener)),"READY_FOR_HUMAN_REVIEW")
        opener.open.assert_not_called()
    def test_bad(self):
        for body in [None,{},{"english":"test","components":{"zip3":106},"warnings":[],"unparsed":""},
        {"english":"test","components":{"zip3":"106"},"warnings":["ambiguous"],"unparsed":""},
        {"english":"test","components":{"zip3":"106"},"warnings":[],"unparsed":"left"}]:
            self.assertEqual(t.review(body),"NEEDS_REVIEW")
    def test_live_gate(self):
        op=Mock()
        with self.assertRaises(ValueError):t.translate(True,opener=op)
        op.open.assert_not_called()
    def test_single_call(self):
        op=MagicMock()
        resp=op.open.return_value.__enter__.return_value
        resp.status=200
        resp.read.return_value=json.dumps(t.translate()).encode()
        self.assertEqual(t.review(t.translate(True,opener=op,key="dummy-test-only")),"READY_FOR_HUMAN_REVIEW")
        op.open.assert_called_once()
        req=op.open.call_args.args[0]
        self.assertEqual(req.full_url,t.URL)
        self.assertEqual(op.open.call_args.kwargs["timeout"],15)
    def test_429_no_retry(self):
        op=Mock()
        op.open.side_effect=t.HTTPError(t.URL,429,"",{},None)
        with self.assertRaises(t.HTTPError):t.translate(True,opener=op,key="dummy-test-only")
        op.open.assert_called_once()
    def test_redirect_disabled(self):
        self.assertIsNone(t.NoRedirect().redirect_request(None,None,302,"",{},t.URL))

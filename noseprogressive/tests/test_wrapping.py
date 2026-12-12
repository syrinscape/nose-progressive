import builtins
import cmd
import sys
from io import StringIO
from unittest.mock import patch

from noseprogressive.wrapping import StreamWrapper, cmdloop


class Prompt(cmd.Cmd):
    def do_done(self, line):
        return True


def test_prompt_restores_wrapped_stdout():
    stream = StringIO()
    wrapped = StreamWrapper(stream, object())
    with patch.object(sys, "stdout", wrapped):
        with patch("builtins.input", return_value="done") as read:
            cmdloop(Prompt())
            read.assert_called_once()
            assert builtins.input is read
            assert sys.stdout is wrapped


def test_interrupted_prompt_restores_wrapped_stdout():
    wrapped = StreamWrapper(StringIO(), object())
    with patch.object(sys, "stdout", wrapped):
        with patch("builtins.input", side_effect=KeyboardInterrupt) as read:
            try:
                cmdloop(Prompt())
            except KeyboardInterrupt:
                pass
            else:
                raise AssertionError("Expected an interrupted prompt")
            assert builtins.input is read
            assert sys.stdout is wrapped
